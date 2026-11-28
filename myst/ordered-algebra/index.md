(sec-about-oa)=
# Ordered algebraic structures

*A living, hypertextual encyclopaedia (prototype). Editor:
[LogicArtificialis](https://logicartificialis.org).*

```{image} ../../images/logicartificialis/monogram.jpg
:alt: The LogicArtificialis monogram: navy LA initials with a gold turnstile, above the wordmark LogicArtificialis.
:width: 150px
:class: la-monogram
```

This is a prototype of a living, hypertextual reference work on the
fundamentals of the theory of ordered algebraic structures: partially ordered,
bi-ordered and lattice-ordered groups, Archimedean groups and Hahn's embedding
theorem, one-sided orders on groups and their characterisations, dynamics,
Conradian orders and spaces of orders, orders and zero divisors in group
rings, ordered rings and fields, real closed fields and lattice-ordered rings.
It is meant to grow: entries are added and revised over time. Hover over a
reference to a definition or theorem to preview it.

The same entries are also available in a
[LaTeX version](https://orderedalgebra.org/latex/), with a permanent tag
for every statement, a dependency graph and a PDF. The
[interactive proof tree](https://orderedalgebra.org/proof-tree/) draws
every statement with what it rests on; selecting a result shows its
statement, its proof and its proof tree. The
[proof trees of the main results](https://orderedalgebra.org/proof-tree/main/),
the theorems that no other statement uses, are collected on one page.

**Conventions.** Groups are written multiplicatively, with identity
$1$, except that abelian groups may be written additively. An order on a group
$G$ is a strict total order $<$ of its elements; it is a *left order* if
$g<h$ implies $fg<fh$, a *right order* if $g<h$ implies $gf<hf$, and a
*bi-order* if it is both, for all $f,g,h\in G$. The one-sided orders of
this encyclopaedia are left orders, as in {cite}`ClayRolfsen2016`; Glass works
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

**Sources and contributing.** The encyclopaedia is built from the public
repository <https://github.com/eulogica/orderedalgebra-encyclopaedia>. Every
page links to its source files there, with their history. Corrections and new
entries are proposed by pull request and reviewed by the editor, as explained in
[CONTRIBUTING.md](https://github.com/eulogica/orderedalgebra-encyclopaedia/blob/main/CONTRIBUTING.md).

**Status of the seed entries.** The seed entries were drafted with the help of
an AI assistant from the full texts of the cited books, in the editor's
reference library. Every statement and attribution was checked against the
full text of the work cited for it, with the locator given there, and every
bibliographic record against MathSciNet or Crossref. Attributions to authors
whose papers are not cited directly are those of the cited books, and say so.
The short proofs follow the cited sources. The entries have not yet been
reviewed by the editor or by experts.

**The editor.** The encyclopaedia is edited by LogicArtificialis
(<https://logicartificialis.org>). Its seal and one of its emblems, reproduced
from its website, are shown below.

```{list-table}
:class: la-emblems

* - ![A gold circular seal with a sapphire turtle, a corgi, a capybara and the Latin motto Organum rationis, sapphirus mentis, above the wordmark LogicArtificialis.](../../images/logicartificialis/seal.jpg)
  - ![A corgi and a capybara riding a green turtle above the wordmark LogicArtificialis and the motto Meaning guides. Syntax decides.](../../images/logicartificialis/meaning-guides.jpg)
```

**Funding.** This work is supported by ERC grant DAT (Definable Algebraic
Topology), 101077154.

```{list-table}
:class: la-emblems la-funding

* - ![The DAT logo: the words Definable Algebraic Topology, with large magenta initials D, A and T.](../../images/funding/dat-logo.svg)
  - ![Funded by the European Union, with the flag of the European Union, beside the logo of the European Research Council, established by the European Commission.](../../images/funding/erc-eu-logo.png)
```

Funded by the European Union. Views and opinions expressed are however those of
the author(s) only and do not necessarily reflect those of the European Union
or the European Research Council Executive Agency. Neither the European Union
nor the granting authority can be held responsible for them.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

