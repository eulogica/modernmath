(sec-multipliers)=
# Multiplier algebras and extensions

The multiplier algebra $M(A)$ of a C*-algebra $A$ is the largest unital
C*-algebra containing $A$ as an essential ideal: for $A=C_0(X)$ it is
$C(\beta X)$, and for $A=\mathcal{K}(H)$ it is $B(H)$. It is the completion
of $A$ in the strict topology, and automorphisms of $A$ extend to it. Extensions of one
C*-algebra by another are described by $*$-homomorphisms into
the corona algebra $M(A)/A$, their Busby invariants. The Toeplitz algebra is the basic example.

:::{prf:definition} Multipliers
:label: def-multipliers

Let $A$ be a non-degenerate C*-subalgebra of $B(H)$. An operator $x\in B(H)$ is
a *left multiplier* of $A$ if $xA\subseteq A$, a *right
multiplier* if $Ax\subseteq A$, and a *multiplier* if it is both. All multipliers of $A$ lie in $A''$. The
*multiplier algebra* $M(A)$ is the set of multipliers of $A$ in its
universal representation; it is a C*-subalgebra of $A''$ containing $A$ as an
ideal.
:::

:::{prf:proposition}
:label: prop-double-centralizers

Let $A$ be a non-degenerate C*-subalgebra of $B(H)$. A *double
centralizer* of $A$ is a pair $(\rho_1,\rho_2)$ of linear maps $A\to A$ with
$\rho_1(xy)=x\rho_1(y)$, $\rho_2(xy)=\rho_2(x)y$, and $\rho_1(x)y=x\rho_2(y)$
for all $x,y\in A$. There is a bijective correspondence between double
centralizers of $A$ and multipliers of $A$ in $A''$, and similarly for left
and right centralizers and multipliers.
Hence $M(A)$ does not depend on the faithful representation of $A$ used to
define it.
:::

:::{prf:definition} Strict topology
:label: def-strict-topology

The *strict topology* on the multiplier algebra $M(A)$ of a C*-algebra
$A$ is the locally convex topology defined by the seminorms
$m\mapsto\|ma\|+\|am\|$, for $a\in A$. The algebra $A$ is strictly dense in $M(A)$, and $M(A)$
is strictly complete, so that $M(A)$ is the completion of $A$ in the strict
topology.
:::

:::{prf:proposition}
:label: prop-multiplier-extension

Every $*$-isomorphism $\alpha$ of a C*-algebra $A$ onto a C*-algebra $B$
extends uniquely to a $*$-isomorphism $\bar\alpha$ of $M(A)$ onto $M(B)$,
which satisfies $\bar\alpha(m)\alpha(a)=\alpha(ma)$ and
$\alpha(a)\bar\alpha(m)=\alpha(am)$ for $m\in M(A)$ and $a\in A$ and is
continuous for the strict topologies. In particular every automorphism of $A$
extends uniquely to an automorphism of $M(A)$. The extension
and its strict continuity
hold for every surjective $*$-homomorphism; this is given here without proof.
:::

