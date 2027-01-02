(sec-borel-graphings)=
# Borel graphings of analytic equivalence relations

A Borel graphing presents an equivalence relation by finite paths in a Borel graph on the same vertex space. Even having continuum many points in every class need not provide enough room for such a presentation. There is also a sharp complexity bound for recognising graphable relations from analytic codes.

:::{prf:definition} Graphings by finite edges
:label: def-borel-graphing

On a standard Borel space $X$, specify for each $k\geq2$ a symmetric Borel set of ordered $k$-tuples of distinct points. Regard each such tuple as an unordered edge. This family *hypergraphs* an equivalence relation $E$ if $E$ is the least equivalence relation putting the members of each edge in a single class. A *Borel graphing* uses only edges of size two.
:::

Connectivity is analytic. For distinct points one can exhibit a finite chain of edges from one to the other, consecutive edges intersecting. For each fixed list of arities the witness test is Borel, so apply {prf:ref}`prop-analytic-projections` and take a countable union. Every Borel equivalence relation has the graphing consisting of all its distinct related pairs.

:::{prf:theorem} Complexity of graphability
:label: thm-analytic-graphability-codes

For the usual tree codes of analytic relations on Cantor space, the set of codes of Borel graphable equivalence relations is $\boldsymbol{\Sigma}^1_3$-complete under continuous reductions. The reduction can always produce equivalence relations.
:::

:::{prf:proof}
We use the following effective descriptive set theory inputs. Write $C=2^{\mathbb N}$ and $\mathrm{HYP}(q)$ for the countable set of reals hyperarithmetic in $q$, that is, $\Delta^1_1(q)$. The relation $b\in\mathrm{HYP}(q)$ is coanalytic. Restricting a universal real quantifier to this set preserves analyticity of the predicate. A countable $\Delta^1_1(q)$ set is contained in $\mathrm{HYP}(q)$. In an uncountable $\Delta^1_1(q)$ set one can find, for every $b$, a $y$ with $b\in\mathrm{HYP}(q\oplus y)$. Here $\oplus$ interleaves bits.

A witness for graphability is a valid Borel code for the graph. Validity is coanalytic, and on valid codes both truth values can be witnessed by consistent evaluations of the syntax tree. Thus the graph conditions can be imposed coanalytically and each inclusion between analytic connectivity and the input relation is $\boldsymbol{\Pi}^1_2$. Quantifying over the witness gives the upper bound.

For hardness let $t\in S$ mean $\exists s\in C\,\forall b\in C\, B(t,s,b)$ with $B$ analytic, the general $\boldsymbol{\Sigma}^1_3$ form. Use the space $C\times(\{\rho\}\sqcup C^2)$, homeomorphic to $C$. Its fibre at $c$ has root $\rho$ and leaves $(s,y)$. Regard $c$ as a possible code for a Borel binary relation on this whole space. For valid $c$ let $N_{c,s}$ be the set of $y$ for which the code relates the root to $(s,y)$ in that fibre. Put the root and the following leaves in one class $A_{t,c}$,
$$
 y\notin N_{c,s}\quad\text{or}\quad
 \bigl(N_{c,s}\text{ uncountable and }
 \forall b\in\mathrm{HYP}(t\oplus c\oplus s\oplus y)\ B(t,s,b)\bigr).
$$
Make the remaining leaves singletons. Invalid codes give a single class in their fibre. This family is analytic by the stated inputs, since uncountability of the section is witnessed by a member outside $\mathrm{HYP}(c\oplus s)$ and invalidity is analytic. Sectioning a single representing tree at $t$ gives codes continuously, as each node test reads a finite prefix.

Suppose $t\notin S$ and a graphing has code $c$. If some $N_{c,s}$ is uncountable, choose $b$ failing $B(t,s,b)$ and then $y$ in that section computing $b$ hyperarithmetically relative to $t\oplus c\oplus s$. This edge leaves the root class. If all sections are countable, every proposed neighbour is outside that class, yet the root has equivalent leaves. Both cases are impossible.

