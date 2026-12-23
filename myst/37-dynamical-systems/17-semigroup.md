(sec-semigroup)=
# The semigroup structure of the greatest ambit

The universal property of the greatest ambit turns it into a compact
semigroup. Minimal flows inside it are minimal ideals, and comparing it with
the enveloping semigroup of the universal minimal flow leads to Ellis's
problem and to Pestov's conjecture. If one works with right actions instead, the semigroups are
left topological rather than right topological.

:::{prf:definition} Right topological semigroups
:label: def-rt-semigroup

A *compact right topological semigroup* is a semigroup $S$ with a compact
topology in which, for every $q\in S$, the map $p\mapsto pq$ is continuous. An
element $u\in S$ is an *idempotent* if $uu=u$. A *left ideal* is a
nonempty set $I\subseteq S$ with $SI\subseteq I$. Terminology varies: such
semigroups are also called left topological.
:::

:::{prf:proposition}
:label: prop-ambit-semigroup

For $x\in S(G)$, let $\rho_x\colon(S(G),1)\to(\overline{Gx},x)$ be the morphism
of ambits given by {prf:ref}`prop-greatest-ambit`, and put
$yx=\rho_x(y)$. This makes $S(G)$ a compact right topological semigroup with
identity $1$, in which left multiplication by $g\in G$ is the action of $g$.
:::

:::{prf:proof}
Right multiplication by $x$ is $\rho_x$, which is continuous. Since $\rho_x$ is
a $G$-map with $\rho_x(1)=x$, we get $gx=\rho_x(g)$ for $g\in G$; also
$\rho_1$ is the identity, so $y1=y$. For associativity, $\rho_z\circ\rho_x$ is
a $G$-map sending $1$ to $xz$, hence a morphism of ambits
$(S(G),1)\to(\overline{Gxz},xz)$, so it equals $\rho_{xz}$ by uniqueness;
that is, $(yx)z=y(xz)$.
:::

:::{prf:proposition}
:label: prop-minimal-ideals

1. The subflows of $S(G)$ are exactly its closed left ideals, and its
   minimal subflows are exactly its minimal left ideals. Each of them is
   isomorphic to $M(G)$.
2. Every minimal left ideal $M$ contains an idempotent $u$, and
   $p\mapsto pu$ is a $G$-map $S(G)\to M$ that restricts to the identity on
   $M$. In particular $M(G)$ is a retract of $S(G)$.

:::

:::{prf:proof}
(1) A left ideal is invariant under left multiplication by $G$. Conversely, if
$Y$ is a subflow, $x\in Y$, and $y=\lim g_i$ with $g_i\in G$, then
$yx=\lim g_ix\in Y$, by continuity of $\rho_x$. Every left ideal contains a
left ideal $S(G)x=\rho_x(S(G))$, which is closed, so minimal left ideals are
closed and are the minimal subflows. They are isomorphic to $M(G)$ by
{prf:ref}`cor-umf-in-ambit`.

(2) A minimal left ideal $M$ is a closed subsemigroup, and every compact right
topological semigroup contains an idempotent, by the Ellis–Numakura lemma, which is given here
without proof. Let $u\in M$ be an idempotent. Then
$S(G)u$ is a left ideal contained in $M$, so $M=S(G)u$, and $pu=p$ for every
$p=qu\in M$. The map $p\mapsto pu$ is continuous, and it is a $G$-map by
associativity.
:::

:::{figure} ../../figures/minimal-ideals.svg
:name: fig-minimal-ideals
:figclass: enc-figure
:alt: The greatest ambit S(G) with two minimal left ideals M and M', an idempotent u in M, and the retraction of S(G) onto M sending p to pu
:width: 100%

{prf:ref}`prop-minimal-ideals`: the minimal left ideals $M$, $M'$, … of $S(G)$ are its minimal subflows, each isomorphic to $M(G)$. An idempotent $u\in M$ gives the $G$-map $p\mapsto pu$ from $S(G)$ onto $M$, which is the identity on $M$, so $M(G)$ is a retract of $S(G)$.
:::

:::{prf:definition} Enveloping semigroup
:label: def-enveloping

The *enveloping semigroup* $E(X)$ of a $G$-flow $X$ is the closure, in
the product space $X^X$, of the set of maps $x\mapsto gx$ for $g\in G$. It is a
compact right topological semigroup under composition, and $G$ acts on it by
$(gp)(x)=g\,p(x)$; with the identity map as base point, it is a $G$-ambit. By
{prf:ref}`prop-greatest-ambit` there is a canonical morphism of ambits
$S(G)\to E(M(G))$.
:::

