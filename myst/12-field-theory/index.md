---
description: "Field theory and polynomials, with definitions, theorems, and proofs on field extensions, Galois theory, finite fields, real closed fields, ordered fields, topological fields, valuations, and p-adic numbers."
---

(sec-about-field-theory)=
# Field theory and polynomials

This area of [ModernMath](#sec-modernmath) is the area 12-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/12-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with B; items that already had a tag
keep it.

* [12Dxx Real and complex fields](https://modernmath.com/msc/12Dxx/): real closed
  fields, their unique ordering, and their extension by a square root of $-1$.
* [12Exx General field theory](https://modernmath.com/msc/12Exx/): finite fields, one
  for each power of a prime number.
* [12Fxx Field extensions](https://modernmath.com/msc/12Fxx/): algebraic extensions and
  minimal polynomials, splitting fields and algebraic closures, separable and purely
  inseparable extensions, the Galois correspondence, and transcendence bases with the
  transcendence degree.
* [12Gxx Homological methods (field theory)](https://modernmath.com/msc/12Gxx/): Galois
  cohomology and the cohomological dimension of fields.
* [12Hxx Differential and difference algebra](https://modernmath.com/msc/12Hxx/):
  differential and difference algebra over fields, abstract differential equations, and
  $p$-adic differential equations.
* [12Jxx Topological fields](https://modernmath.com/msc/12Jxx/): ordered fields,
  topological division rings and absolute values, valuations and valuation rings with
  their extensions, non-Archimedean absolute values, the $p$-adic numbers, and Henselian
  rings.
* [12Kxx Generalizations of fields](https://modernmath.com/msc/12Kxx/): near-fields and
  semifields.
* [12Lxx Connections between field theory and logic](https://modernmath.com/msc/12Lxx/):
  decidability, ultraproducts, the model theory of fields, and nonstandard arithmetic.

The pages on field extensions build on each other in the order in which they are listed. The page on
finite fields uses them. Conversely, its theorem on finite groups of nonzero elements of a field is used in
[](#sec-separable-extensions). Galois groups of infinite extensions are treated
in the area Group theory and generalizations ([](#sec-profinite)).

[](#sec-real-closed) and [](#sec-ordered-fields) continue the
[ordered rings](#sec-ordered-rings) of the area
[Order, lattices, ordered algebraic structures](#sec-about-order).
[](#sec-topological-fields) rests on the
[topological rings](#sec-topological-rings) of the area
[Associative rings and algebras](#sec-about-associative-rings) and on the
topological groups of the area
[Topological groups, Lie groups](#sec-about-topological-groups).

The pages on valuations, from [](#sec-valuation-rings) to [](#sec-henselian-rings), build on
each other in the order in which they are listed. They use the
[integral extensions](#sec-integral-extensions) of the area
[Commutative algebra](#sec-about-commutative-algebra), where discrete valuation rings are treated
together with [Dedekind domains](#sec-dedekind-domains). The absolute values and the completions that they use
are in [](#sec-topological-fields).

**Conventions.** Fields are commutative; elsewhere *field* is also used for what is called a division
ring here. In
[](#sec-real-closed) and [](#sec-ordered-fields), rings are not assumed to be
commutative or to have an identity. In
[](#sec-topological-fields), rings are associative and need not be
commutative, topological rings need not be Hausdorff, and a topological field
is a commutative topological division ring. Valuations are written additively: they have values in an ordered
abelian group with an additional element $\infty$, and the elements of the valuation ring are those with a
value of at least $0$. [](#sec-valuation-rings) gives the translation to the multiplicative notation.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

An algebraic theory of the real numbers goes back to Artin and Schreier. In 1927 they called a
field real when $-1$ is not a sum of squares in it, and real closed when no proper algebraic
extension of it is real; they showed that a real closed field has exactly one order, that it
becomes algebraically closed when a square root of $-1$ is adjoined, and that the theorems of
real algebra, such as those of Rolle and Sturm, hold in it {cite:p}`ArtinSchreier1927`. In the
next paper of the same volume Artin applied this to the seventeenth problem of Hilbert's address
of 1900: whether a rational function that is nowhere negative is a sum of squares of rational
functions {cite:p}`Artin1927`. [](#sec-real-closed) and [](#sec-ordered-fields) tell the theory
as the book of Bochnak, Coste, and Roy does {cite:p}`BochnakCosteRoy1998`, with results on
ordered division rings from the book of Fuchs {cite:p}`Fuchs1963`. Fuchs says “field” for a
division ring, and does not assume the rings to be associative (Chapter VI, Section 1 of
{cite}`Fuchs1963`).

The general theory of fields and their extensions goes back to Steinitz. In 1910 he studied the
extensions of an arbitrary field, and he introduced the algebraic closure and the perfect fields
{cite:p}`Steinitz1910`. Two parts of the theory are older: Galois studied the
finite fields in the form of congruences, and he used a group of permutations of the roots to
study an equation (pp. 15–17 and 38–42 of {cite}`Galois1897`). A systematic theory of finite fields opens the book of
Dickson of 1901 {cite:p}`Dickson1901`. The pages on field extensions and on finite fields follow
the book of Lang {cite:p}`Lang2002` and the Stacks Project {cite:p}`StacksProject`, and the page
on transcendence bases follows the books of Jacobson {cite:p}`Jacobson1989` and Hungerford
{cite:p}`Hungerford1980`.

Absolute values on a field were introduced in general by Kürschák in 1913, with the $p$-adic
absolute values of the rational numbers among the examples {cite:p}`Kuerschak1913`. A few years
later Ostrowski determined all the absolute values of the rational numbers, and showed that a
field with an Archimedean absolute value embeds into the complex numbers, with a power of the
usual absolute value {cite:p}`Ostrowski1916`. Pontryagin found the connected locally compact
division rings in 1932: they are the real numbers, the complex numbers, and the quaternions
{cite:p}`Pontrjagin1932`. Jacobson treated the totally disconnected ones in 1936
{cite:p}`Jacobson1936`. [](#sec-topological-fields) follows Bourbaki {cite:p}`Bourbaki1989` and,
for absolute values, the book of Engler and Prestel {cite:p}`EnglerPrestel2005`. The pages on
valuations follow the same book, and the books of Neukirch {cite:p}`Neukirch1999` and, for the
$p$-adic numbers, of Robert {cite:p}`Robert2000`. Roquette tells the history of valuation theory
up to about 1940 {cite:p}`Roquette2002`.
