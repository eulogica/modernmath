(sec-countable-structures)=
# Classification by countable structures

Isomorphism of countable structures is the orbit equivalence relation of the
logic action of $S_\infty$. Classifying a problem by countable structures,
considered up to isomorphism, is a natural generalisation of concrete
classification. Isomorphism of countable graphs, trees, linear orders, groups
and fields is the most complicated problem of this kind, and it is not Borel.
Above every Borel equivalence relation sits its Friedman–Stanley jump.

:::{prf:definition} The logic action
:label: def-logic-action

Let $L=\{R_i\}_{i\in I}$ be a countable relational language, $R_i$ an
$n_i$-ary relation symbol. The space $\mathrm{Mod}(L)$ of $L$-structures with
universe $\mathbb{N}$ is identified with $\prod_{i\in I}2^{\mathbb{N}^{n_i}}$,
a compact Polish space. The *logic action* of $S_\infty$ on
$\mathrm{Mod}(L)$ is given by $g\cdot M=N$ if and only if
$R_i^N(k_1,\dots,k_{n_i})\iff R_i^M(g^{-1}(k_1),\dots,g^{-1}(k_{n_i}))$ for
all $i$ and $k_1,\dots,k_{n_i}$. It is continuous, and $g\cdot M=N$ if and only
if $g$ is an isomorphism of $M$ onto $N$, so its orbit equivalence relation is
the isomorphism relation $\cong_L$ (Section 3.6 of {cite}`Gao2009`).
:::

:::{prf:theorem} Becker–Kechris
:label: thm-logic-action-universal-bc

If $L$ contains relation symbols of unbounded arity, then the logic action on
$\mathrm{Mod}(L)$ is a universal Borel $S_\infty$-space: every Borel
$S_\infty$-space admits a Borel injection into $\mathrm{Mod}(L)$ that commutes
with the actions (Theorem 2.7.3 of {cite}`BeckerKechris1996`; Theorem 3.6.1 of {cite}`Gao2009`).
:::

:::{prf:definition} Classification by countable structures
:label: def-classifiable

An equivalence relation $E$ *admits classification by countable
structures* if $E\leq_B{\cong_L}$ for some countable language $L$
(Definition 2.38 of {cite}`Hjorth2000`).
:::

:::{prf:theorem} Becker–Kechris
:label: thm-non-archimedean-classifiable

Let $G$ be a closed subgroup of $S_\infty$ and $X$ a Polish $G$-space. Then
$E^X_G$ admits classification by countable structures
(Theorem 2.39 of {cite}`Hjorth2000`).
:::

:::{prf:definition} Borel complete classes
:label: def-borel-complete

A class $\mathcal{C}$ of countable structures that is an invariant Borel subset
of $\mathrm{Mod}(L)$ is *Borel complete* if isomorphism on $\mathcal{C}$
is Borel bireducible with the universal orbit equivalence relation of Borel
$S_\infty$-spaces (Definition 13.1.1 of {cite}`Gao2009`); Friedman and Stanley
call $\mathcal{C}$ Borel complete if every invariant Borel class of countable
structures is Borel reducible to it (Definition 3 of {cite}`FriedmanStanley1989`).
:::

:::{prf:theorem}
:label: thm-graphs-complete

The class of countable graphs is Borel complete
(Theorem 13.1.2 of {cite}`Gao2009`).
:::

:::{prf:theorem} {cite:t}`FriedmanStanley1989`
:label: thm-friedman-stanley-complete

The classes of countable trees and of countable linear orders are Borel
complete (Theorems 1 and 3 of {cite}`FriedmanStanley1989`; Theorems 13.2.1 and 13.3.2 of {cite}`Gao2009`). So are the class of countable
groups, by a theorem of Mekler, and the class of countable fields of
characteristic $0$ (Theorems 7 and 10 of {cite}`FriedmanStanley1989`). Friedman
and Stanley state the same for fields of prime characteristic; a note added in
proof records that this case needs further arguments
{cite}`FriedmanStanley1989`.
:::

:::{prf:theorem} {cite:t}`FriedmanStanley1989`
:label: thm-complete-analytic

The isomorphism relation of a Borel complete class is a complete analytic set
(Theorem 4 of {cite}`FriedmanStanley1989`). In particular, isomorphism of countable
graphs is analytic but not Borel.
:::

:::{prf:definition} The Friedman–Stanley jump
:label: def-jump

Let $E$ be a Borel equivalence relation on a standard Borel space $X$. Its
*jump* $E^+$ is the equivalence relation on $X^{\mathbb{N}}$ given by
$(x_n)\mathrel{E^+}(y_n)$ if and only if
$\{[x_n]_E : n\in\mathbb{N}\}=\{[y_n]_E : n\in\mathbb{N}\}$
(Definition 8.3.1 of {cite}`Gao2009`). It is Borel, and $E\leq_BE^+$. We write
${=^+}$ for $\mathrm{id}(2^{\mathbb{N}})^+$, which identifies two sequences of
points of $2^{\mathbb{N}}$ when they enumerate the same set
(Section 8.5 of {cite}`Gao2009`).
:::

:::{prf:theorem} Friedman–Stanley
:label: thm-jump-increases

If $E$ is a Borel equivalence relation with more than one class, then
$E<_BE^+$ (Theorem 8.3.6 of {cite}`Gao2009`). Gao gives Harrington's proof of a
theorem of Friedman on Borel diagonalisation, which uses Borel determinacy
(Section 8.3 of {cite}`Gao2009`).
:::

:::{prf:proposition}
:label: prop-countable-below-jump

Every countable Borel equivalence relation is Borel reducible to ${=^+}$; in
particular $E_\infty\leq_B{=^+}$ (Exercise 8.3.3 of {cite}`Gao2009`).
:::

:::{prf:proof}
Let $E$ be a countable Borel equivalence relation on $X$. By
{prf:ref}`thm-feldman-moore`, $E=E^X_G$ for a Borel action of a countable
group $G=\{g_0,g_1,\dots\}$. By {prf:ref}`thm-isomorphism-theorem` there is
a Borel injection $i\colon X\to2^{\mathbb{N}}$. The map
$f(x)=(i(g_n\cdot x))_n$ is Borel, and $f(x)$ enumerates the set $i([x]_E)$.
Since $i$ is injective, $x\mathrel{E}y$ if and only if $i([x]_E)=i([y]_E)$, if
and only if $f(x)\mathrel{=^+}f(y)$.
:::

:::{prf:remark}
:label: rem-jump-orbit

On the set of injective sequences in $(2^{\mathbb{N}})^{\mathbb{N}}$, ${=^+}$
is the orbit equivalence relation of $S_\infty$ permuting the coordinates, and
${=^+}$ is Borel bireducible with its restriction to that set
(Lemma 10.3.4 of {cite}`Gao2009`). So ${=^+}$ admits classification by countable
structures.
:::
