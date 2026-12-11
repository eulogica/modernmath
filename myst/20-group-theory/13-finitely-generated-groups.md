(sec-fg-groups-classification)=
# Classification of finitely generated groups

The finitely generated groups with underlying set $\mathbb{N}$ form a standard
Borel space, on which isomorphism is an essentially countable Borel equivalence
relation. Thomas and Veličković showed that it is as complicated as such
a relation can be. The coarser relations of commensurability, virtual
isomorphism and quasi-isometry, which geometric group theory uses to compare
finitely generated groups, have been placed in the same hierarchy of Borel
reducibility by Thomas.

:::{prf:definition} The space of finitely generated groups
:label: def-fg-groups-space

Identify a group with underlying set $\mathbb{N}$ with the graph of its
multiplication, a point of $2^{\mathbb{N}^3}$. The infinite finitely generated
groups with underlying set $\mathbb{N}$ form a Borel subset $\mathcal{G}$ of
$2^{\mathbb{N}^3}$, hence a standard Borel space
(Section 1 of {cite}`Thomas2006Cayley`); it is an isomorphism-invariant Borel class
of countable structures, in the language of a ternary relation for the graph of
multiplication, and isomorphism of finitely generated groups is the
isomorphism relation $\cong$ of this class
(Section 2 of {cite}`ThomasVelickovic1999`). It is essentially countable
({prf:ref}`def-countable-er`) (Remark 3.26 of {cite}`Kechris2024`). Thomas also
works in Grigorchuk's Polish space of marked groups, whose points are the
isomorphism types of finitely generated groups with a finite sequence of
generators (Section 1 of {cite}`Thomas2009`).
:::

:::{prf:theorem} Thomas–Veličković
:label: thm-thomas-velickovic

Isomorphism of finitely generated groups is a universal essentially countable
Borel equivalence relation: ${\cong}\sim_BE_\infty$ on $\mathcal{G}$
(Theorem 3 of {cite}`ThomasVelickovic1999`). This confirms a conjecture of Hjorth and
Kechris (abstract of {cite}`ThomasVelickovic1999`). The proof assigns to each non-empty
proper subset $S$ of the free group $F_2$ a finitely generated group $G_S$, given by a
presentation over the wreath product of the group of order two by $F_2$, such
that $G_S\cong G_T$ exactly when $S$ and $T$ lie in the same orbit of the
holomorph of $F_2$ (Theorem 2 of {cite}`ThomasVelickovic1999`), and shows that this
orbit equivalence relation is a universal countable Borel equivalence relation
(Theorem 1 of {cite}`ThomasVelickovic1999`). The proofs are arguments in
combinatorial group theory (Introduction of {cite}`ThomasVelickovic1999`).
:::

:::{prf:theorem} Thomas–Veličković
:label: thm-conjugacy-subgroups-f2

The free group $F_2$ acts by conjugation on the compact space of its subgroups,
and the orbit equivalence relation of this action is a universal countable Borel
equivalence relation (Theorem 7 of {cite}`ThomasVelickovic1999`). This strengthens a
theorem of Stuck and Zimmer that it is not smooth
(Introduction of {cite}`ThomasVelickovic1999`). The same holds for every countable
group that contains $F_2$, by a theorem of Andretta, Camerlo and Hjorth
(Theorem 11.11 of {cite}`Kechris2024`).
:::

:::{prf:theorem} Thomas
:label: thm-commensurability

Two groups are *commensurable* if they have isomorphic subgroups of finite
index. On $\mathcal{G}$, isomorphism and commensurability are Borel bireducible
(Theorem 1.1 of {cite}`Thomas2009`), so commensurability is also a universal
essentially countable Borel equivalence relation
(Section 11.2.2 of {cite}`Kechris2024`). But there is no Borel reduction $f$ of
commensurability to isomorphism such that $f(G)$ is commensurable with $G$ for
every $G\in\mathcal{G}$ (Theorem 1.3 of {cite}`Thomas2009`): there is no Borel way of
selecting an isomorphism class within each commensurability class
(abstract of {cite}`Thomas2009`).
:::

