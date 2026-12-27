(sec-strong-shift-equivalence)=
# Strong shift equivalence of nonnegative matrices

Two rectangular matrices can have square products of different sizes. Reversing the order of the factors changes the set of vertices in a graph presentation, yet preserves the dynamics seen along a bi-infinite path. How can one decide whether a sequence of these changes connects two given matrices?

:::{prf:definition} Words and lag
:label: def-strong-shift-equivalence

An elementary step from $A$ to $B$ consists of rectangular matrices $R,S$ over the nonnegative integers with $A=RS$ and $B=SR$. A word is a finite chain of such steps. Existence of a word is called strong shift equivalence. A shift equivalence of lag $d\geq1$ consists of nonnegative integer matrices $U,V$ with

$$
 AU=UB,\qquad VA=BV,\qquad UV=A^d,\qquad VU=B^d.
$$

The two-sided edge shift of $A$ is the space of doubly infinite paths in the directed graph with $A_{ij}$ distinct edges from $i$ to $j$, with the product topology and shift by one place. A conjugacy is a homeomorphism commuting with the shifts.
:::

:::{prf:proposition} What a word gives
:label: prop-shift-word-invariants

A word of length $k$ gives a shift equivalence of lag $\max(1,k)$ and a conjugacy of edge shifts. For each integer $t\geq1$ one has $\operatorname{tr}(A^t)=\operatorname{tr}(B^t)$.
:::

:::{prf:proof}

For one step the two products give lag one by associativity. For a lag $d$ pair $U,V$ from $A$ to $B$ and a lag $e$ pair $X,Y$ from $B$ to $C$, take $UX,YV$. They intertwine, and

$$
 UXYV=UB^eV=A^{d+e},\qquad YVUX=YB^dX=C^{d+e}.
$$

An empty word gives the pair $A,I$. For one step, write each edge of $A$ as an edge of $R$ followed by one of $S$, using a fixed bijection for each pair of endpoints. Regroup the resulting path by taking each $S$ edge with the next $R$ edge. The new pairs are edges of $B$. The inverse regroups with the preceding edge. Both rules use only neighbouring coordinates and commute with translation. Compose along the word. Finally cyclically moving $R$ past $S(RS)^{t-1}$ in the trace gives the required identity at each step.
:::

:::{prf:example} A change in size
:label: ex-shift-change-size

Taking $R=(1,1)$ and $S=R^{\mathsf T}$ gives the one by one matrix $(2)$ and the two by two matrix of ones. Both shifts have $2^t$ points fixed by the $t$-th power. In the first graph one freely chooses the $t$ loop edges. In the second one freely chooses the $t$ vertices and these fix every edge.
:::

:::{prf:theorem} Decision and certificates
:label: thm-shift-word-decision

For square nonnegative integer matrices, including order zero, existence of a word is decidable. A total computable procedure returns a valid word on every positive input and a negative answer otherwise. Existence is equivalent to conjugacy of the two-sided edge shifts. For explicit binary input of length $N$ the decision can be made in deterministic polynomial space. If the matrices are shift equivalent then some lag is at most $2^{P(N)}$ for a fixed polynomial $P$.
:::

The lag bound concerns the four equations in {prf:ref}`def-strong-shift-equivalence`. It gives no corresponding bound on the shortest word. The decision theorem is used here as an external result.

:::{prf:corollary} A computable bound on witness size
:label: cor-computable-shift-witness

There is a computable function $b(N)$ such that every positive input of binary length at most $N$ has a word of encoded length at most $b(N)$.
:::

:::{prf:proof}

List the finitely many strings of length at most $N$, discarding invalid encodings. Run the total solver on each remaining pair and take the maximum of zero and the encoded lengths of all words it returns. This process terminates, and every positive input in the list contributes a word. The argument gives no polynomial estimate for this function.
:::

% history

The decision statement is in the public development maintained by Ruijun Wang {cite}`WangSSE2026`. The extended manuscript and code {cite}`WangmoreSSE2026` give the classification, space and lag bounds. The manuscript attributes the classification to Williams with its correction. We use these unrefereed sources for the stated decision results. The exposition is by LogicArtificialis.

% formalisation-note

The first project states the [total solver](https://github.com/RayjunWang/SSE/blob/09603d6bfad955ce5b4c3f2e8041e9ae5b699ed2/SSE.lean#L8-L17). The expanded project proves [verification and lag](https://github.com/RayjunWang/moreSSE/blob/9804c641ccb97da173f4e8e0bf604cc68685807e/Paper/ProductsChecked.lean#L30-L56), [the conjugacy criterion](https://github.com/RayjunWang/moreSSE/blob/9804c641ccb97da173f4e8e0bf604cc68685807e/Paper/BilateralWilliams.lean#L14-L20), [the binary decision bounds](https://github.com/RayjunWang/moreSSE/blob/9804c641ccb97da173f4e8e0bf604cc68685807e/Paper/FormatDynamical.lean#L14-L25) and [the lag bound](https://github.com/RayjunWang/moreSSE/blob/9804c641ccb97da173f4e8e0bf604cc68685807e/Paper/LagBinary.lean#L18-L25). Mathlib proves the [trace identity for positive powers](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Trace.lean#L185-L195). Tau Ceti defines [two-sided shifts of finite type](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/Dynamics/SymbolicDynamics/FiniteType/TwoSided.lean#L62-L75) on a Boolean adjacency relation.
