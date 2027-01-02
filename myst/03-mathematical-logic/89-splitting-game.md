(sec-splitting-game)=
# A splitting game on Turing cones

A Borel map that eventually computes each prescribed real on a Turing cone computes its own input throughout a single cone. A game with two incompatible extensions at every move allows the input to be recovered from a real selected during play.

Write $C=2^{\mathbb N}$ and $x\geq_T b$ if $x$ computes $b$ as in {prf:ref}`def-turing-reducibility`. The *cone* above $b$ consists of all such $x$. Interleaving the bits of $x$ and $y$ gives their join $x\oplus y$ by {prf:ref}`thm-turing-join`.

:::{prf:lemma} Coding the opponent's moves
:label: lem-splitting-game-coding

Let $E\subseteq C^2$ be Borel and invariant under Turing equivalence in the first variable. Suppose for each $a$ there is $b$ such that $E(x,a)$ whenever $x\geq_T b$. There are a real $p$ and a continuous injection $i:C\to C$ such that
$$
 i(x)\leq_T p\oplus x,\qquad x\leq_T p\oplus i(x),\qquad
 x\geq_T p\ \Longrightarrow\ E(x,i(x)).
$$
:::

:::{prf:proof}
Start with the empty string. In round $n$ player I writes a bit $u(n)$ and offers two incompatible proper extensions of the current string. Player II's bit $v(n)$ selects the next string. Write $a$ for the union of the selected strings. Player I wins when $E(u\oplus v,a)$. All moves have natural number codes and both outputs depend continuously on the play, since each selected string grows. {prf:ref}`thm-borel-determinacy` applies.

Fix a strategy for II. At a finite history and a prescribed next bit for I, call a real extending the current string excluded if no offer makes II select a prefix of that real. At most one real is excluded. Otherwise offer incompatible prefixes of two excluded reals. Whichever prefix is selected contradicts exclusion.

There are only countably many histories with a prescribed bit. Choose $a$ avoiding all their exceptions, for instance by making its $n$th bit differ from that of the unique exception at index $n$ whenever there is one. Take the threshold $b$ for this one $a$. Player I can write $u=b$ and always offer the first pair making II choose a prefix of $a$. The outcome is $a$ and $u\oplus v$ computes $b$. Thus II has no winning strategy.

Let $p$ code a winning strategy for I. Play $v=x$ against it and set $i(x)=a$. Simulation gives the first reduction and continuity. Given $p$ and $a$, exactly one offered string at each round is a prefix of $a$. This recovers the bits of $x$ successively and proves injectivity. When $x$ computes $p$ it also computes $u$, so $u\oplus x\equiv_T x$. Invariance gives the conclusion.
:::

:::{prf:theorem} Domination on a cone
:label: thm-splitting-game-cone

Suppose $f:C\to C$ is Borel and
$$
 \forall a\in C\ \exists b\in C\ \forall x\geq_T b\quad a\leq_T f(x).
$$
There is $d\in C$ such that $x\leq_T f(x)$ whenever $x\geq_T d$.
:::

:::{prf:proof}
Put $E(x,a)$ if $a\leq_T f(z)$ for every $z\equiv_T x$. Turing reducibility is Borel by quantifying over program indices and testing convergence with the prescribed bit at each input. A Turing degree is countable. Thus the set of failures of $E$ is Borel by {prf:ref}`thm-lusin-novikov` applied to the witnesses $z$. This invariant test retains the hypothesis since every cone is invariant.

Take $p,i$ from {prf:ref}`lem-splitting-game-coding` and choose a threshold $b$ for $p$. For $x\geq_T d=p\oplus b$ both $p$ and $i(x)$ are computable from $f(x)$. Hence $x\leq_T p\oplus i(x)\leq_T f(x)$.
:::

In particular one can now choose thresholds continuously and monotonically in Turing degree by $a\mapsto a\oplus d$. The same proof works with a Borel family of Turing ideals $I_x$ in place of the reals computable from $f(x)$. If every $a$ belongs to $I_x$ on a cone, use membership in every $I_z$ with $z\equiv_T x$ as the invariant test. Closure under joins and downward closure then give $x\in I_x$ on a cone.

% history

Lutz and Siskind call a function that preserves Turing equivalence and satisfies the hypothesis of
{prf:ref}`thm-splitting-game-cone` measure-preserving (Definition 1.7, p. 322 of
{cite}`LutzSiskind2025`). Martin had proved, under the axiom of determinacy, that on a cone the
values of such a function compute their arguments, if they are also computable from them (Theorem
2.8, p. 330 of {cite}`LutzSiskind2025`). Lutz and Siskind removed the last condition, as part 1 of
Martin's conjecture predicts, again under the axiom of determinacy, with uniformisation or with
dependent choice for the reals (Theorems 3.4 and 3.7, pp. 333–334 of {cite}`LutzSiskind2025`). For
Borel functions their proof needs the determinacy of coanalytic games (p. 335 of
{cite}`LutzSiskind2025`), but for the Borel functions that preserve the order $\leq_T$ they proved
the conclusion in ZF, by means of an idea of Kihara (p. 344 and Theorem 4.13, p. 348 of
{cite}`LutzSiskind2025`). They asked whether ZF proves it for all Borel measure-preserving functions
(Question 2, p. 365 of {cite}`LutzSiskind2025`). Under determinacy and uniformisation they also
treated functions that need not preserve Turing equivalence, and functions whose values are Turing
ideals (Theorems 6.4 and 6.7, pp. 362–363 of {cite}`LutzSiskind2025`).

Ruijun Wang's research draft of 20 December 2026 {cite:p}`WangResearchNotes2026`, which has not been
refereed, addresses this question, and the page follows it. Its main statement assumes that the map
preserves Turing degrees. The extension to ideals on page 2 removes that assumption. In ZF the draft
uses a real coding all Borel bit tests. The argument here uses the usual choice conventions of
ModernMath. Lutz and Siskind use a related game, in which one player offers two incompatible pairs
of strings and the other chooses one of them, to show that a Borel function with uncountable range
is injective and continuous on a perfect set; the result itself is due to Carroy (Theorem 4.12, pp.
346–348 of {cite}`LutzSiskind2025`). Exposition by LogicArtificialis.

% formalisation-note

The game is on page 1, and the decoding and the argument for ideals are on page 2, of the draft on
the splitting game in Wang's collection {cite:p}`WangResearchNotes2026`. Mathlib defines
[Turing reducibility and equivalence](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Computability/TuringDegree.lean#L45-L52).
Tau Ceti proves that the
[Turing join represents the supremum of degrees](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/Computability/TuringDegree.lean#L475-L478).
No Lean proof of this splitting argument was located.