:::{prf:remark}
:label: rem-ellis-question-semigroup

Ellis's problem ({prf:ref}`rem-ellis-problem`) asks whether the canonical
map $S(G)\to E(M(G))$ is always an isomorphism. For a nontrivial extremely
amenable group it is not, since $E(M(G))$ is a point while $S(G)$ is not.
:::

:::{prf:theorem} Monothetic groups and the integers
:label: thm-glasner-monothetic

1. There is an infinite monothetic Polish group (one with a dense cyclic
   subgroup) that is extremely amenable.
2. For $\mathbb{Z}$ with the discrete topology, the greatest ambit
   $\beta\mathbb{Z}$ is not isomorphic to $E(M(\mathbb{Z}))$.

:::

:::{prf:conjecture} Pestov's conjecture
:label: conj-pestov

For a topological group $G$, the canonical map $S(G)\to E(M(G))$ is an
isomorphism if and only if $G$ is precompact, that is, isomorphic to a
subgroup of a compact group.
:::

:::{prf:remark}
:label: rem-pestov-conjecture

If $G$ is precompact, $S(G)$, $M(G)$, and $E(M(G))$ are all isomorphic to the
completion of $G$, which is a compact group; compare
{prf:ref}`ex-umf-compact`. So the conjecture concerns non-precompact
groups. The canonical map is an isomorphism if and only if
the retractions of $S(G)$ onto a fixed minimal subflow, as in
{prf:ref}`prop-minimal-ideals`, separate the points of $S(G)$.
:::

:::{prf:theorem} Infinite discrete groups
:label: thm-gtwz

Pestov's conjecture holds for discrete groups: if $G$ is an infinite discrete
group, then $\beta G$ is not isomorphic to $E(M(G))$.
:::

:::{prf:theorem} Automorphism groups of homogeneous structures
:label: thm-bartosova-zucker

Let $G$ be $S_\infty$, the automorphism group of a random $K_n$-free graph, or
the automorphism group of a random $r$-uniform hypergraph. Then $S(G)$ is not
isomorphic to $E(M(G))$.
:::

:::{prf:remark}
:label: rem-bartosova-zucker

The proof of {prf:ref}`thm-bartosova-zucker` uses the explicit universal minimal flows of
[](#sec-kpt-umf) and only works when $M(G)$ is metrizable. The
proof of {prf:ref}`thm-gtwz` is of a different kind: it relies on a
disjointness property that groups with metrizable universal minimal flow
never have.
:::

% history

Ellis introduced the enveloping semigroup of a flow in 1960 {cite:p}`Ellis1960Semigroup`. The
existence of idempotents in compact semigroups goes back to papers of Numakura of 1952
{cite:p}`Numakura1952` and of Ellis of 1958 {cite:p}`Ellis1958`. The semigroup structure of the
greatest ambit is developed for discrete groups in the lectures of Ellis of 1969
{cite:p}`Ellis1969`. For topological groups the text follows the appendix of a paper of
Uspenskij, who derives the uniqueness of the universal minimal flow from it (Theorems 3.1 and
3.2 of {cite}`Uspenskij2000`). Uspenskij calls the semigroups of {prf:ref}`def-rt-semigroup`
left topological; Bartošová and Zucker work with right actions {cite:p}`BartosovaZucker2019`.

Pestov finds Ellis's problem in Chapter 7 of the same lectures; other authors only attribute it
to Ellis. Pestov settled it in the negative with extremely amenable groups, gave examples of
other kinds, and stated {prf:ref}`conj-pestov` at the end of the paper, which appeared in 1998
{cite:p}`Pestov1998`. In the same year Glasner published {prf:ref}`thm-glasner-monothetic`,
whose first part answers a question of Mitchell {cite:p}`Glasner1998`. The second part is
connected with a conjecture that Furstenberg had made in the first study of disjointness of
flows (Section 1 of {cite}`GTWZ2021`).

Bartošová and Zucker recall the criterion by retractions, which they attribute to Pestov, and
proved {prf:ref}`thm-bartosova-zucker` in 2019 {cite:p}`BartosovaZucker2019`. For infinite
discrete groups the conjecture was confirmed by Glasner, Tsankov, Weiss, and Zucker, who show
that the Bernoulli flow of such a group is disjoint from every minimal flow {cite:p}`GTWZ2021`.
