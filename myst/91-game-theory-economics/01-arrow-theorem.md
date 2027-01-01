(sec-arrow-theorem)=
# Arrow's impossibility theorem

Arrow's impossibility theorem shows how two requirements on a collective ranking
force it to follow a single voter. Suppose a finite nonempty electorate ranks at least
three alternatives from a finite list, without ties. Every combination of rankings is
allowed. If the collective ranking respects unanimous comparisons and decides each
pair solely from the voters' comparisons of that pair, it always agrees with the same
voter.

The difficulty is to make the comparisons fit together. Suppose three voters rank
three alternatives, from first to last, as
$$
  (a,b,c),\qquad (b,c,a),\qquad (c,a,b).
$$
Two voters put $a$ above $b$, two put $b$ above $c$, and two put $c$ above $a$.
Deciding each comparison by majority gives a cycle.

This page contains the following statements.

* {prf:ref}`def-ranking-rule`: rankings, unanimity, independence, and dictatorship.
* {prf:ref}`prop-ranking-comparisons`: the functions that decide the comparisons.
* {prf:ref}`def-pivotal-voter`: a voter who can change a comparison.
* {prf:ref}`lem-pivotal-coordinates`: dependence on the pivotal voters.
* {prf:ref}`lem-ranking-pivots`: why two different voters cannot be pivotal on two pairs with one common alternative.
* {prf:ref}`thm-arrow-impossibility`: Arrow's impossibility theorem.

:::{prf:definition} Ranking rules
:label: def-ranking-rule

Let $A$ be a finite set of at least two alternatives and $V$ a finite nonempty set of
voters. A *ranking* of $A$ lists every alternative exactly once, from first to last.
Write $L(A)$ for the set of rankings. A *profile* $P\in L(A)^V$ gives each voter
$i$ a ranking $P_i$. A *ranking rule* is a function $F\colon L(A)^V\to L(A)$.

The rule satisfies *unanimity* if $F(P)$ puts $a$ above $b$ whenever every voter
puts $a$ above $b$. It satisfies *independence of irrelevant alternatives* if,
whenever each voter compares $a$ and $b$ the same way in two profiles, the two resulting
rankings also compare them the same way. Both conditions range over all distinct
$a,b\in A$ and all profiles in question.

The rule is a *dictatorship* if some $i\in V$ satisfies $F(P)=P_i$ for every $P$.
:::

:::{prf:proposition} Pairwise comparisons
:label: prop-ranking-comparisons

Let $F$ be a ranking rule satisfying independence of irrelevant alternatives.
For distinct $a,b\in A$, let $x^{ab}(P)\in\{-1,1\}^V$ have coordinate $1$ at $i$
if $P_i$ puts $a$ above $b$, and $-1$ otherwise. There is a unique function
$f_{ab}\colon\{-1,1\}^V\to\{-1,1\}$ such that $F(P)$ puts $a$ above $b$ exactly
when $f_{ab}(x^{ab}(P))=1$. For every $x$ one has $f_{ba}(-x)=-f_{ab}(x)$.
:::

:::{prf:proof}
To realise $x$, each voter puts $a$ and $b$ first in the prescribed order and then
lists the other alternatives in any order. Independence makes the sign of the output
comparison the same for all profiles realising $x$. This determines $f_{ab}(x)$.
Interchanging $a$ and $b$ reverses both the input signs and the output sign.
:::

:::{prf:definition} Pivotal voter
:label: def-pivotal-voter

For a finite nonempty set $V$ of voters and $f\colon\{-1,1\}^V\to\{-1,1\}$,
a voter $i$ is *pivotal* for $f$ if two inputs differing only at $i$ give
different outputs.
:::

:::{prf:lemma} Dependence on the pivotal voters
:label: lem-pivotal-coordinates

Two inputs of $f\colon\{-1,1\}^V\to\{-1,1\}$ on a finite nonempty electorate $V$
give the same output if they agree at all pivotal voters. In particular, a nonconstant
$f$ has a pivotal voter.
:::