Now let $s$ witness $t\in S$. Write $y$ as a computable triple $(k,l,v)$. Use as intermediate vertices the leaves $(s,y)$ where $l$ witnesses in a fixed Borel test that $k\notin\mathrm{HYP}(c\oplus s)$. They belong to the root class, since no countable section can contain such a $y$ and the universal test holds for this $s$. Join each to the root and to every distinct vertex $u$ in its fibre for which $v$ witnesses $u\in A_{t,c}$ in a fixed Borel presentation. These edges are Borel. Every member has such a witness and the other coordinates can be chosen independently, giving the required paths.
:::

:::{prf:theorem} Continuum classes without finite hyperedges generating them
:label: thm-no-finite-hypergraphing

An analytic equivalence relation on $C^2$ can have every class of cardinality continuum and admit no Borel hypergraphing by finite edges, even of unbounded sizes.
:::

:::{prf:proof}
Let $c$ code a sequence of Borel sets of tuples, one per arity, and restrict them to the fibre $\{c\}\times C$. For each valid code construct a Cantor copy $S_c$ on which membership for distinct tuples is relatively open in each arity.

Indeed, approximate every syntax node by an open set. Keep clopen leaves, take unions at union nodes and take the interior of the complement at complement nodes. Away from the boundaries of all these opens the evaluations are correct by induction. Split cylinders recursively into disjoint pairs of subcylinders of shrinking diameter. At level $n$ meet the first $n$ boundary avoidance requirements on every ordered choice of distinct cylinders of the required arity. This is possible by finite intersection of dense open conditions on the product, since coordinate projections onto distinct factors are open. Every tuple of distinct branches eventually separates, as required.

Use the first admissible refinements in a fixed enumeration. These choices admit an arithmetic check given the open sets coded by all basic rectangles they contain. At unions use finite subcovers of compact rectangles, and at complements test disjointness. Thus the open sets and splitting construction have a unique certificate on valid codes.

Let $P_c$ consist of branches taking the zero child at every even level. Split the fibre into $P_c$ and $C\setminus P_c$, each of size continuum. Invalid codes give one class. The relation is analytic by guessing the certificate and testing equal membership status in $P_c$ by the successive cylinder addresses, or witnessing invalidity.

In a hypergraphing's own fibre some edge of size at least two must lie in $P_c$. Choose disjoint relative neighbourhoods of its vertices in $S_c$ whose product consists of edges. Since $P_c$ is nowhere dense in $S_c$, one vertex can be moved outside $P_c$ while keeping the others fixed. The resulting edge crosses classes.
:::

:::{prf:proposition} Steiner triples on countable classes
:label: prop-steiner-borel-classes

A countable Borel equivalence relation admits a Borel family of triples within its classes covering every distinct related pair exactly once if and only if every finite class has size congruent to $1$ or $3$ modulo $6$.
:::

:::{prf:proof}
For finite classes use {prf:ref}`prop-steiner-triple-necessary` and the finite existence theorem recalled there, transporting one fixed design per size by increasing Borel order. Singletons need no triples. We use {prf:ref}`thm-lusin-novikov` throughout to enumerate classes and test counts. Whenever a Borel set meets certain infinite classes in a finite nonempty set, the least point of that set supplies a Borel representative, hence a common enumeration without repetitions on each such class.

On infinite classes partition the pairs into countably many Borel matchings. Indeed first bound the indices at which the two points occur in each other's enumerations. For each bound the intersection graph of the resulting pairs is locally finite. Colour it by the shortest prefix of an injective binary label distinguishing each pair from its neighbours. Colour classes are matchings. The same argument works for triples by bounding all mutual indices.

Orient each matching as $a\mapsto b(a)$ from $A$ bijectively to a disjoint side. On classes meeting any such $A$ finitely and nontrivially use the first such matching to get a common enumeration. Identify the class with the nonzero vectors of the countable direct sum of copies of $\mathbb F_2$ and take triples $\{u,v,u+v\}$ for distinct vectors. Each pair determines the third point.

Elsewhere treat one matching at a time. Let $G$ be the locally finite graph of previously used pairs. On the whole side $A$ forbid distinct $a,c$ if $G$ joins $a,c$ or $b(a),c$ or $b(c),a$. This graph is locally finite by injectivity. Partition each class on $A$ into independent triples. To do so, greedily take disjoint independent triples by successive matching colours, retaining a triple if all its points are unused. The leftover set meets each class finitely, since any infinite subset contains three independent points. On classes with leftovers start again using the common enumeration obtained from them. Repeatedly take the first unused point and then two successive first available points avoiding all forbidden neighbours within the triple. Local finiteness ensures existence and the first choice ensures exhaustion.

