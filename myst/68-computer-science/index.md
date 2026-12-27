---
description: "Computer science, the area 68-XX of MSC2020 in ModernMath: quantum query models and worst-case bounds for Boolean functions."
---

(sec-about-computer-science)=
# Computer science

This area of [ModernMath](#sec-modernmath) is the area 68-XX of MSC2020, the
Mathematics Subject Classification. Permanent tags assigned in this area begin
with ZF.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary
codes; the [tree of ModernMath](https://modernmath.com/msc/68-XX/) shows the area with
its sub-areas and subjects.

A quantum algorithm can query a superposition of input positions. [](#sec-quantum-query-models) compares parallel queries with queries made in succession. [](#sec-quantum-query-complexity) asks how the number of queries needed for the hardest Boolean function changes as the allowed error decreases.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

The two pages follow the unrefereed preprint of Luca Blanchi {cite}`BlanchiQuantum2026`.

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
