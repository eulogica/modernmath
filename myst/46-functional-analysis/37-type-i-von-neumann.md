---
description: "Von Neumann algebras of type I: the factors are the full algebras B(H), and a general one is a direct sum of tensor products of full algebras with abelian von Neumann algebras."
---

(sec-type-i-von-neumann)=
# Von Neumann algebras of type I

The von Neumann algebras of type I are the best understood: a factor of
type I is a full algebra $B(H)$, and a general algebra of type I is a direct
sum of tensor products $B(H_n)\mathbin{\bar\otimes}Z_n$ of full algebras with
[abelian von Neumann algebras](#sec-abelian-von-neumann). They are
also the commutants of abelian von Neumann algebras, up to isomorphism.

:::{prf:theorem} Factors of type I
:label: thm-type-i-factors

Let $N$ be a factor of type I on a Hilbert space $H$. Then all nonzero abelian
projections of $N$ are minimal and equivalent, a maximal family $\{p_i\}$ of
mutually orthogonal nonzero abelian projections has sum $1$, and a system of
matrix units $\{e_{ij}\}$ with $e_{ii}=p_i$ generates $N$ as a von Neumann
algebra. Consequently there is a unitary
identification $H\cong H_1\otimes H_2$ under which $N=B(H_1)\otimes1$; in
particular $N\cong B(H_1)$, and
$\dim H_1$ is the cardinality of every family of mutually orthogonal minimal
projections of $N$ with sum $1$. A factor has this form if and only if it contains a
minimal projection.
:::

:::{prf:proposition}
:label: prop-type-i-factor-subalgebra

If $N\cong B(H_1)$ is a factor of type I contained, with the same unit, in a
von Neumann algebra $M$, then
$M\cong B(H_1)\mathbin{\bar\otimes}(N'\cap M)\cong B(H_1)\mathbin{\bar\otimes}pMp$,
where $p$ is a minimal projection of $N$.
:::

:::{prf:theorem} Structure of algebras of type I
:label: thm-type-i-structure

A von Neumann algebra $M$ is of type I if and only if it contains an abelian
projection with central support $1$.
If $M$ is of type I$_n$, then $M\cong B(H_n)\mathbin{\bar\otimes}Z_n$ with
$\dim H_n=n$ and $Z_n$ an abelian von Neumann algebra; the algebras of
type I$_1$ are the abelian ones, and a factor of type I$_n$ with $n$ finite is
isomorphic to $M_n$. Every von Neumann algebra of type I is the direct sum of
the algebras $Mz_{\mathrm{I}_n}$, of type I$_n$, over a family of mutually
orthogonal central projections $z_{\mathrm{I}_n}$ with sum $1$. On a separable
Hilbert space $n$ ranges over $1,2,\dots,\infty$, and the decomposition is
unique. More generally, two homogeneous AW*- algebras of type I of the same degree are
isomorphic as soon as their centres are, by an isomorphism extending a given
isomorphism of the centres.
:::

:::{prf:proposition}
:label: prop-type-i-bounded

For a von Neumann algebra $M$ and a positive integer $n$, the following are
equivalent: $M$ is a direct sum of algebras of type I$_m$ with $m\leq n$; $M$
does not contain $n+1$ mutually orthogonal, mutually equivalent, nonzero
projections; $M$ has no C*-subalgebra isomorphic to $M_{n+1}$.
:::

:::{prf:theorem} Commutants of algebras of type I
:label: thm-type-i-commutant

The commutant of an abelian von Neumann algebra is of type I. For a von Neumann algebra $M$ the following
are equivalent: $M$ is of type I; $M'$ is of type I; $M$ is isomorphic to a
von Neumann algebra with abelian commutant; $M'$ is isomorphic to a von Neumann
algebra with abelian commutant.
:::

:::{prf:proof}

Let $Z$ be abelian on $H$ and $q$ the projection onto a cyclic subspace
$\overline{Zx}$. Then $q\in Z'$, and $Zq$ has a cyclic vector, so it is a masa
on $qH$ ({prf:ref}`prop-masa-cyclic`) and $qZ'q=Zq$ is abelian. Every
nonzero projection of $Z'$ dominates such a nonzero $q$, so $Z'$ is of type I.
:::

% history

Murray and von Neumann determined the factors of type I in 1936. They call a factor direct if it
is the algebra of all operators on one factor of a tensor product, and prove that a factor is
direct if and only if it contains a minimal projection (Lemma 5.3.1 and Theorem IV of
{cite}`MurrayvonNeumann1936`). For a finite-dimensional space they derive the statement from the
theorems of Burnside, Frobenius, and Schur on matrix representations of groups.

The algebras of type I that are not factors were studied around 1950, and in several ways. Von Neumann's
reduction theory of 1949 writes every algebra on a separable Hilbert space as a direct integral of factors
(Theorem VII, p. 460 of {cite}`vonNeumann1949`), and so it describes those of type I as well (p. 460 of
{cite}`Kaplansky1952`). Segal treated them in 1951 as matrix algebras over commutative algebras, without this
restriction, in the paper on multiplicity theory {cite:p}`Segal1951Decompositions`. In the same year Dixmier
gave another account, in a paper on reduction {cite:p}`Dixmier1951Reduction`. Abelian projections, on which the
present proofs rest, come from Dixmier's paper of 1949 ({cite}`Dixmier1949`; 5.5.14 of {cite}`Pedersen2018`).

Kaplansky introduced AW*-algebras of type I in 1951 and determined their structure in 1952.
Matrix units with weak limits are not available there. Kaplansky showed instead that a
homogeneous algebra is determined by its centre and its degree
({cite}`Kaplansky1951Projections`; Theorem 1 of {cite}`Kaplansky1952`). The survey of the
earlier work above is taken from the introduction of that paper. The text follows the books of
Blackadar and Pedersen {cite:p}`Blackadar2006, Pedersen2018`; the factors of type I are treated
also in Dixmier's book (I.8.4 of {cite}`Dixmier1981`).
