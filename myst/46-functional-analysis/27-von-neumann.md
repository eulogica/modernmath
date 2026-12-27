(sec-von-neumann)=
# Weak topologies and von Neumann algebras

Besides the norm topology, $B(H)$ carries the weak and strong operator
topologies. The C*-algebras closed in them, the von Neumann algebras, are
characterised algebraically by the double commutant theorem, and
Kaplansky's density theorem controls norms when approximating in these
topologies. These results are the main tools for passing from a C*-algebra
to the operators of its representations.

:::{prf:definition} Weak and strong operator topologies
:label: def-operator-topologies

The *weak operator topology* (WOT) on $B(H)$ is the weakest topology for
which the functions $T\mapsto\langle Tx,y\rangle$, $x,y\in H$, are
continuous; the *strong operator topology* (SOT) is the weakest for which
the maps $T\mapsto Tx$, $x\in H$, are continuous. So $T_\alpha\to T$ in the
WOT if and only if $\langle T_\alpha x,y\rangle\to\langle Tx,y\rangle$ for all
$x,y$, and in the SOT if and only if $T_\alpha x\to Tx$ for all $x$.
:::

:::{prf:remark}
:label: rem-adjoint-not-sot

The SOT is stronger than the WOT and weaker than the norm topology. The
adjoint is WOT-continuous but not SOT-continuous: if $S$ is the unilateral
shift on $\ell^2$, then $(S^*)^n\to0$ in the SOT, while $S^n$ is an isometry
for every $n$ and converges to $0$ in the WOT but not in the SOT.
:::

:::{prf:proposition}
:label: prop-wot-sot-functionals

The WOT-continuous and the SOT-continuous linear functionals on $B(H)$
coincide; they are the functionals
$T\mapsto\sum_{i=1}^n\langle Tx_i,y_i\rangle$ for finitely many vectors
$x_1,\dots,x_n,y_1,\dots,y_n\in H$.
Consequently, a convex subset of $B(H)$ is WOT-closed if and only if it is
SOT-closed.
:::

:::{prf:proof}
The two topologies are those of {prf:ref}`def-weak-operator-topology`, for $E=F=H$
({prf:ref}`prop-wot-hilbert`(1)), and the elements of $H^*$ are the functionals
$\langle\cdot,y\rangle$ with $y\in H$ ({prf:ref}`thm-riesz-frechet`). So the first statement is
{prf:ref}`thm-operator-topology-functionals`, and the second is
{prf:ref}`cor-wot-sot-convex`.
:::

:::{prf:proposition}
:label: prop-ball-metrizable

If $H$ is separable, the unit ball of $B(H)$ is metrizable in both the weak
and the strong operator topology.
:::

:::{prf:proof}
$H^*$ is separable, since $y\mapsto\langle\cdot,y\rangle$ is an isometry of $H$ onto $H^*$
({prf:ref}`thm-riesz-frechet`). So {prf:ref}`prop-wot-bounded-nets`(3) applies, by
{prf:ref}`prop-wot-hilbert`(1).
:::

:::{prf:lemma}
:label: lem-monotone-convergence

An increasing net $(T_\alpha)$ of self-adjoint operators that is bounded above
by an operator converges in the SOT to its least upper bound. If the
$T_\alpha$ are projections, the limit is the projection onto the closure of
the union of their ranges.
:::

:::{prf:definition} von Neumann algebra
:label: def-von-neumann-algebra

The *commutant* of a subset $S$ of $B(H)$ is
$S'=\{T\in B(H) : sT=Ts\text{ for all }s\in S\}$, and $S''=(S')'$. A
*von Neumann algebra* is a C*-subalgebra of $B(H)$ that contains the
identity and is WOT-closed. If $S$ is self-adjoint, then $S'$ is a von
Neumann algebra; in particular so is the commutant of a C*-algebra.
:::

:::{prf:theorem} von Neumann's double commutant theorem
:label: thm-double-commutant

Let $A$ be a C*-subalgebra of $B(H)$ with trivial null space, that is, such
that $ax=0$ for all $a\in A$ only if $x=0$. Then the SOT-closure and the
WOT-closure of $A$ are both equal to $A''$. In particular a C*-subalgebra of $B(H)$ that contains the identity
is a von Neumann algebra if and only if it equals its
double commutant.
:::

:::{prf:proof}
Since the SOT is stronger than the WOT and $A''$ is WOT-closed, it suffices
to approximate $T\in A''$ in the SOT. Given $x\in H$, the projection $P$ onto
$\overline{Ax}$ lies in $A'$, and $x\in\overline{Ax}$ because $A$ has trivial
null space; so $Tx=TPx=PTx\in\overline{Ax}$, and $Tx$ is approximated by
elements $ax$. For finitely many vectors $x_1,\dots,x_n$, apply this to the
algebra $\{a\oplus\cdots\oplus a : a\in A\}$ on $H^n$, whose double commutant
consists of the operators $T\oplus\cdots\oplus T$ with $T\in A''$, and to the
vector $(x_1,\dots,x_n)$.
:::

:::{prf:proposition} Projections and the commutant
:label: prop-projections-commutant

Let $M$ be a von Neumann algebra on $H$, and let $e\in B(H)$ with $e^2=e$. Then $e\in M$ if and only if
$e(H)$ and $\ker e$ are invariant under every operator in $M'$. If moreover $e=e^*$, then $e\in M$ if and only if $e(H)$ is
invariant under every operator in $M'$.
:::

