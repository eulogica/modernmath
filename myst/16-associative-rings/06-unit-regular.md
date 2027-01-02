(sec-unit-regular)=
# Unit-regular rings

A von Neumann regular ring is unit-regular if its elements have invertible
inner inverses. For regular rings this is the cancellation property of
finitely generated projective modules, and it is the condition of stable
range one; endomorphism rings of infinite-dimensional vector spaces are
regular rings without it. The finer cancellation properties of regular
rings lead to some of the main open problems of the subject, among them
the separativity problem ({prf:ref}`rem-separativity-problem`). Separativity of exchange rings,
which passes to and from ideals and factor rings, is the subject of
[](#sec-separative-exchange-rings).

:::{prf:definition} Unit-regular ring
:label: def-unit-regular

An element $a$ of a ring $R$ is *unit-regular* if $a=aua$ for some
invertible $u\in R$, and $R$ is *unit-regular* if all its elements
are. The ring
$R$ is *directly finite*, or *Dedekind-finite*, if $xy=1$
implies $yx=1$, and *stably finite* if all the matrix rings $M_n(R)$
are directly finite. It has *stable
range one* if whenever $fR+vR=R$ there is $h\in R$ with $f+vh$ invertible.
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

Statement (3) can be sharpened: in a unit-regular ring each element is both a unit times an idempotent and an idempotent
times a unit.
:::

:::{prf:proof}
We prove here only that (2) implies (1). Let $a\in R$ and choose $x$ with
$axa=a$. Since $ax+(1-ax)=1$, we have $aR+(1-ax)R=R$, so stable range one
gives $y$ with $w=a+(1-ax)y$ invertible. As $ax(1-ax)=ax-axax=0$, we get
$axw=axa=a$, and therefore $u=w^{-1}$ satisfies $aua=axwua=axa=a$.
:::

:::{prf:proposition}
:label: prop-unit-regular-examples

1. Every semisimple ring is unit-regular.
1. Unit-regular rings are stably finite, and in particular directly
     finite.
1. If $V$ is an infinite-dimensional vector space over a field $k$, the
     regular ring $R=\mathrm{End}_k(V)$ is not unit-regular: $A\oplus R\cong
     B\oplus R$ for all finitely generated projective right $R$-modules $A$
     and $B$, so cancellation fails, and $R\oplus A\cong R$ with $A\neq0$
     shows that $R$ is not even directly finite; one-sided inverses can be written down explicitly when $V$ has countable dimension.
1. A von Neumann regular ring is unit-regular if it is abelian (all its
     idempotents are central), if it has bounded index of nilpotence, if it is
     self-injective on both sides, or if it is directly finite and
     self-injective on one side.
1. Direct products of unit-regular rings are unit-regular, but a regular subring of a unit-regular
     ring need not be unit-regular: over an arbitrary
     field there is a regular subalgebra of a unit-regular algebra that is not
     unit-regular. From it one obtains an
     inverse limit of unit-regular rings that is regular but not unit-regular.
:::

:::{prf:remark}
:label: rem-unit-regular-k0

For a ring $R$ let $V(R)$ be the monoid of isomorphism classes of finitely
generated projective right $R$-modules under direct sum. If $R$ is von
Neumann regular, $V(R)$ is a refinement monoid: whenever
$x_1+x_2=y_1+y_2$ there are $z_{ij}$ with $x_i=z_{i1}+z_{i2}$ and
$y_j=z_{1j}+z_{2j}$, and the same holds for every exchange ring
(compare {prf:ref}`lem-exchange-refinement`); and $R$ is unit-regular if and only if $V(R)$
is cancellative. If $R$ is unit-regular, the
partially ordered group $K_0(R)$ has the Riesz decomposition property
(compare {prf:ref}`lem-riesz` for lattice-ordered groups): if $0\leq
x\leq y_1+y_2$ with $y_1,y_2\geq0$, then $x=x_1+x_2$ with $0\leq x_i\leq
y_i$. Every countable cancellative,
unperforated refinement monoid without non-zero invertible elements, that
is, the positive cone of a countable dimension group, is $V(R)$ for an
ultramatricial algebra $R$ over any given field. Compare the
classification of AF algebras by their scaled dimension groups,
{prf:ref}`def-dimension-group` and {prf:ref}`thm-elliott-af`.
There are dimension groups of cardinality $\aleph_2$ whose
positive cones are not $V(R)$ for any regular ring $R$.
:::

:::{prf:remark} Open problems
:label: rem-separativity-problem

A ring $R$ is *separative* if finitely generated projective right
$R$-modules satisfy $A\oplus A\cong A\oplus B\cong B\oplus B\Rightarrow
A\cong B$. The *separativity problem* asks whether every von Neumann regular ring, or
every exchange ring, is separative. It is open, and so is, for each of five properties which separativity is known
to imply, the question whether all regular rings have it. Two further
questions are whether every directly finite regular ring is
stably finite and whether every directly finite simple regular ring is
unit-regular; separativity of all
regular rings would answer both positively. One also asks which monoids arise as $V(R)$ for
regular rings $R$. The *realisation
problem* is whether every countable refinement monoid in which $x+y=0$
implies $x=y=0$ is of this form; a
positive answer would give a non-separative regular ring.
:::

:::{figure} ../../figures/regular-classes.svg
:name: fig-regular-classes
:figclass: enc-figure
:alt: Implications between classes of rings: semisimple implies unit-regular implies von Neumann regular implies exchange ring; unit-regular implies stably finite; von Neumann regular implies J-semisimple; C*-algebras of real rank zero are exchange rings; a left noetherian von Neumann regular ring is semisimple
:width: 100%

Implications between classes of rings, as in {prf:ref}`prop-unit-regular-examples`, {prf:ref}`thm-unit-regular`, and {prf:ref}`rem-regular-exchange`: semisimple rings are unit-regular, unit-regular rings are von Neumann regular and stably finite, von Neumann regular rings are J-semisimple, and they are exchange rings, as are C*-algebras of real rank zero; a left noetherian von Neumann regular ring is semisimple.
:::

% history

Unit-regular rings were introduced by Ehrlich in 1968 {cite:p}`Ehrlich1968`, who characterised
them in 1976 by the isomorphism of $R/aR$ and $r(a)$ {cite:p}`Ehrlich1976`. Fuchs, in 1971, and
Kaplansky, in unpublished notes of the same year, proved independently that they are the regular
rings of stable range one, and in 1977 Handelman proved that they are the regular rings whose
finitely generated projective modules cancel {cite:p}`Fuchs1971, Handelman1977`. These credits
are given by Goodearl (Notes to Chapter 4 of {cite}`Goodearl1979`), and those to Fuchs,
Kaplansky, and Handelman also by Ara, Goodearl, Nielsen, Pardo, and Perera (Section 1 of
{cite}`AGNPP2025`). For the classes of rings in part (4)
of {prf:ref}`prop-unit-regular-examples` Goodearl cites Pierce, Fisher and Snider, and Utumi
(Section 2 of {cite}`Goodearl1995`). Bergman found regular rings that are directly finite but
not unit-regular, and Ara, Goodearl, O'Meara, Pardo, and Perera obtained the inverse limit of the
same proposition from an example of Bergman (Section 4 of {cite}`AGOPP2025`). The text follows
the books of Tuganbaev (Section 30 of {cite}`Tuganbaev2002`) and Lam {cite:p}`Lam2001`, who says
Dedekind-finite for directly finite.

Ara credits the realisation of countable dimension groups by ultramatricial algebras to Elliott
{cite:p}`Elliott1976` and to Goodearl, and the dimension groups that no regular ring realises to
Wehrung {cite:p}`Wehrung1998`; the survey, of 2009, describes the realisation problem as open
{cite:p}`Ara2009`. Goodearl had asked in 1995 which monoids arise from regular rings, and listed
the two questions on directly finite rings as open; that separativity would answer these two was
observed by O'Meara (Sections 2, 3, and 5 of {cite}`Goodearl1995`).

The separativity problem of {prf:ref}`rem-separativity-problem` was said in 2025 to have been open
for over thirty years (Section 1 of {cite}`AGNPP2025`); its history is told in
[](#sec-separative-exchange-rings).
