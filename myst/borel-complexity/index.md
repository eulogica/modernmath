(sec-about-bc)=
# Borel complexity

*A living, hypertextual encyclopaedia (prototype). Editor:
[LogicArtificialis](https://logicartificialis.org).*

```{image} ../../images/logicartificialis/monogram.jpg
:alt: The LogicArtificialis monogram: navy LA initials with a gold turnstile, above the wordmark LogicArtificialis.
:width: 150px
:class: la-monogram
```

This is a prototype of a living, hypertextual reference work on Borel
complexity: Polish spaces and standard Borel spaces, Polish groups and their
actions, the Borel hierarchy and the Wadge order on sets, the theory of
definable equivalence relations under Borel reducibility, and the Borel
complexity of Polish subgroups and of operator ranges. It is meant to grow:
entries are added and revised over time. Hover over a reference to a
definition or theorem to preview it.

The same entries are also available in a
[LaTeX version](https://borelcomplexity.org/latex/), with a permanent tag
for every statement, a dependency graph and a PDF. The
[interactive proof tree](https://borelcomplexity.org/proof-tree/) draws
every statement with what it rests on; selecting a result shows its
statement, its proof and its proof tree. The
[proof trees of the main results](https://borelcomplexity.org/proof-tree/main/),
the theorems that no other statement uses, are collected on one page.

**Conventions.** $\mathbb{N}=\{0,1,2,\dots\}$. The Baire space
$\mathcal{N}=\mathbb{N}^{\mathbb{N}}$ and the Cantor space $2^{\mathbb{N}}$
carry the product of the discrete topologies. Topological groups are
Hausdorff and actions are left actions. The Borel classes are written in
boldface, $\boldsymbol{\Sigma}^0_\xi$, $\boldsymbol{\Pi}^0_\xi$,
$\boldsymbol{\Sigma}^1_1$, as in {cite}`Kechris1995`. In
[](#sec-proofs-polish-subgroups)–[](#sec-proofs-operator-ranges),
which reproduce the manuscript {cite}`LupiniPolishSubgroups2026`, the
conventions of the manuscript apply: $\mathbb{N}=\{1,2,\dots\}$ and
$\omega=\{0,1,\dots\}$.

**Sources and contributing.** The encyclopaedia is built from the public
repository <https://github.com/eulogica/borelcomplexity-encyclopaedia>. Every
page links to its source files there, with their history. Corrections and new
entries are proposed by pull request and reviewed by the editor, as explained in
[CONTRIBUTING.md](https://github.com/eulogica/borelcomplexity-encyclopaedia/blob/main/CONTRIBUTING.md).

**Status of the seed entries.** The seed entries were drafted with the help of
an AI assistant from the full texts of the cited books and papers, in the
editor's reference library. Every statement and attribution was checked against
the full text of the work cited for it, with the locator given there, and every
bibliographic record against MathSciNet or Crossref. The short proofs follow
the cited sources. The entries have not yet been reviewed by the editor or by
experts.

**Status of the entries on Polish subgroups.**
[](#sec-polish-subgroups)–[](#sec-operator-ranges) were drafted
with the help of an AI assistant from the editor's manuscript
{cite}`LupiniPolishSubgroups2026` and from the full texts of the works cited,
with the attributions and locators checked against the full texts or against
the manuscript's own record of its verified sources, and the journal records
against Crossref. Their terminology, in which Polish subgroups
are the subgroups usually called Polishable, is that of the manuscript.
[](#sec-proofs-polish-subgroups)–[](#sec-proofs-operator-ranges)
reproduce the manuscript itself, an amended edition of the paper
{cite}`LupiniJEMS2026` that incorporates the corrections of its Corrigendum
{cite}`LupiniCorrigendum2026`; it has not been refereed.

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