:::{prf:proof}
By {prf:ref}`thm-double-commutant`, $M=M''$, so $e\in M$ if and only if $e$ commutes with every $T\in M'$. If $eT=Te$, then $T$ maps
$e(H)$ and $\ker e$ into themselves. Conversely, if this holds, then $eTx=eT(ex)+eT(x-ex)=Tex$ for all $x\in H$. Now let $e=e^*$, and let
$e(H)$ be invariant under every operator in $M'$. If $T\in M'$, then $T^*\in M'$, and $T$ maps $\ker e=e(H)^\perp$ into itself, because $T^*$ maps $e(H)$
into itself.
:::

:::{prf:theorem} Kaplansky's density theorem
:label: thm-kaplansky-density

Let $A$ be a C*-subalgebra of $B(H)$ with trivial null space. Then the unit
ball of $A_{\mathrm{sa}}$ is SOT-dense in the unit ball of $A''_{\mathrm{sa}}$,
the unit ball of $A$ is SOT-dense in the unit ball of $A''$, and the positive
part of the unit ball of $A$ is SOT-dense in the positive part of the unit
ball of $A''$. If $A$ is unital, its unitary group is SOT-dense in the unitary
group of $A''$. The algebra need not be closed: the
unit ball of a self-adjoint algebra of operators $M$ is strongly dense in the
unit ball of every self-adjoint algebra $N\supseteq M$ in which $M$ is
strongly dense. When $H$ is separable, the
nets may be replaced by sequences.
:::

:::{prf:theorem} Polar decomposition
:label: thm-polar-decomposition

Every operator $T$ on a Hilbert space can be written uniquely as $T=U|T|$,
where $|T|=(T^*T)^{1/2}$ and $U$ is a partial isometry with initial space
$\overline{\mathrm{Ran}\,|T|}$ and final space $\overline{\mathrm{Ran}\,T}$.
The operator $|T|$ lies in $C^*(T)$ and $U$ lies in the von Neumann algebra
generated by $T$; if $T$ is invertible, $U$ is a unitary of $C^*(T)$.
:::

:::{prf:theorem}
:label: thm-projections-von-neumann

In a von Neumann algebra $M$, the closed convex hull of the projections is the
set of positive contractions of $M$, and the closed convex hull of the
symmetries (self-adjoint unitaries) is the set of self-adjoint contractions. In particular, a von Neumann algebra
is the closed linear span of its projections.
:::

:::{prf:theorem} Russo–Dye theorem
:label: thm-russo-dye

In every unital C*-algebra, the closed convex hull of the unitary elements is
the closed unit ball.
:::

% history

The subject begins with a paper of von Neumann of 1929 {cite:p}`vonNeumann1929Algebra`. Its aim
was the spectral theory of normal operators, bounded or not, and for this purpose it studies
rings of operators: algebras of bounded operators that contain the adjoint of each of their
elements and are closed in a suitable weak topology. The weak topologies on the operators and
the double commutant theorem come from this paper (Chapter I, Notes and Remarks of
{cite}`Davidson1996`). The decomposition of a closed, densely defined operator into a
self-adjoint and an isometric factor was given by von Neumann in 1932
{cite:p}`vonNeumann1932Adjungierte`; {prf:ref}`thm-polar-decomposition` is the case of bounded
operators.

From 1936 on Murray and von Neumann investigated the structure of these rings in a series of
papers {cite:p}`MurrayvonNeumann1936, MurrayvonNeumann1943`. The name von Neumann algebra was
suggested by Dieudonné and adopted by Dixmier in a book of 1957 ({cite}`Dixmier1957`;
Introduction of {cite}`Dixmier1981`).

The density theorem was proved by Kaplansky in 1951, for self-adjoint algebras of operators that
need not be closed (Theorem 1 of {cite}`Kaplansky1951`).

That a self-adjoint contraction is the mean of two unitary operators goes back to Murray and von
Neumann. Russo and Dye proved in 1966 that the unit ball of any C*-algebra with unit is the
closed convex hull of its unitary elements {cite:p}`RussoDye1966`. Kadison and Pedersen studied
in 1985 how many unitary elements a convex combination needs {cite:p}`KadisonPedersen1985`, and
the proof in Davidson's book is theirs (Chapter I, Notes and Remarks of {cite}`Davidson1996`).
The text follows Sections I.6 to I.8 of that book.

% formalisation-note

In Mathlib, a von Neumann algebra is defined as a $*$-algebra of operators that is equal to its
double commutant, in `Mathlib/Analysis/VonNeumannAlgebra/Basic.lean` by Kim Morrison. The weak
operator topology is in `Mathlib/Analysis/LocallyConvex/WeakOperatorTopology.lean` by Frédéric
Dupuis. The theorems are formalised in Tau Ceti by the Tau Ceti contributors, most of them in the
folder `TauCeti/Analysis/VonNeumannAlgebra`: the double commutant theorem is in `Bicommutant.lean`
and `NonUnital.lean`, Kaplansky's theorem for algebras that contain the identity is in
`Kaplansky.lean`, and the polar decomposition is in `Polar.lean`.
{prf:ref}`lem-monotone-convergence` is in
`TauCeti/Analysis/InnerProductSpace/Positive/Monotone.lean`. {prf:ref}`prop-ball-metrizable` and
{prf:ref}`thm-russo-dye` were not found in Mathlib or in Tau Ceti.
