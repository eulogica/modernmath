---
description: "Computer science, the area 68-XX of MSC2020 in ModernMath: the class NP and its complete problems, quantum query models, and empirical risk minimisation."
---

(sec-about-computer-science)=
# Computer science

This area of [ModernMath](#sec-modernmath) is the area 68-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/68-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with ZF.

* [68Mxx Computer system organization](https://modernmath.com/msc/68Mxx/): architecture,
  networks and protocols, distributed systems, fault tolerance, performance, and
  security.
* [68Nxx Theory of software](https://modernmath.com/msc/68Nxx/): programming languages,
  logic and functional programming, compilers, operating systems, and software
  engineering.
* [68Pxx Theory of data](https://modernmath.com/msc/68Pxx/): data structures, searching
  and sorting, databases, information retrieval, encryption, privacy, and coding.
* [68Qxx Theory of computing](https://modernmath.com/msc/68Qxx/): polynomial time, the
  class NP and its complete problems, quantum query models for Boolean functions, with
  successive and with parallel queries, the number of queries needed at small error, and
  the learning of predictors from a sample by empirical risk minimisation.
* [68Rxx Discrete mathematics in relation to computer science](https://modernmath.com/msc/68Rxx/):
  the insertion-deletion distance of words, and combinatorics, satisfiability, graphs, metric
  embeddings, and combinatorics on words.
* [68Txx Artificial intelligence](https://modernmath.com/msc/68Txx/): learning, neural
  networks, pattern recognition, problem solving, knowledge representation, reasoning
  under uncertainty, robotics, machine vision, and natural language processing.
* [68Uxx Computing methodologies and applications](https://modernmath.com/msc/68Uxx/):
  digital topology, computer graphics, computational geometry, computer-aided design,
  and the processing of images and texts.
* [68Vxx Computer science support for mathematical research and practice](https://modernmath.com/msc/68Vxx/):
  computer-assisted proofs, theorem provers, the formalization of mathematics,
  mathematical knowledge management, and digital libraries.
* [68Wxx Algorithms in computer science](https://modernmath.com/msc/68Wxx/): parallel,
  distributed, randomized, approximation, and online algorithms, symbolic computation,
  algorithms on strings, and the analysis of algorithms.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

The two pages on quantum queries follow the unrefereed preprint of Luca Blanchi {cite}`BlanchiQuantum2026`.

Cover and Hart's paper of 1967 gives the bounds for the error of the rule of the nearest neighbour in classification
{cite}`CoverHart1967`. The history of the page on empirical risk minimisation gives the details.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**68Pxx**](https://modernmath.com/msc/68Pxx/) Theory of data
  * [**68P05**](https://modernmath.com/msc/68P05/) Data structures: [`Mathlib/Data/Tree`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Data/Tree)
  * [**68P10**](https://modernmath.com/msc/68P10/) Searching and sorting: [`Mathlib/Data/List/Sort.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Data/List/Sort.lean)
* [**68Qxx**](https://modernmath.com/msc/68Qxx/) Theory of computing
  * [**68Q04**](https://modernmath.com/msc/68Q04/) Classical models of computation (Turing machines, etc.): [`Mathlib/Computability/TuringMachine`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Computability/TuringMachine), [`Mathlib/Computability/Encoding.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Computability/Encoding.lean), [`Mathlib/Computability/StateTransition.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Computability/StateTransition.lean)
  * [**68Q15**](https://modernmath.com/msc/68Q15/) Complexity classes (hierarchies, relations among complexity classes, etc.): [`Mathlib/Computability/TuringMachine/Computable.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Computability/TuringMachine/Computable.lean)
  * [**68Q42**](https://modernmath.com/msc/68Q42/) Grammars and rewriting systems: [`Mathlib/Computability/ContextFreeGrammar.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Computability/ContextFreeGrammar.lean)
  * [**68Q45**](https://modernmath.com/msc/68Q45/) Formal languages and automata: [`Mathlib/Computability/Language.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Computability/Language.lean), [`Mathlib/Computability/DFA.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Computability/DFA.lean), [`Mathlib/Computability/NFA.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Computability/NFA.lean), [`Mathlib/Computability/EpsilonNFA.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Computability/EpsilonNFA.lean), [`Mathlib/Computability/RegularExpressions.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Computability/RegularExpressions.lean), [`Mathlib/Computability/MyhillNerode.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Computability/MyhillNerode.lean)
  * [**68Q70**](https://modernmath.com/msc/68Q70/) Algebraic theory of languages and automata: [`Mathlib/Algebra/Order/Kleene.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Order/Kleene.lean)
* [**68Rxx**](https://modernmath.com/msc/68Rxx/) Discrete mathematics in relation to computer science
  * [**68R15**](https://modernmath.com/msc/68R15/) Combinatorics on words: [`Mathlib/Data/List/PeriodicityLemma.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Data/List/PeriodicityLemma.lean)
* [**68Wxx**](https://modernmath.com/msc/68Wxx/) Algorithms in computer science
  * [**68W30**](https://modernmath.com/msc/68W30/) Symbolic computation and algebraic computation: [`Mathlib/LinearAlgebra/Matrix/Determinant/Bird`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Determinant/Bird)
  * [**68W40**](https://modernmath.com/msc/68W40/) Analysis of algorithms: [`Mathlib/Computability/AkraBazzi`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Computability/AkraBazzi)
% end mathlib
