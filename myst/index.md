---
subtitle: Mathematics Encyclopaedia
description: A living encyclopaedia of modern mathematics, with linked definitions, theorems, proofs, and a subject index based on the Mathematics Subject Classification.
thumbnail: ../images/modernmath/art/social-card.jpg
# The front page has no list of its sections beside it.
site:
  hide_outline: true
---

(sec-modernmath)=
# ModernMath

```{image} ../images/modernmath/art/hero-light.jpg
:alt: The emblem of ModernMath: a navy serif M entwined with a green leafy stem, in a network of blue and green nodes.
:class: mm-hero mm-hero-light
```

```{image} ../images/modernmath/art/hero-dark.jpg
:alt: The emblem of ModernMath: a navy serif M around a green leafy tree, on a dark blue ground.
:class: mm-hero mm-hero-dark
```

*Editor: [LogicArtificialis](https://logicartificialis.org).*

% search-of-modernmath

## Browse by area

% areas-of-modernmath

## Where to start

The [Bologna study guide](https://modernmath.com/bologna/) connects the mathematics courses at the University of Bologna to worked examples, background reading and Lean source files.

Some pages and subjects to begin with:

- groups and symmetry: [automorphism groups of countable structures](#sec-automorphism-groups),
  [topological groups](#sec-topological-groups), and [profinite groups](#sec-profinite);
- representations: [unitary groups and their representations](#sec-unitary-duals) and
  [group rings and Maschke's theorem](#sec-maschke);
- operator algebras: [C\*-algebras](#sec-cstar-algebras),
  [von Neumann algebras](#sec-von-neumann), and
  [a guide to operator algebras](https://modernmath.com/msc/46Lxx/);
- descriptive set theory: [standard Borel spaces](#sec-standard-borel),
  [Borel reducibility](#sec-borel-reducibility), and
  [a guide to descriptive set theory](https://modernmath.com/msc/03E15/).

## Views of ModernMath

% explore-modernmath

## About ModernMath

ModernMath is a reference work on modern mathematics, made of linked pages.
They are arranged in the tree of the Mathematics Subject Classification: each
area covers one field, and each page one topic within it: its
definitions and results, with the works they come from and, where the page
gives them, their proofs. Every statement records the statements it depends
on, so that a result can be traced back through the pages to the
definitions it rests on. ModernMath is meant to grow: pages are added and
revised over time, and pages in further areas are in preparation.

The [guide to ModernMath](guide.md) explains how to read the pages, their
flags, and the graphs, and describes each area.

## The tree of ModernMath

ModernMath is organised as a tree. Its root is this page. The children of the
root are the areas of the Mathematics Subject Classification, MSC2020; the
children of an area are its sub-areas, and theirs are its subjects. Not all areas
hold pages yet; those that do are listed above, under "Browse by area", and
the [guide](guide.md) describes them.
Each page of ModernMath is placed under the subject of its primary MSC2020
code, which begins its label, as in Page 18A05.1; its other codes are cross-references.
Every area, sub-area, and subject can be opened too, and lists all its children, and each
page shows, under its title, the path to it from the root.
MSC2020 also points from one class to others ("see also", "see mainly", "for
…, see"): added to the tree as edges, these cross-references make the
cross-reference graph. The [tree and the cross-reference graph](https://modernmath.com/msc/)
are drawn together, and each class can be opened there.

## Sources and contributing

The sources of ModernMath are in the public repository
<https://github.com/eulogica/modernmath>. On both sites, every page links to
its source files there, with their history. Corrections and new pages are
proposed by pull request and reviewed by the editor, as explained in
[CONTRIBUTING.md](https://github.com/eulogica/modernmath/blob/main/CONTRIBUTING.md).

## The editor

ModernMath is edited by LogicArtificialis (<https://logicartificialis.org>).

```{image} ../images/logicartificialis/monogram.jpg
:alt: The LogicArtificialis monogram: navy LA initials with a gold turnstile, above the wordmark LogicArtificialis.
:width: 150px
:class: la-monogram la-monogram-light
```

```{image} ../images/logicartificialis/monogram-dark.png
:alt: The LogicArtificialis monogram: light LA initials with a gold turnstile, above the wordmark LogicArtificialis.
:width: 150px
:class: la-monogram la-monogram-dark
```

Its seal and one of its emblems, reproduced from its website, are shown below.

```{list-table}
:class: la-emblems

* - ![A gold circular seal with a sapphire turtle, a corgi, a capybara and the Latin motto Organum rationis, sapphirus mentis, above the wordmark LogicArtificialis.](../images/logicartificialis/seal.jpg)
  - ![A corgi and a capybara riding a green turtle above the wordmark LogicArtificialis and the motto Meaning guides. Syntax decides.](../images/logicartificialis/meaning-guides.jpg)
```

## Funding

This work is supported by ERC grant DAT (Definable Algebraic Topology),
101077154.

```{toctree}
:maxdepth: 1
:glob:

guide
*/index
bibliography
```
