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
$x,y$, and in the SOT if and only if $T_\alpha x\to Tx$ for all $x$
(Section I.6 of {cite}`Davidson1996`).
:::

:::{prf:remark}
:label: rem-adjoint-not-sot

The SOT is stronger than the WOT and weaker than the norm topology. The
adjoint is WOT-continuous but not SOT-continuous: if $S$ is the unilateral
shift on $\ell^2$, then $(S^*)^n\to0$ in the SOT, while $S^n$ is an isometry
for every $n$ and converges to $0$ in the WOT but not in the SOT
(Section I.6 of {cite}`Davidson1996`).
:::

:::{prf:proposition}
:label: prop-wot-sot-functionals

The WOT-continuous and the SOT-continuous linear functionals on $B(H)$
coincide; they are the functionals
$T\mapsto\sum_{i=1}^n\langle Tx_i,y_i\rangle$ for finitely many vectors
$x_1,\dots,x_n,y_1,\dots,y_n\in H$ (Proposition I.6.1 of {cite}`Davidson1996`).
Consequently, a convex subset of $B(H)$ is WOT-closed if and only if it is
SOT-closed (Corollary I.6.2 of {cite}`Davidson1996`).
:::

:::{prf:proposition}
:label: prop-ball-metrizable

If $H$ is separable, the unit ball of $B(H)$ is metrizable in both the weak
and the strong operator topology (Proposition I.6.3 of {cite}`Davidson1996`).
:::

:::{prf:lemma}
:label: lem-monotone-convergence

An increasing net $(T_\alpha)$ of self-adjoint operators that is bounded above
by an operator converges in the SOT to its least upper bound. If the
$T_\alpha$ are projections, the limit is the projection onto the closure of
the union of their ranges (Lemma I.6.4 of {cite}`Davidson1996`).
:::

:::{prf:definition} von Neumann algebra
:label: def-von-neumann-algebra

The *commutant* of a subset $S$ of $B(H)$ is
$S'=\{T\in B(H) : ST=TS\text{ for all }S\in S\}$, and $S''=(S')'$. A
*von Neumann algebra* is a C*-subalgebra of $B(H)$ that contains the
identity and is WOT-closed. If $S$ is self-adjoint, then $S'$ is a von
Neumann algebra; in particular so is the commutant of a C*-algebra
(Section I.7 of {cite}`Davidson1996`).
:::

:::{prf:theorem} von Neumann's double commutant theorem
:label: thm-double-commutant

Let $A$ be a C*-subalgebra of $B(H)$ with trivial null space, that is, such
that $ax=0$ for all $a\in A$ only if $x=0$. Then the SOT-closure and the
WOT-closure of $A$ are both equal to $A''$
(Theorem I.7.1 of {cite}`Davidson1996`). In particular a C*-subalgebra of $B(H)$ that contains the identity
is a von Neumann algebra if and only if it equals its
double commutant. Davidson attributes the theorem to von Neumann
(Chapter I, Notes and Remarks of {cite}`Davidson1996`).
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

:::{prf:theorem} Kaplansky's density theorem
:label: thm-kaplansky-density

Let $A$ be a C*-subalgebra of $B(H)$ with trivial null space. Then the unit
ball of $A_{\mathrm{sa}}$ is SOT-dense in the unit ball of $A''_{\mathrm{sa}}$,
the unit ball of $A$ is SOT-dense in the unit ball of $A''$, and the positive
part of the unit ball of $A$ is SOT-dense in the positive part of the unit
ball of $A''$. If $A$ is unital, its unitary group is SOT-dense in the unitary
group of $A''$ (Theorem I.7.3 of {cite}`Davidson1996`). Kaplansky proved that the
unit ball of a self-adjoint algebra of operators $M$ is strongly dense in the
unit ball of every self-adjoint algebra $N\supseteq M$ in which $M$ is
strongly dense (Theorem 1 of {cite}`Kaplansky1951`). When $H$ is separable, the
nets may be replaced by sequences (Remark I.7.4 of {cite}`Davidson1996`).
:::

:::{prf:theorem} Polar decomposition
:label: thm-polar-decomposition

Every operator $T$ on a Hilbert space can be written uniquely as $T=U|T|$,
where $|T|=(T^*T)^{1/2}$ and $U$ is a partial isometry with initial space
$\overline{\mathrm{Ran}\,|T|}$ and final space $\overline{\mathrm{Ran}\,T}$.
The operator $|T|$ lies in $C^*(T)$ and $U$ lies in the von Neumann algebra
generated by $T$; if $T$ is invertible, $U$ is a unitary of $C^*(T)$
(Theorem I.8.1 of {cite}`Davidson1996`).
:::

:::{prf:theorem}
:label: thm-projections-von-neumann

In a von Neumann algebra $M$, the closed convex hull of the projections is the
set of positive contractions of $M$, and the closed convex hull of the
symmetries (self-adjoint unitaries) is the set of self-adjoint contractions
(Theorem I.8.3 of {cite}`Davidson1996`). In particular, a von Neumann algebra
is the closed linear span of its projections.
:::

:::{prf:theorem} Russo–Dye
:label: thm-russo-dye

In every unital C*-algebra, the closed convex hull of the unitary elements is
the closed unit ball (Theorem I.8.4 of {cite}`Davidson1996`). Davidson attributes
the theorem to Russo and Dye, and the proof he gives to Kadison and Pedersen
(Chapter I, Notes and Remarks of {cite}`Davidson1996`).
:::
