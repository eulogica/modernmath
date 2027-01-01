---
description: "Information and communication theory: codes on a finite alphabet, prefix-free and uniquely decodable codes, Kraft's inequality, Shannon entropy and conditional entropy, and the Hamming distance."
---

(sec-about-information-and-communication-theory)=
# Information and communication theory, circuits

This area of [ModernMath](#sec-modernmath) is the area 94-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/94-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with ZI.

* [94Axx Communication, information](https://modernmath.com/msc/94Axx/): prefix-free and uniquely
  decodable codes, Shannon entropy, the entropy and the conditional entropy of partitions, and the
  entropy of signed Poisson sums.
* [94Bxx Theory of error-correcting codes and error-detecting codes](https://modernmath.com/msc/94Bxx/):
  the Hamming distance.
* [94Cxx Circuits, networks](https://modernmath.com/msc/94Cxx/): circuit theory,
  switching theory with Boolean algebras, the detection of faults, and applications of
  graph theory and design theory.
* [94Dxx Miscellaneous topics in information and communication theory](https://modernmath.com/msc/94Dxx/):
  fuzzy sets and Boolean functions in information and communication theory.

**Conventions.** An alphabet is a finite set. A word is a finite sequence of
elements of an alphabet, the empty word is allowed, and a code is a set of words.
The Hamming distance is defined for an arbitrary finite product of sets: the index
set is finite, and the value at each index lies in a set of its own. When the
distance is compared with a weight, each of those sets is an additive group.
Logarithms in entropies are natural logarithms.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Shannon's paper of 1948 defines the entropy of finitely many probabilities and the conditional entropy
(Section 6, pp. 392–396 of {cite}`Shannon1948`). The page on the [entropy of partitions](#sec-entropy-of-partitions) treats them for
partitions of a probability space into countably many sets.

In his thesis of 1949 Kraft derived the inequality on the lengths of the words of a finite binary code in which no word begins
with a shorter one (pp. 20–22 and 26 of {cite}`Kraft1949`). McMillan extended it in 1956 to the uniquely decodable codes
{cite:p}`McMillan1956`, as MacKay reports (Section 5.2, p. 95 of {cite}`MacKay2003`). The page on [prefix-free and uniquely decodable codes](#sec-prefix-free-codes) proves it for
every prefix-free code, finite or infinite, and for every finite uniquely decodable code.

Hamming defined in 1950 the distance of two binary sequences, as the number of the places in which they differ, in order
to study codes that detect or correct errors (Section 5, p. 155 of {cite}`Hamming1950`). The page on the [Hamming distance](#sec-hamming-distance)
defines it for a finite product of arbitrary sets, where it is a metric; when each of the sets is an additive group, the
distance is the weight of a difference.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**94-XX**](https://modernmath.com/msc/94-XX/) Information and communication theory, circuits: [`Mathlib/InformationTheory`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/InformationTheory)
* [**94Axx**](https://modernmath.com/msc/94Axx/) Communication, information
  * [**94A17**](https://modernmath.com/msc/94A17/) Measures of information, entropy: [`Mathlib/InformationTheory/KullbackLeibler`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/InformationTheory/KullbackLeibler), [`Mathlib/Analysis/SpecialFunctions/BinaryEntropy.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/BinaryEntropy.lean)
  * [**94A45**](https://modernmath.com/msc/94A45/) Prefix, length-variable, comma-free codes: [`Mathlib/InformationTheory/Coding`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/InformationTheory/Coding)
* [**94Bxx**](https://modernmath.com/msc/94Bxx/) Theory of error-correcting codes and error-detecting codes: [`Mathlib/InformationTheory/Hamming.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/InformationTheory/Hamming.lean)
% end mathlib
