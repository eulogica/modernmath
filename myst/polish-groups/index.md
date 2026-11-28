(sec-about-pg)=
# Polish groups

*A living, hypertextual encyclopaedia (prototype). Editor:
[LogicArtificialis](https://logicartificialis.org).*

```{image} ../../images/logicartificialis/monogram.jpg
:alt: The LogicArtificialis monogram: navy LA initials with a gold turnstile, above the wordmark LogicArtificialis.
:width: 150px
:class: la-monogram
```

This is a prototype of a living, hypertextual reference work on the
fundamentals of the theory of Polish groups: their metrics, subgroups and
quotients, automatic continuity and universal Polish groups; the main classes
of Polish groups, namely non-Archimedean groups and automorphism groups of
countable structures, TSI groups, CLI groups, locally compact groups and
abelian groups; and Polish group actions and their orbit equivalence
relations. It is meant to grow: entries are added and revised over time. Hover
over a reference to a definition or theorem to preview it.

The same entries are also available in a
[LaTeX version](https://polishgroups.org/latex/), with a permanent tag
for every statement, a dependency graph and a PDF. The
[interactive proof tree](https://polishgroups.org/proof-tree/) draws
every statement with what it rests on; selecting a result shows its
statement, its proof and its proof tree. The
[proof trees of the main results](https://polishgroups.org/proof-tree/main/),
the theorems that no other statement uses, are collected on one page.

**Conventions.** $\mathbb{N}=\{0,1,2,\dots\}$, and
$\mathbb{N}^{\mathbb{N}}$ is the Baire space. A Polish space is a separable,
completely metrizable topological space. The identity of a group $G$ is $1_G$.
An isomorphism of topological groups is an algebraic isomorphism that is also
a homeomorphism, and *isomorphic* always means isomorphic as topological
groups (Section 1.2 of {cite}`BeckerKechris1996`). A metric $d$ on $G$ is
left-invariant if $d(gh,gk)=d(h,k)$, right-invariant if $d(hg,kg)=d(h,k)$, and
two-sided invariant if it is both. For a closed subgroup $H$ of $G$, $G/H$ is
the space of left cosets $gH$, as in {cite}`BeckerKechris1996`; Gao works with
right cosets (Section 2.2 of {cite}`Gao2009`), and the results quoted from him hold
for either. We write *non-Archimedean*, *TSI* and *CLI*, as Gao
and Xuan do {cite}`GaoXuan2014`; Gao writes *cli*
(Definition 2.2.5 of {cite}`Gao2009`).

**Sources and contributing.** The encyclopaedia is built from the public
repository <https://github.com/eulogica/polishgroups-encyclopaedia>. Every
page links to its source files there, with their history. Corrections and new
entries are proposed by pull request and reviewed by the editor, as explained in
[CONTRIBUTING.md](https://github.com/eulogica/polishgroups-encyclopaedia/blob/main/CONTRIBUTING.md).

**Status of the seed entries.** The seed entries were drafted with the help of
an AI assistant from the full texts of the cited books and papers, in the
editor's reference library. Every statement and attribution was checked against
the full text of the work cited for it, with the locator given there, and every
bibliographic record against MathSciNet, Crossref or the publisher's copy.
Attributions to authors whose papers are not cited directly are those of the
cited works, and say so. The short proofs follow the cited sources. The entries
have not yet been reviewed by the editor or by experts.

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