:::{prf:theorem} Thomas
:label: thm-virtual-isomorphism

Groups $G_1$ and $G_2$ are *virtually isomorphic* if there are subgroups
$N_i\leq H_i\leq G_i$, for $i=1,2$, such that $H_i$ has finite index in $G_i$,
$N_i$ is a finite normal subgroup of $H_i$, and $H_1/N_1\cong H_2/N_2$. Virtual
isomorphism $\approx$ is a Borel equivalence relation on $\mathcal{G}$, and
${\cong}<_B{\approx}$ (Section 1 and Theorem 1.5 of {cite}`Thomas2003BLMS`). For a
fixed infinite finitely generated simple group $S$, the map
$A\mapsto(\mathrm{Alt}(5)\wr A)\wr S$ is a Borel reduction of $\cong$ to $\approx$
(Section 1 and Theorem 1.1 of {cite}`Thomas2003BLMS`); conversely $E_1\leq_B{\approx}$
(Theorem 1.4 of {cite}`Thomas2003BLMS`), so that $\approx$ is not Borel reducible to
the orbit equivalence relation of any Borel action of a Polish group
({prf:ref}`thm-e1-orbit`), and in particular not to $\cong$.
:::

:::{prf:theorem} Thomas
:label: thm-quasi-isometry-fg

Quasi-isometry of finitely generated groups is not smooth on $\mathcal{G}$
(Theorem 3.6 of {cite}`Thomas2006Cayley`). This strengthens a theorem of Bowditch,
that there are $2^{\aleph_0}$ finitely generated groups up to quasi-isometry
(Section 3 of {cite}`Thomas2006Cayley`). Thomas also shows that there is no Borel map
assigning to each $G\in\mathcal{G}$ a finite generating set $f(G)$ such that
isomorphic groups receive isomorphic Cayley graphs
(Theorem 1.1 of {cite}`Thomas2006Cayley`).
:::

:::{prf:remark}
:label: rem-quasi-isometry-problems

Virtually isomorphic groups are quasi-isometric. Thomas conjectured that
isomorphism is strictly Borel reducible to quasi-isometry on $\mathcal{G}$
(Conjecture 1.6 of {cite}`Thomas2003BLMS`), and asked whether the same holds for
virtual isomorphism (Question 1.7 of {cite}`Thomas2003BLMS`). He also conjectured
that there is no Borel way of selecting an isomorphism class, or a virtual
isomorphism class, within each quasi-isometry class
(Conjectures 4.1 and 4.2 of {cite}`Thomas2009`). LogicArtificialis proved the first conjecture
({prf:ref}`thm-map-preprints`) and the first non-selection conjecture
({prf:ref}`cor-qo-nonselection`), answered the question affirmatively
({prf:ref}`thm-map-vi-qi`), and proved the second non-selection conjecture
({prf:ref}`cor-qk-answers`).
:::

:::{prf:theorem} Williams
:label: thm-williams-embeddability

A Borel quasi-order on a standard Borel space is *countable* if every
element has only countably many predecessors, and a countable Borel quasi-order
is *universal* if every countable Borel quasi-order is Borel reducible to it
(Section 1 of {cite}`Williams2014`). The embeddability quasi-order of finitely
generated groups is a universal countable Borel quasi-order; in particular,
bi-embeddability of finitely generated groups is a universal countable Borel
equivalence relation (Theorem 1.6 and Corollary 6.10 of {cite}`Williams2014`; Theorem 11.17 of {cite}`Kechris2024`). This answers a question of Louveau and Rosendal
(Section 1 of {cite}`Williams2014`).
:::

:::{prf:remark}
:label: rem-fg-other-universal

Kechris lists further isomorphism relations that are Borel bireducible with
$E_\infty$: isomorphism of $2$-generated groups (Hjorth), of fields of finite
transcendence degree over $\mathbb{Q}$ (Thomas and Veličković), and of
locally finite trees (Jackson, Kechris and Louveau)
(Theorem 11.10 of {cite}`Kechris2024`).
:::
