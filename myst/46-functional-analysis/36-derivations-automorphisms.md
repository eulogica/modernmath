(sec-derivations-automorphisms)=
# Derivations and automorphisms of C*-algebras

A derivation of a C*-algebra is the infinitesimal form of a one-parameter group
of automorphisms, and an inner derivation is the infinitesimal form of a group
of inner automorphisms. Whether every derivation of an algebra is inner, and
whether the inner derivations and the inner automorphisms form closed sets, are
classical questions, answered for von Neumann algebras by Sakai and Kadison,
for simple C*-algebras by Sakai, for separable C*-algebras by Elliott and by
Akemann and Pedersen, and, as far as closedness is concerned, by Kadison,
Lance and Ringrose and by Somerset, whose answer is read off from the primitive
ideal space of [](#sec-primitive-ideal-space). This section collects
these results. The derivation and automorphism lengths of
[](#sec-lengths-primitive-ideal-space) grade the failure of
closedness.

:::{prf:definition} Derivations
:label: def-derivation

A *derivation* of a C*-algebra $A$ is a linear map $\delta\colon A\to A$
such that $\delta(xy)=x\delta(y)+\delta(x)y$ for all $x,y\in A$; it is a
*$*$-derivation* if moreover $\delta(x^*)=\delta(x)^*$ for every $x\in A$.
For $d$ in $A$, or more generally in the multiplier algebra $M(A)$, the map
$\operatorname{ad}(d)(x)=dx-xd$ is a derivation of $A$; a derivation of this
form with $d\in A$ is *inner*, and one with $d\in M(A)$ is *inner in
$M(A)$* (8.6.1 of {cite}`Pedersen2018`). Every derivation is a unique combination
$\delta=\delta_1+i\delta_2$ of $*$-derivations $\delta_1$ and $\delta_2$
(8.6.1 of {cite}`Pedersen2018`).
:::

:::{prf:definition} Inner and derivable automorphisms
:label: def-inner-derivable-automorphism

Let $A$ be a C*-algebra and $\operatorname{Aut}(A)$ the group of its
$*$-automorphisms. For a unitary $u$ in $M(A)$ the automorphism
$\operatorname{Ad}(u)(x)=uxu^*$ is *inner*. An automorphism $\alpha$ is
*derivable* if $\alpha=\exp(\delta)$ for a $*$-derivation $\delta$ of $A$
(8.6.1 and 8.7.1 of {cite}`Pedersen2018`). The *uniform topology* on
$\operatorname{Aut}(A)$ is given by the operator norm $\|\alpha-\beta\|$, and
$\operatorname{Aut}_{0}(A)$ denotes the connected component of the identity in
this topology (Corollary 8.7.8 of {cite}`Pedersen2018`).
:::

:::{prf:theorem} Sakai
:label: thm-sakai-bounded

Every derivation of a C*-algebra is bounded
(Proposition 8.6.3 and the notes in 8.6.17 of {cite}`Pedersen2018`).
:::

:::{prf:theorem}
:label: thm-derivations-centre

Every derivation of a C*-algebra vanishes on its centre
(Theorem 2 of {cite}`Kadison1966`).
:::

:::{prf:theorem} Sakai, Kadison
:label: thm-von-neumann-derivations

Every derivation of a von Neumann algebra is inner
(Corollary 8.6.6 of {cite}`Pedersen2018`); see also Theorem 15 of {cite}`Kadison1966`. This
was proved by Sakai and by Kadison (see the notes in 8.6.17 of {cite}`Pedersen2018`), from
Kadison's theorem that every derivation of a C*-algebra acting on a Hilbert
space $H$ is *spatial*, that is, of the form $\operatorname{ad}(d)$ for a
bounded operator $d$ on $H$ (p. 281 and Theorem 4 of {cite}`Kadison1966`).
:::

:::{prf:theorem} Sakai
:label: thm-simple-derivations

Every derivation of a simple C*-algebra with unit is inner
(p. 205 of {cite}`Sakai1968`). More generally, every derivation of a
simple C*-algebra $A$ is inner in $M(A)$ (Corollary 8.6.10 of {cite}`Pedersen2018`).
:::

:::{prf:theorem}
:label: thm-continuous-trace-derivations

Every derivation of a $\sigma$-unital C*-algebra with continuous trace is inner
in $M(A)$ (Proposition 8.6.11 of {cite}`Pedersen2018`). Every derivation of a unital
$n$-homogeneous C*-algebra is inner (Theorem 1 of {cite}`Sproston1976`).
:::

:::{prf:theorem} Akemann–Elliott–Pedersen
:label: thm-only-inner-derivations

For a separable C*-algebra $A$ the following conditions are equivalent
(Theorem 3.9 of {cite}`AkemannPedersen1979`):

1. every derivation of the multiplier algebra $M(A)$ is inner, or
   equivalently every derivation of $A$ is inner in $M(A)$
   (p. 1047 of {cite}`AkemannPedersen1979`);
2. every summable central sequence in $A_+$ is trivial;
3. $A=A_1\oplus A_2$, where $A_1$ has continuous trace and $A_2$ is the
   restricted direct sum of simple C*-algebras.

If $A$ is unital, then every derivation of $A$ is inner if and only if $A$ is
the direct sum of finitely many C*-algebras, each simple or homogeneous of
finite degree.
:::

:::{prf:proof}

The equivalence of the three conditions is
Theorem 3.9 of {cite}`AkemannPedersen1979`. Elliott had shown that condition
(1) holds if and only if $A$ is the direct sum of a family of simple
C*-algebras and a C*-algebra without nontrivial central sequences
(Theorem 1 of {cite}`Elliott1977`), and the latter are the separable C*-algebras
with continuous trace (Theorem 2.4 of {cite}`AkemannPedersen1979`). If $A$ is unital and has only inner
derivations, then it has the stated form
(Corollary 3.10 of {cite}`AkemannPedersen1979`). Conversely, simple unital
summands and homogeneous summands of finite degree have only inner derivations
by {prf:ref}`thm-simple-derivations`
and {prf:ref}`thm-continuous-trace-derivations`, and a derivation of a finite
direct sum preserves each summand, since it vanishes on the central
projections ({prf:ref}`thm-derivations-centre`).
:::

:::{prf:theorem} Kadison–Lance–Ringrose
:label: thm-klr-closed

Let $A$ be a unital C*-algebra with centre $Z$. The inner derivations of $A$
form a norm-closed subspace of the space of derivations if and only if there is
a constant $k$ such that $d(a,Z)\leq k\|\operatorname{ad}(a)\|$ for every
$a\in A$ (p. 308 of {cite}`Somerset1993`). If the inner derivations are norm
closed, then the inner automorphisms form a closed subgroup of
$\operatorname{Aut}(A)$ in the uniform topology, and for separable $A$ the
converse also holds (Theorem 5.3 of {cite}`KadisonLanceRingrose1967`).
If $A$ is separable and $\delta$ is a derivation such that $\exp(t\delta)$ is
inner for uncountably many real $t$, then $\delta$ is inner
(Theorem 4.3 of {cite}`KadisonLanceRingrose1967`).
:::

:::{prf:theorem} Somerset
:label: thm-somerset-orc

Let $A$ be a noncommutative unital C*-algebra, and let $K_s(A)$ be the least
constant in $[0,\infty]$ with $d(a,Z(A))\leq K_s(A)\|\operatorname{ad}(a)\|$
for every self-adjoint $a\in A$. Then $K_s(A)=\tfrac12\operatorname{Orc}(A)$
(Theorem 4.4 of {cite}`Somerset1993`). Consequently the inner derivations of a
unital C*-algebra $A$ are norm closed if and only if
$\operatorname{Orc}(A)<\infty$ (Corollary 4.6 of {cite}`Somerset1993`).
:::

:::{prf:example}
:label: ex-somerset-not-closed

The unital subalgebra of continuous functions from $[0,1]$ to the $2\times2$
matrices with infinite connecting order
({prf:ref}`ex-connecting-order-values`) is a separable unital C*-algebra
whose inner derivations are not norm closed
(Example 2.8 and Corollary 4.6 of {cite}`Somerset1993`).
:::

:::{prf:theorem} Kadison–Ringrose
:label: thm-kadison-ringrose-log

If $\alpha$ is an automorphism of a C*-algebra $A$ with $\|\alpha-\iota\|<2$,
where $\iota$ is the identity, then the principal logarithm
$\operatorname{Log}\alpha$ is a $*$-derivation of $A$, so $\alpha$ is
derivable (Theorem 8.7.7 of {cite}`Pedersen2018`); this is due to Kadison and
Ringrose (see the notes in 8.7.11 of {cite}`Pedersen2018`). Every derivable
automorphism lies in $\operatorname{Aut}_0(A)$, and every element of
$\operatorname{Aut}_0(A)$ is a product of derivable automorphisms
(Corollary 8.7.8 of {cite}`Pedersen2018`); moreover $\operatorname{Aut}_0(A)$ is an
open subgroup of $\operatorname{Aut}(A)$ in the uniform topology
(Theorem 7 of {cite}`KadisonRingrose1967`).
:::

:::{prf:theorem} Phillips–Raeburn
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
multiplier and $H^2(X,\mathbb Z)$ is Čech cohomology
(1.2 and Theorem 2.1 of {cite}`PhillipsRaeburn1980`).
:::
