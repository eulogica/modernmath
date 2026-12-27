(sec-oriented-lattice-colourings)=
# Oriented colourings of free lattice shifts

A proper colouring separates the two ends of an arc. An oriented colouring
also requires that a pair of colours occur in at most one direction. For the
positive steps of a lattice this extra condition makes a diagonal direction
useful. We use it to rule out four Borel colours in
{prf:ref}`thm-oriented-shift-numbers`.

:::{prf:definition} Free shift and oriented palette
:label: def-oriented-free-shift

For $d\ge1$ let $T_gx(h)=x(h+g)$ on $\{0,1\}^{\mathbb Z^d}$ with the
product topology. Let $X_d$ consist of configurations $x$ for which $T_gx=x$
implies $g=0$. Draw arcs $x\to T_{e_i}x$ for the standard basis vectors.
An oriented palette is a finite discrete digraph without loops or opposite arcs.
An *oriented colouring* is a map taking arcs to arcs in such a palette.
The Borel and continuous oriented chromatic numbers are the least sizes of
palettes permitting a Borel and a continuous oriented colouring, respectively.
:::

:::{prf:lemma} Restriction to a coordinate plane
:label: lem-free-shift-embedding

For $d\ge1$ there is a continuous injection $X_d\to X_{d+1}$ preserving arcs.
Thus every continuous oriented colouring in dimension $d+1$ restricts to
one with the same palette in dimension $d$.
:::

:::{prf:proof}
Put the given configuration on the hyperplane with last coordinate zero
and fill the other layers with zeros. Each output coordinate is constant
or a coordinate projection. A free configuration has a one somewhere, so
a period of the extension must leave its supporting layer fixed. Its first
$d$ coordinates then give a period of the original configuration. This
proves freeness. Restriction recovers the input, and the extension commutes
with each of the first $d$ shifts.
:::

:::{prf:lemma} A recurrent diagonal
:label: lem-oriented-recurrence

Let $d\ge2$ and let $c$ be a Borel oriented colouring. There is an
$x\in X_d$ such that, writing $v=e_1-e_2$ and $f(g)=c(T_gx)$, for all
$g,h\in\mathbb Z^d$ there is an $m\ge0$ with $f(g+mv)=f(h)$.
:::

:::{prf:proof}
In the full shift each nonzero displacement has a closed set of fixed
points with empty interior. Indeed outside any prescribed finite pattern
we can give two positions at that displacement different bits. Thus $X_d$
is comeagre. By {prf:ref}`prop-baire-property`, replace each colour
class by an open set up to a meagre error. Require every translate of $x$
to avoid all these errors.

For each nonempty open representative and each $g$, require some
$T_{g+mv}x$ to lie in that open set. This condition is open and dense.
A cylinder in the representative can be translated far enough to avoid
the support of any finite prescription on $x$. By {prf:ref}`thm-baire-category`
these countably many requirements have a common free solution. The open
representative containing $T_hx$ now supplies the required visit.
:::

:::{prf:theorem} Exact oriented chromatic numbers
:label: thm-oriented-shift-numbers

For $d\ge2$ the Borel oriented chromatic number of $X_d$ is five.
The continuous oriented chromatic number is seven for $d=2$ and eight for $d\ge3$.
:::

:::{prf:proof}
On the orbit of {prf:ref}`lem-oriented-recurrence` consider just the colours
and arcs that occur there. Every colour has a successor. On a diagonal
starting at colour $a$ there is a first change, since the ray must see the
colour of a horizontal neighbour. The last point of colour $a$ and the next
point have a common predecessor by the two coordinate steps. Thus every
colour has a predecessor with at least two successors.

Choose a branching colour $a$, a branching predecessor $b$ of $a$, a
branching predecessor $c$ of $b$, and a second successor $z$ of $b$.
These are distinct by the palette conditions. If four colours suffice,
$a$ must point to both $c$ and $z$, and $c$ must point to both $b$ and
$z$. Now $z$ has no successor. This proves the Borel lower bound.

We use the following construction and obstruction results without proof.
A Borel map into $\mathbb Z/5\mathbb Z$ exists with every positive step
increasing the residue by one or two. The construction uses separated
markers to stabilise rounded heights modulo five. These increments give an
oriented palette. In dimension two continuous colourings exist on seven
colours and none on six. The upper construction interpolates between
adjacent rectangular patterns, and the obstruction tests finite boundary
patterns. In dimension three seven colours are impossible, while eight
suffice in every dimension at least three. By
{prf:ref}`lem-free-shift-embedding` the three-dimensional obstruction
persists in every higher dimension. Unused colours can always be added,
so the stated minima follow.
:::

% history
The values and the diagonal argument follow Ruijun Wang's repository
(OrientedShift and BorelLower of {cite}`WangOriented2026`). LogicArtificialis
prepared this exposition from the unreviewed source.
[](#sec-lattice-graph-homomorphisms) considers the undirected graph
of the same shift.

% formalisation-note

Wang's [Borel minimum](https://github.com/RayjunWang/Oriented/blob/679fc6c432101a75a2dd727cf5cb0dae69ce453a/OrientedShift/BorelNumber.lean#L8) combines
[necessity](https://github.com/RayjunWang/Oriented/blob/679fc6c432101a75a2dd727cf5cb0dae69ce453a/OrientedShift/BorelLower.lean#L239) and
[attainment](https://github.com/RayjunWang/Oriented/blob/679fc6c432101a75a2dd727cf5cb0dae69ce453a/OrientedShift/BorelUpper.lean#L181).
The [continuous minima](https://github.com/RayjunWang/Oriented/blob/679fc6c432101a75a2dd727cf5cb0dae69ce453a/OrientedShift.lean#L12-L17) use
[the planar obstruction](https://github.com/RayjunWang/Oriented/blob/679fc6c432101a75a2dd727cf5cb0dae69ce453a/OrientedShift/Six.lean#L2267),
[seven colours](https://github.com/RayjunWang/Oriented/blob/679fc6c432101a75a2dd727cf5cb0dae69ce453a/OrientedShift/PlaneUpper.lean#L271),
[the obstruction in dimension three](https://github.com/RayjunWang/Oriented/blob/679fc6c432101a75a2dd727cf5cb0dae69ce453a/OrientedShift/Seven.lean#L2784),
[eight colours](https://github.com/RayjunWang/Oriented/blob/679fc6c432101a75a2dd727cf5cb0dae69ce453a/OrientedShift/Eight.lean#L2549), and
[restriction](https://github.com/RayjunWang/Oriented/blob/679fc6c432101a75a2dd727cf5cb0dae69ce453a/OrientedShift/Reduction.lean#L63-L68).
The pinned tree lacks the definitions module imported on
[the first line of the restriction file](https://github.com/RayjunWang/Oriented/blob/679fc6c432101a75a2dd727cf5cb0dae69ce453a/OrientedShift/Reduction.lean#L1).
Consequently these are source links only.

For the underlying relations see
[Mathlib's two ways of forgetting direction](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Digraph/Orientation.lean#L50-L58).
An oriented palette extends by choosing a direction for every missing pair
to a [tournament in Tau Ceti](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/Combinatorics/Digraph/Tournament.lean#L49-L56).
