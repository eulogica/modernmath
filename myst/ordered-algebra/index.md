(sec-about-oa)=
# Ordered algebraic structures

This part of [ModernMath](#sec-modernmath) treats the fundamentals of the
theory of ordered algebraic structures. Its permanent tags begin with 3.

Its entries form three strands, which the map on the
[front page](#sec-modernmath) shows. *Ordered groups* runs from
[partially ordered groups](#sec-po-groups) through
[bi-orderable groups](#sec-bi-orderable),
[Archimedean groups](#sec-archimedean) and
[convex subgroups and Hahn's embedding theorem](#sec-convex-subgroups) to
[lattice-ordered groups](#sec-l-groups). *One-sided orders* turns to
[left-orderable groups](#sec-left-orderable) and
[the criteria for left-orderability](#sec-orderability-criteria), the
[realisation of orders by actions on the line](#sec-dynamical-realisation),
[Conradian orders](#sec-conradian), [spaces of orders](#sec-spaces-of-orders)
and [orders and zero divisors in group rings](#sec-group-rings). *Ordered
rings and fields* treats [ordered rings](#sec-ordered-rings),
[ordered fields](#sec-ordered-fields), [real closed fields](#sec-real-closed)
and [lattice-ordered rings](#sec-l-rings).

**Conventions.** Groups are written multiplicatively, with identity
$1$, except that abelian groups may be written additively. An order on a group
$G$ is a strict total order $<$ of its elements; it is a *left order* if
$g<h$ implies $fg<fh$, a *right order* if $g<h$ implies $gf<hf$, and a
*bi-order* if it is both, for all $f,g,h\in G$. The one-sided orders of
this part are left orders, as in {cite}`ClayRolfsen2016`; Glass works
with right orders {cite}`Glass1999`, and the two kinds correspond to each other
with the same positive cone ([](#sec-left-orderable)). The
*positive cone* of an order is the set of elements greater than $1$,
without the identity. For a partial order $\leq$ we write
$G^+=\{g\in G : g\geq1\}$, with the identity, as Glass and Fuchs do
{cite}`Glass1999,Fuchs1963`. Rings are not assumed to be commutative or to have
an identity; Fuchs does not assume them to be associative either
(Chapter VI, Section 1 of {cite}`Fuchs1963`), and the statements quoted from him
hold in that generality. Fields are commutative; Fuchs uses *field* for a
division ring, which we call a division ring.

**Status of the seed entries.** The seed entries were drafted with the help of
an AI assistant from the full texts of the cited books, in the editor's
reference library. Every statement and attribution was checked against the
full text of the work cited for it, with the locator given there, and every
bibliographic record against MathSciNet or Crossref. Attributions to authors
whose papers are not cited directly are those of the cited books, and say so.
The short proofs follow the cited sources. During the merge into ModernMath
(28 November 2026), the statements and attributions of this part were checked
by AI-assisted review against the full texts of the cited works. The entries
have not yet been reviewed by the editor or by experts.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```