:::{prf:proof}
Change the first input to the second one coordinate at a time. Each change is at a
voter who is not pivotal, so the output stays fixed. If there are no pivotal voters,
this applies to any two inputs.
:::

:::{prf:lemma} Pivots on two pairs
:label: lem-ranking-pivots

Let $F$ be a ranking rule satisfying independence of irrelevant alternatives, and let
$a,b,c$ be distinct alternatives. If $i$ is pivotal for $f_{ab}$ and $j$ is pivotal
for $f_{bc}$, then $i=j$.
:::

:::{prf:proof}
Suppose $i\ne j$. Fix all coordinates of $x$ except $x_i$ so that varying $x_i$
gives both values of $f_{ab}(x)$. Independently fix all coordinates of $y$ except
$y_j$ so that varying $y_j$ gives both values of $f_{bc}(y)$.

We can now settle the third comparison before making either choice. Put
$z_i=-y_i$ and $z_k=-x_k$ for every $k\ne i$. These signs are already determined.
Choose $x_i$ and $y_j$ so that
$$
  f_{ab}(x)=f_{bc}(y)=f_{ca}(z).
$$
For each voter $k$, the three signs $(x_k,y_k,z_k)$ are not all equal. They therefore
give a ranking of $a,b,c$ in the comparisons of $a$ with $b$, $b$ with $c$, and $c$
with $a$. Indeed, the six rankings give distinct triples and neither constant triple
can occur, since each describes a cycle. Append the remaining alternatives to each
ranking in any order. By {prf:ref}`prop-ranking-comparisons`, the output on
this profile has three equal signs, which is impossible for a ranking.
:::

:::{prf:theorem} Arrow's impossibility theorem
:label: thm-arrow-impossibility

For a finite set of at least three alternatives and a finite nonempty electorate,
every ranking rule satisfying unanimity and independence of irrelevant alternatives
is a dictatorship.
:::

:::{prf:proof}
Let $F$ be such a rule. By unanimity each $f_{ab}$ takes opposite values on the two
constant inputs, so it has a pivotal voter by {prf:ref}`lem-pivotal-coordinates`.
Reversing the pair leaves its set of pivotal voters unchanged, by the sign identity
in {prf:ref}`prop-ranking-comparisons`.

Take any two pairs with one common alternative and orient them as $(a,b)$ and $(b,c)$.
By {prf:ref}`lem-ranking-pivots` every pivot of one equals every pivot of the other.
Thus both sets of pivots are the same singleton. Every pair has a neighbouring pair
since there are at least three alternatives. Two disjoint pairs can be joined by
a pair consisting of one alternative from each. It follows that a single voter $i$
is the sole pivot for every pair.

Given $x$, replace every coordinate other than $i$ by $x_i$.
{prf:ref}`lem-pivotal-coordinates` leaves the output unchanged, and unanimity
gives $f_{ab}(x)=x_i$. Thus $F(P)$ agrees with $P_i$ on every comparison and hence
equals $P_i$ for every profile $P$.
:::

% history

Mossel distinguishes Arrow's original formulation with monotonicity and
non-imposition from the later one with unanimity
(Section 1, p. 2 of {cite}`Mossel2009Arrow`). {prf:ref}`thm-arrow-impossibility`
uses the latter formulation for strict rankings. Mossel also allows a dictatorship
to reverse the fixed voter's ranking, a possibility excluded by unanimity.

Mossel credits the argument about two different pivots to Barberà
(Section 2.2, p. 5 of {cite}`Mossel2009Arrow`). The proof here follows the comparison
functions and the pivotal voter argument of Mossel's 2009 arXiv preprint
(Sections 2.1–2.3 of {cite}`Mossel2009Arrow`).
{prf:ref}`lem-pivotal-coordinates` generalises the argument of Proposition 2.2 there
by showing that the full set of pivotal voters determines the output.
