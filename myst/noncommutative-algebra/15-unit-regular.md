(sec-unit-regular)=
# Unit-regular rings

A von Neumann regular ring is unit-regular if its elements have invertible
inner inverses. For regular rings this is the cancellation property of
finitely generated projective modules, and it is the condition of stable
range one; endomorphism rings of infinite-dimensional vector spaces are
regular rings without it. The finer cancellation properties of regular
rings lead to some of the main open problems of the subject, among them
the separativity problem.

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
$y_j=z_{1j}+z_{2j}$ (Section 5 of {cite}`Goodearl1995`; Section 1 of {cite}`Ara2009`); and $R$ is unit-regular if and only if $V(R)$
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
