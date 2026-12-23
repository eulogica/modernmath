---
description: "Field theory and polynomials, with definitions, theorems, and proofs on real closed fields, ordered fields, and topological fields."
---

(sec-about-field-theory)=
# Field theory and polynomials

This area of [ModernMath](#sec-modernmath) is the area 12-XX of MSC2020, the
Mathematics Subject Classification. Its entries treat fields with an order or a
topology: real closed fields, in the sub-area 12Dxx Real and complex fields,
and ordered fields and topological fields, in the sub-area 12Jxx Topological
fields. Permanent tags assigned in this area begin with B; items that already
had a tag keep it.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/12-XX/) shows the area
with its sub-areas and subjects. *12Dxx Real and complex fields* treats
[real closed fields](#sec-real-closed). *12Jxx Topological fields* treats
[ordered fields](#sec-ordered-fields), and
[topological division rings and fields with absolute values](#sec-topological-fields).

[](#sec-real-closed) and [](#sec-ordered-fields) continue the
[ordered rings](#sec-ordered-rings) of the area
[Order, lattices, ordered algebraic structures](#sec-about-order).
[](#sec-topological-fields) rests on the
[topological rings](#sec-topological-rings) of the area
[Associative rings and algebras](#sec-about-associative-rings) and on the
topological groups of the area
[Topological groups, Lie groups](#sec-about-topological-groups).

**Conventions.** Fields are commutative; elsewhere *field* is also used for what is called a division
ring here. In
[](#sec-real-closed) and [](#sec-ordered-fields), rings are not assumed to be
commutative or to have an identity. In
[](#sec-topological-fields), rings are associative and need not be
commutative, topological rings need not be Hausdorff, and a topological field
is a commutative topological division ring.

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

Absolute values on a field were introduced in general by Kürschák in 1913, with the $p$-adic
absolute values of the rational numbers among the examples {cite:p}`Kuerschak1913`. A few years
later Ostrowski determined all the absolute values of the rational numbers, and showed that a
field with an Archimedean absolute value embeds into the complex numbers, with a power of the
usual absolute value {cite:p}`Ostrowski1916`. Pontryagin found the connected locally compact
division rings in 1932: they are the real numbers, the complex numbers, and the quaternions
{cite:p}`Pontrjagin1932`. Jacobson treated the totally disconnected ones in 1936
{cite:p}`Jacobson1936`. [](#sec-topological-fields) follows Bourbaki {cite:p}`Bourbaki1989` and,
for absolute values, the book of Engler and Prestel {cite:p}`EnglerPrestel2005`.