:::{prf:proof}
For $m\in M(A)$, the maps $b\mapsto\alpha(\alpha^{-1}(b)m)$ and
$b\mapsto\alpha(m\alpha^{-1}(b))$ form a double centralizer of $B$, which by
{prf:ref}`prop-double-centralizers` is given by a unique
$\bar\alpha(m)\in M(B)$ satisfying the two identities. A multiplier $n$ of $B$
with $nb=0$ for all $b\in B$ is zero, by the same proposition, so the
identities show that $\bar\alpha$ is a $*$-homomorphism: for instance
$\bar\alpha(mm')\alpha(a)=\alpha(mm'a)=\bar\alpha(m)\bar\alpha(m')\alpha(a)$.
Every $*$-homomorphism extending $\alpha$ satisfies the identities, hence
equals $\bar\alpha$; so the extension of $\alpha^{-1}$ is the inverse of
$\bar\alpha$. Finally $\|\bar\alpha(m)\alpha(a)\|=\|ma\|$ and
$\|\alpha(a)\bar\alpha(m)\|=\|am\|$, so $\bar\alpha$ is strictly continuous.
:::

:::{prf:example}
:label: ex-multipliers-commutative

If $A=C_0(X)$ is commutative, then $M(A)$ is isomorphic to the algebra
$C_b(X)$ of bounded continuous functions on $X$, that is, to $C(\beta X)$ for
the Stone–Čech compactification $\beta X$; just as $\widetilde{A}$
corresponds to the one-point compactification, $M(A)$ corresponds to the
largest compactification. The multiplier algebra
of $\mathcal{K}(H)$ is $B(H)$, and the corona
algebra of $\mathcal{K}(H)$ is the Calkin algebra.
:::

:::{prf:definition} Essential ideal
:label: def-essential-ideal

An ideal $A$ of a C*-algebra $B$ is *essential* if every non-zero ideal
of $B$ meets $A$ non-trivially.
:::

:::{prf:proposition}
:label: prop-essential-embedding

If a C*-algebra $A$ is an essential ideal of a C*-algebra $B$, then there is
an injective $*$-homomorphism of $B$ into $M(A)$ that is the identity on $A$.
:::

:::{prf:remark}
:label: rem-multiplier-nonseparable

The multiplier algebra of a $\sigma$-unital C*-algebra without unit, for
instance of a separable one, is never separable.
:::

:::{prf:theorem} Quasicentral approximate units
:label: thm-quasicentral

Let $A$ be an ideal of a C*-algebra $B$ and $(v_i)$ an approximate unit of
$A$. Then there is an approximate unit $(u_\lambda)$ of $A$, contained in the
convex hull of $\{v_i\}$, that is *quasicentral* for $B$:
$\lim_\lambda\|u_\lambda b-bu_\lambda\|=0$ for every $b\in B$.
If $B$ is separable, the approximate unit can be taken to be a commutative
sequence.
:::

:::{prf:definition} Extension
:label: def-extension

An *extension* of $A$ by $C$ is a short exact sequence
$0\to A\to B\to C\to0$ of C*-algebras and $*$-homomorphisms. Two extensions
$0\to A\to B_i\to C\to0$ are *equivalent* if there is a $*$-isomorphism
of $B_1$ onto $B_2$ that, together with the identity maps of $A$ and $C$, makes
the diagram commute; extensions are considered up to this equivalence. The *corona
algebra* of $A$ is $Q(A)=M(A)/A$, a name used mainly when $A$ is
$\sigma$-unital.
:::

:::{prf:theorem} Extensions and the Busby invariant
:label: thm-busby

For C*-algebras $A$ and $C$, the extensions of $A$ by $C$ correspond
bijectively to the $*$-homomorphisms $\tau\colon C\to M(A)/A$. The extension
associated with $\tau$ is represented by
$$
B=\{(m,c)\in M(A)\oplus C : q(m)=\tau(c)\},
$$
where $q\colon M(A)\to M(A)/A$ is the quotient map, with $A\to B$ given by
$a\mapsto(a,0)$ and $B\to C$ by $(m,c)\mapsto c$; $B$ is unital if and only
if $C$ is unital and $\tau(1)=1$. The map $\tau$
is the *Busby invariant* of the extension.
:::

:::{prf:example} The Toeplitz extension
:label: ex-toeplitz

Let $S=T_z$ be the unilateral shift on the Hardy space $H^2$, and for
$f\in C(\mathbb{T})$ let $T_f$ be the Toeplitz operator with symbol $f$. The
C*-algebra generated by $S$ is
$\mathcal{T}=\{T_f+K : f\in C(\mathbb{T}),\ K\in\mathcal{K}\}$; it is
irreducible, contains $\mathcal{K}$ as its unique minimal ideal, and
$f\mapsto T_f$ is a continuous section of the exact sequence

$$
0\to\mathcal{K}\to\mathcal{T}\to C(\mathbb{T})\to0.
$$

For $f\in C(\mathbb{T})$, the operator $T_f$ is Fredholm if and only if $f$ does not vanish, and
then its index is minus the winding number of $f$ about $0$.
:::

:::{prf:theorem} Coburn's theorem
:label: thm-coburn

If $S$ is an isometry that is not unitary, there is a unique $*$-isomorphism of
$C^*(T_z)$ onto $C^*(S)$ that takes $T_z$ to $S$. The proof uses the Wold decomposition:
every isometry is unitarily equivalent to the direct sum of a unitary and a
multiple of the unilateral shift.
:::

% history

Hochschild used the algebra of multiplications of an associative algebra in 1947, in a paper on
cohomology, to describe the extensions of one algebra by another {cite:p}`Hochschild1947`.
Johnson developed the same notion for semigroups and algebras in 1964, under the name of double
centralizers {cite:p}`Johnson1964`. The link between the two had apparently not been noticed
when Busby studied the extensions of C*-algebras in a doctoral dissertation, published in 1968,
whose introduction recounts these beginnings (Section 1 of {cite}`Busby1968`). Busby proved that
the double centralizers of a C*-algebra form a C*-algebra, introduced the strict topology, which
generalises one defined by Buck in 1958 for the bounded continuous functions on a locally
compact space {cite:p}`Buck1958`, and showed that the double centralizer algebra is the strict
completion ({prf:ref}`def-strict-topology`). The extension of surjective $*$-homomorphisms to
the multipliers is Johnson's, its strict continuity Busby's (Proposition 3.8 of
{cite}`Busby1968`). The result behind {prf:ref}`ex-multipliers-commutative`, that the
multipliers of a non-degenerate algebra of operators are the operators that map the algebra into
itself on both sides, is credited there to Johnson and, in a similar form, to Reid (Theorem 3.9
of {cite}`Busby1968`). The main theorem of the paper is the description of extensions in
{prf:ref}`thm-busby`; a second paper studies when the primitive ideal space of an extension is
Hausdorff {cite:p}`Busby1967`.

Coburn determined in 1967 the C*-algebras generated by an isometry {cite:p}`Coburn1967`. The
paper shows that the algebra of the unilateral shift contains the compact operators, with the
continuous functions on the circle as quotient, and that every isometry that is not unitary
generates the same algebra ({prf:ref}`thm-coburn`). For the decomposition of isometries Coburn
refers to Halmos {cite:p}`Halmos1961`. That an index of this kind is a winding number was found
by Fritz Noether in 1920, for singular integral equations {cite:p}`NoetherF1920`.

The extensions of commutative C*-algebras by the compact operators became a theory of their own
in the work of Brown, Douglas, and Fillmore, who made them into a homology theory for compact
spaces {cite:p}`BrownDouglasFillmore1977`. Quasicentral approximate units
({prf:ref}`thm-quasicentral`) appeared in 1977 in papers of Arveson {cite:p}`Arveson1977` and of
Akemann and Pedersen {cite:p}`AkemannPedersen1977`, and were used by Arveson in the study of
extensions; the attribution is that of Davidson (Chapter I, Notes and Remarks of
{cite}`Davidson1996`) and of Pedersen (3.12.17 of {cite}`Pedersen2018`).

The text follows Section 3.12 of Pedersen's book {cite:p}`Pedersen2018`, where multipliers are
operators and double centralizers come second; Busby's paper takes double centralizers as the
definition. The Toeplitz algebra and Coburn's theorem are told as in Davidson's book, which
names the theorem after Coburn (Sections V.1 and V.2 and Chapter V, Notes and Remarks of
{cite}`Davidson1996`). Some authors call $M(A)/A$ the outer multiplier algebra (II.8.4.4 of
{cite}`Blackadar2006`).

% formalisation-note

In Mathlib, the multiplier algebra is defined by double centralizers in
`Mathlib/Analysis/CStarAlgebra/Multiplier.lean` by Jireh Loreaux and Jon Bannon. The other results
are formalised in Tau Ceti by the Tau Ceti contributors: the strict topology, the extension of
homomorphisms, and the embedding of an algebra into the multiplier algebra of an essential ideal are
in the folder `TauCeti/Analysis/CStarAlgebra/Multiplier`, quasicentral approximate units are in
`TauCeti/Analysis/CStarAlgebra/ApproximateUnit/Quasicentral.lean`, and Toeplitz operators are in the
folder `TauCeti/Analysis/Fourier/Hardy`. The corona algebra and the correspondence of
{prf:ref}`thm-busby` were not found in Mathlib or in Tau Ceti.