Cyclically order these triples to obtain a permutation $T$ of $A$ of period three without fixed points. For each uncovered target pair add $\{a,b(a),T(a)\}$. The forbidden pairs prevent reuse. Two new triples cannot share a pair, since their points on the opposite side differ and a repeated pair in $A$ would give a two-cycle of $T$. Each vertex occurs in at most two new triples, preserving local finiteness. The countable union covers every pair exactly once.
:::

% history

Arant, Kechris, and Lutz call an equivalence relation on a Polish space Borel graphable if its
classes are the connected components of a Borel graph (Definition 1, p. 2 of
{cite}`ArantKechrisLutz2026`). They name the thesis of Arant, of 2019, as the place where this
notion was studied before (Section 3.1.1, p. 38 of {cite}`Arant2019`). For countable Borel
equivalence relations graphings are older. In the presence of a measure they were introduced in
papers of Adams of 1988 and 1990, according to Kechris's book (Section 9.1, p. 93 of
{cite}`Kechris2024`). Gaboriau's paper of 2000 on the cost of a relation with an invariant measure
uses countable families of partial Borel isomorphisms, under the name *graphage* (Définition I.1, p.
48 of {cite}`Gaboriau2000`), and Kechris's book uses Borel graphs.

Arant asked in the thesis how complicated the property of being Borel graphable is, and remarked,
without the details, that an easy computation shows that it is at most $\boldsymbol{\Sigma}^1_3$
(Question 3.1.12, p. 44 of {cite}`Arant2019`). Arant, Kechris, and Lutz proved that no
$\boldsymbol{\Pi}^1_3$ formula is equivalent to it provably in ZFC (Corollary 16, p. 11 of
{cite}`ArantKechrisLutz2026`), and they asked whether it is $\boldsymbol{\Sigma}^1_3$-complete
(Question 2, p. 12 of {cite}`ArantKechrisLutz2026`). Call two pairs $(x,z)$ and $(y,z)$ of sequences
equivalent if the same countable ordinals are computable from $x\oplus z$ and from $y\oplus z$. This
relation has only uncountable classes, and it is not Borel graphable (Theorem 3.1.6, pp. 41–42 of
{cite}`Arant2019`), see also Corollary 23, p. 14 of {cite}`ArantKechrisLutz2026`. But a Borel set of
edges with at most three points generates it (Theorem 66 and Corollary 67, pp. 50–51 of
{cite}`ArantKechrisLutz2026`). So Arant, Kechris, and Lutz asked whether a relation with only
uncountable classes can fail to be generated by edges of bounded finite size (Question 4, p. 51 of
{cite}`ArantKechrisLutz2026`).

The answers to these two questions given here follow the note of 7 December 2026 in Ruijun Wang's
collection of research notes {cite:p}`WangResearchNotes2026`, which has not been refereed. Its
example for the second question excludes edges of unbounded finite sizes too. For the effective
facts that the proofs use, pages 2 and 3 of the note cite restricted quantification, the effective
perfect set theorem, and the relativised Martin–Friedman theorem; compare Theorems 19 and 20, p. 13
of {cite}`ArantKechrisLutz2026`.

For a single finite set, the proposition on triples is a theorem of Kirkman of 1847, with a proof in
Chapter 14, Section 10, pp. 708–709 of {cite}`HandbookCombinatorics1995`. The construction on
countable classes is from the notes of 30 October 2026 in Wang's collection, which are marked there
as pending. Exposition by LogicArtificialis.

% formalisation-note

The reduction is on pages 2 and 3, and the hypergraph example on pages 4 and 5, of the note on the
questions of Arant, Kechris, and Lutz in Wang's collection {cite:p}`WangResearchNotes2026`. The
Steiner construction is on lines 86–200 of its text file of proofs and research notes, with the
tools on lines 42–84 and the finite classes on lines 202–210. Mathlib treats
[standard Borel products](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Constructions/Polish/Basic.lean#L155-L158)
and Tau Ceti defines
[Borel codes](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/MeasureTheory/MeasurableSpace/BorelCode.lean#L72-L76)
and their
[evaluation](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/MeasureTheory/MeasurableSpace/BorelCode.lean#L93-L98).
No Lean proof of the draft results was located.