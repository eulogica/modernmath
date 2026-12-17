---
description: "Von Neumann algebras of type I: the factors are the full algebras B(H), and a general one is a direct sum of tensor products of full algebras with abelian von Neumann algebras."
---

(sec-type-i-von-neumann)=
# Von Neumann algebras of type I

The von Neumann algebras of type I are the best understood: a factor of
type I is a full algebra $B(H)$, and a general algebra of type I is a direct
sum of tensor products $B(H_n)\mathbin{\bar\otimes}Z_n$ of full algebras with
abelian von Neumann algebras ([](#sec-abelian-von-neumann)). They are
also the commutants of abelian von Neumann algebras, up to isomorphism.

:::{prf:theorem} Factors of type I
:label: thm-type-i-factors

Let $N$ be a factor of type I on a Hilbert space $H$. Then all nonzero abelian
projections of $N$ are minimal and equivalent, a maximal family $\{p_i\}$ of
mutually orthogonal nonzero abelian projections has sum $1$, and a system of
matrix units $\{e_{ij}\}$ with $e_{ii}=p_i$ generates $N$ as a von Neumann
algebra (III.1.5.2 of {cite}`Blackadar2006`). Consequently there is a unitary
identification $H\cong H_1\otimes H_2$ under which $N=B(H_1)\otimes1$; in
particular $N\cong B(H_1)$ (III.1.5.3 of {cite}`Blackadar2006`), and
$\dim H_1$ is the cardinality of every family of mutually orthogonal minimal
projections of $N$ with sum $1$ (I.8.4 of {cite}`Dixmier1981`). Murray and von
Neumann proved that a factor has this form if and only if it contains a
minimal projection (Lemma 5.3.1 and Theorem IV of {cite}`MurrayvonNeumann1936`).
:::

:::{prf:proposition}
:label: prop-type-i-factor-subalgebra

If $N\cong B(H_1)$ is a factor of type I contained, with the same unit, in a
von Neumann algebra $M$, then
$M\cong B(H_1)\mathbin{\bar\otimes}(N'\cap M)\cong B(H_1)\mathbin{\bar\otimes}pMp$,
where $p$ is a minimal projection of $N$ (III.1.5.5 of {cite}`Blackadar2006`).
:::

:::{prf:theorem} Structure of algebras of type I
:label: thm-type-i-structure

A von Neumann algebra $M$ is of type I if and only if it contains an abelian
projection with central support $1$ (Proposition 5.5.3 of {cite}`Pedersen2018`).
If $M$ is of type I$_n$, then $M\cong B(H_n)\mathbin{\bar\otimes}Z_n$ with
$\dim H_n=n$ and $Z_n$ an abelian von Neumann algebra; the algebras of
type I$_1$ are the abelian ones, and a factor of type I$_n$ with $n$ finite is
isomorphic to $M_n$. Every von Neumann algebra of type I is the direct sum of
the algebras $Mz_{\mathrm{I}_n}$, of type I$_n$, over a family of mutually
orthogonal central projections $z_{\mathrm{I}_n}$ with sum $1$
(III.1.5.12, III.1.5.13 and III.1.5.15 of {cite}`Blackadar2006`). On a separable
Hilbert space $n$ ranges over $1,2,\dots,\infty$, and the decomposition is
unique (Proposition 5.5.7 of {cite}`Pedersen2018`). For AW*-algebras of type I,
Kaplansky proved that two homogeneous algebras of the same degree are
isomorphic as soon as their centres are, by an isomorphism extending a given
isomorphism of the centres (Theorem 1 of {cite}`Kaplansky1952`).
:::

:::{prf:proposition}
:label: prop-type-i-bounded

For a von Neumann algebra $M$ and a positive integer $n$, the following are
equivalent: $M$ is a direct sum of algebras of type I$_m$ with $m\leq n$; $M$
does not contain $n+1$ mutually orthogonal, mutually equivalent, nonzero
projections; $M$ has no C*-subalgebra isomorphic to $M_{n+1}$
(III.1.5.14 of {cite}`Blackadar2006`).
:::

:::{prf:theorem} Commutants of algebras of type I
:label: thm-type-i-commutant

The commutant of an abelian von Neumann algebra is of type I
(III.1.5.17 of {cite}`Blackadar2006`). For a von Neumann algebra $M$ the following
are equivalent: $M$ is of type I; $M'$ is of type I; $M$ is isomorphic to a
von Neumann algebra with abelian commutant; $M'$ is isomorphic to a von Neumann
algebra with abelian commutant (Theorem 5.5.11 of {cite}`Pedersen2018`).
:::

:::{prf:proof}

Let $Z$ be abelian on $H$ and $q$ the projection onto a cyclic subspace
$\overline{Zx}$. Then $q\in Z'$, and $Zq$ has a cyclic vector, so it is a masa
on $qH$ ({prf:ref}`prop-masa-cyclic`) and $qZ'q=Zq$ is abelian. Every
nonzero projection of $Z'$ dominates such a nonzero $q$, so $Z'$ is of type I
(proof of III.1.5.17 of {cite}`Blackadar2006`; proof of Lemma 5.5.10 of {cite}`Pedersen2018`).
:::
