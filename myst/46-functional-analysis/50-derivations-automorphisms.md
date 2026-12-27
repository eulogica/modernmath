(sec-derivations-automorphisms)=
# Derivations and automorphisms of C*-algebras

A derivation of a C*-algebra is the infinitesimal form of a one-parameter group of
automorphisms, and an inner derivation is the infinitesimal form of a group of inner
automorphisms. Whether every derivation of an algebra is inner, and whether the inner
derivations and the inner automorphisms form closed sets, are classical questions. The first has
a positive answer for von Neumann algebras and for simple C*-algebras with unit, and the
separable C*-algebras for which the answer is positive are described below. For a C*-algebra
with unit, the closedness of the inner derivations is read off from the primitive ideal space of
[](#sec-primitive-ideal-space). The derivation and automorphism lengths of
[](#sec-lengths-primitive-ideal-space) grade the failure of closedness.

:::{prf:definition} Derivations
:label: def-derivation

A *derivation* of a C*-algebra $A$ is a linear map $\delta\colon A\to A$
such that $\delta(xy)=x\delta(y)+\delta(x)y$ for all $x,y\in A$; it is a
*$*$-derivation* if moreover $\delta(x^*)=\delta(x)^*$ for every $x\in A$.
For $d$ in $A$, or more generally in the multiplier algebra $M(A)$, the map
$\operatorname{ad}(d)(x)=dx-xd$ is a derivation of $A$; a derivation of this
form with $d\in A$ is *inner*, and one with $d\in M(A)$ is *inner in
$M(A)$*. Every derivation is a unique combination
$\delta=\delta_1+i\delta_2$ of $*$-derivations $\delta_1$ and $\delta_2$.
:::

:::{prf:definition} Inner and derivable automorphisms
:label: def-inner-derivable-automorphism

Let $A$ be a C*-algebra and $\operatorname{Aut}(A)$ the group of its
$*$-automorphisms. For a unitary $u$ in $M(A)$ the automorphism
$\operatorname{Ad}(u)(x)=uxu^*$ is *inner*. An automorphism $\alpha$ is
*derivable* if $\alpha=\exp(\delta)$ for a $*$-derivation $\delta$ of $A$. The *uniform topology* on
$\operatorname{Aut}(A)$ is given by the operator norm $\|\alpha-\beta\|$, and
$\operatorname{Aut}_{0}(A)$ denotes the connected component of the identity in
this topology.
:::

:::{prf:theorem} Continuity of derivations
:label: thm-sakai-bounded

Every derivation of a C*-algebra is bounded.
:::

:::{prf:theorem} Derivations and the centre
:label: thm-derivations-centre

Every derivation of a C*-algebra vanishes on its centre.
:::

:::{prf:theorem} Derivations of von Neumann algebras
:label: thm-von-neumann-derivations

Every derivation of a von Neumann algebra is inner. Every derivation of a C*-algebra acting on a Hilbert
space $H$ is *spatial*, that is, of the form $\operatorname{ad}(d)$ for a
bounded operator $d$ on $H$.
:::

:::{prf:theorem} Derivations of simple C*-algebras
:label: thm-simple-derivations

Every derivation of a simple C*-algebra with unit is inner. More generally, every derivation of a
simple C*-algebra $A$ is inner in $M(A)$.
:::

:::{prf:theorem} Derivations of C*-algebras with continuous trace
:label: thm-continuous-trace-derivations

Every derivation of a $\sigma$-unital C*-algebra with continuous trace is inner
in $M(A)$. Every derivation of a unital
$n$-homogeneous C*-algebra is inner.
:::

:::{prf:theorem} Separable C*-algebras with only inner derivations
:label: thm-only-inner-derivations

For a separable C*-algebra $A$ the following conditions are equivalent:

1. every derivation of the multiplier algebra $M(A)$ is inner, or
   equivalently every derivation of $A$ is inner in $M(A)$;
2. every summable central sequence in $A_+$ is trivial;
3. $A=A_1\oplus A_2$, where $A_1$ has continuous trace and $A_2$ is the
   restricted direct sum of simple C*-algebras.

If $A$ is unital, then every derivation of $A$ is inner if and only if $A$ is
the direct sum of finitely many C*-algebras, each simple or homogeneous of
finite degree.
:::

:::{prf:proof}

The equivalence of the three conditions is given here without proof. Condition
(1) holds if and only if $A$ is the direct sum of a family of simple
C*-algebras and a C*-algebra without nontrivial central sequences, and the latter are the separable C*-algebras
with continuous trace. If $A$ is unital and has only inner
derivations, then it has the stated form; this is given here without proof as well. Conversely, simple unital
summands and homogeneous summands of finite degree have only inner derivations
by {prf:ref}`thm-simple-derivations`
and {prf:ref}`thm-continuous-trace-derivations`, and a derivation of a finite
direct sum preserves each summand, since it vanishes on the central
projections ({prf:ref}`thm-derivations-centre`).
:::

:::{prf:theorem} Closedness of the inner derivations
:label: thm-klr-closed

Let $A$ be a unital C*-algebra with centre $Z$. The inner derivations of $A$
form a norm-closed subspace of the space of derivations if and only if there is
a constant $k$ such that $d(a,Z)\leq k\|\operatorname{ad}(a)\|$ for every
$a\in A$. If the inner derivations are norm
closed, then the inner automorphisms form a closed subgroup of
$\operatorname{Aut}(A)$ in the uniform topology, and for separable $A$ the
converse also holds.
If $A$ is separable and $\delta$ is a derivation such that $\exp(t\delta)$ is
inner for uncountably many real $t$, then $\delta$ is inner.
:::

:::{prf:theorem} Inner derivations and the connecting order
:label: thm-somerset-orc

Let $A$ be a noncommutative unital C*-algebra, and let $K_s(A)$ be the least
constant in $[0,\infty]$ with $d(a,Z(A))\leq K_s(A)\|\operatorname{ad}(a)\|$
for every self-adjoint $a\in A$. Then $K_s(A)=\tfrac12\operatorname{Orc}(A)$. Consequently the inner derivations of a
unital C*-algebra $A$ are norm closed if and only if
$\operatorname{Orc}(A)<\infty$.
:::

:::{prf:example}
:label: ex-somerset-not-closed

The unital subalgebra of continuous functions from $[0,1]$ to the $2\times2$
matrices with infinite connecting order
({prf:ref}`ex-connecting-order-values`) is a separable unital C*-algebra
whose inner derivations are not norm closed.
:::

:::{prf:theorem} Automorphisms near the identity
:label: thm-kadison-ringrose-log

If $\alpha$ is an automorphism of a C*-algebra $A$ with $\|\alpha-\iota\|<2$,
where $\iota$ is the identity, then the principal logarithm
$\operatorname{Log}\alpha$ is a $*$-derivation of $A$, so $\alpha$ is
derivable. Every derivable
automorphism lies in $\operatorname{Aut}_0(A)$, and every element of
$\operatorname{Aut}_0(A)$ is a product of derivable automorphisms; moreover $\operatorname{Aut}_0(A)$ is an
open subgroup of $\operatorname{Aut}(A)$ in the uniform topology.
:::

:::{prf:theorem} Automorphisms and Čech cohomology
:label: thm-phillips-raeburn

Let $A$ be a separable C*-algebra with continuous trace and spectrum $X$, and
let $\operatorname{Aut}_{C_0(X)}(A)$ be the group of automorphisms of $A$ that
commute with the central multipliers in $C_0(X)$
({prf:ref}`thm-dauns-hofmann`). There is an exact sequence

$$
0\to\operatorname{Inn}(A)\to\operatorname{Aut}_{C_0(X)}(A)\to H^2(X,\mathbb Z)
$$

whose last map is surjective when $A$ is stable, where $\operatorname{Inn}(A)$
is the group of automorphisms $\operatorname{Ad}(u)$ with $u$ a unitary
multiplier and $H^2(X,\mathbb Z)$ is Čech cohomology.
:::

% history

The subject begins with commutative algebras: Singer observed that a commutative C*-algebra has
no derivations but $0$, and Singer and Wermer proved analogous results for commutative Banach
algebras in 1955 {cite:p}`SingerWermer1955`. Kaplansky showed in 1953 that the derivations of a
von Neumann algebra of type I are inner, and conjectured that all derivations of C*-algebras are
continuous {cite:p}`Kaplansky1953Modules`. Sakai proved the conjecture in 1960
{cite:p}`Sakai1960Conjecture`.

The von Neumann algebras of other types were settled in 1966. Kadison extended Singer's
observation to the centre of an arbitrary C*-algebra, showed that derivations are spatial, and
deduced that those of a hyperfinite von Neumann algebra are inner {cite:p}`Kadison1966`. Sakai
completed the argument for all von Neumann algebras {cite:p}`Sakai1966`, and Kadison added
another proof to the paper before it appeared. In 1967 Kadison and Ringrose studied
automorphisms with the same means and proved {prf:ref}`thm-kadison-ringrose-log`
{cite:p}`KadisonRingrose1967`. A sequel with Lance contains {prf:ref}`thm-klr-closed`, with an
example of a separable C*-algebra in which neither the inner derivations nor the inner
automorphisms form a closed set {cite:p}`KadisonLanceRingrose1967`.

Sakai proved in 1968 that the derivations of a simple C*-algebra with unit are inner
{cite:p}`Sakai1968`, and in 1971 that those of any simple C*-algebra come from multipliers
{cite:p}`Sakai1971Derivations`. For homogeneous C*-algebras the result is from Sproston's thesis
of the same year {cite:p}`Sproston1976`. Akemann, Elliott, Pedersen, and Tomiyama took
multipliers as the general substitute for a unit, and treated the algebras with continuous trace
{cite:p}`AkemannElliottPedersenTomiyama1976`. Elliott then characterised the separable
C*-algebras with only such derivations by means of central sequences {cite:p}`Elliott1977`, and
Akemann and Pedersen gave the characterisation its final form, with ideas that they credit to
Elliott {cite:p}`AkemannPedersen1979`. The statements on single derivations and automorphisms
are close to Pedersen's book {cite:p}`Pedersen2018`.

For which algebras the norm of an inner derivation is twice the distance to the centre was
studied by several authors from 1967 on. Archbold introduced the constants that measure the
failure, among them $K_s(A)$ {cite:p}`Archbold1978`, and Somerset computed it from the primitive
ideal space in 1993 {cite:p}`Somerset1993`. The relation between automorphisms and Čech
cohomology in {prf:ref}`thm-phillips-raeburn` was found by Phillips and Raeburn
{cite:p}`PhillipsRaeburn1980`.

% formalisation-note

The theorem of Johnson and Sinclair, that every derivation of a semisimple Banach algebra is
continuous, is proved in Tau Ceti by the Tau Ceti contributors, in the folder
`TauCeti/Analysis/Normed/Algebra/SeparatingIdeal`. That such a derivation is zero if the algebra is
commutative is in the folder `Derivation` next to it. The automorphisms given by the unitary
elements of the multiplier algebra are in `TauCeti/Analysis/CStarAlgebra/Multiplier/Basic.lean`.
That C*-algebras are semisimple, and the theorems on inner derivations, were not found in Mathlib or
in Tau Ceti.
