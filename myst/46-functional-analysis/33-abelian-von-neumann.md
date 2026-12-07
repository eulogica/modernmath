(sec-abelian-von-neumann)=
# Abelian von Neumann algebras

Abelian von Neumann algebras are the algebras $L^\infty(Z,\nu)$ of measure
theory, acting by multiplication; a commutative C*-algebra is a $C(X)$, and
taking its weak closure in a representation replaces continuous functions by
bounded measurable ones. The maximal abelian subalgebras of a von Neumann
algebra contain its centre and control it: an algebra of operators is a von
Neumann algebra as soon as its maximal abelian subalgebras are.

:::{prf:definition} Maximal abelian subalgebras
:label: def-masa

A commutative C*-subalgebra $A$ of a C*-algebra $B$ is *maximal
commutative*, or a *maximal abelian subalgebra* (a *masa*), if it
is not contained in a larger commutative C*-subalgebra of $B$; it then
contains the centre of $B$. A commutative C*-subalgebra $A$ of a von Neumann
algebra $M$ is maximal commutative if and only if $A=A'\cap M$; in particular
$A$ is maximal commutative in $B(H)$ if and only if $A=A'$
(2.8.1 of {cite}`Pedersen2018`), and it is then a von Neumann algebra, being a
commutant ({prf:ref}`def-von-neumann-algebra`).
:::

:::{prf:theorem} Structure of abelian von Neumann algebras
:label: thm-abelian-vn-structure

Let $Z$ be an abelian von Neumann algebra on a Hilbert space $H$. There are a
locally compact space $T$ and a positive measure $\nu$ on $T$ with support $T$
such that $Z$ is isometrically $*$-isomorphic to $L^\infty(T,\nu)$; if $H$ is
separable, $T$ can be taken compact and second countable
(I.7.3, Theorem 1 of {cite}`Dixmier1981`). Pedersen states the separable case with
$T$ locally compact and second countable and $\nu$ a probability measure
(Theorem 3.4.4 of {cite}`Pedersen2018`). Abstractly, every commutative W*-algebra is
isomorphic to $L^\infty(\Gamma,\nu)$ for a localizable measure space
$(\Gamma,\nu)$ (Proposition 1.18.1 of {cite}`Sakai1971`). Pedersen attributes the
characterisation of arbitrary commutative von Neumann algebras to Segal
(3.4.5 of {cite}`Pedersen2018`).
:::

:::{prf:theorem} Multiplication algebras
:label: thm-multiplication-masa

Let $T$ be a locally compact space, $\nu$ a positive measure on $T$ and
$H=L^2(T,\nu)$. For $f\in L^\infty(T,\nu)$ let $M_f$ be the operator of
multiplication by $f$ on $H$. Then $\{M_f\}$ is a von Neumann algebra equal to
its commutant, hence a masa in $B(H)$, and $f\mapsto M_f$ is an isometric
$*$-isomorphism of $L^\infty(T,\nu)$ onto it
(I.7.3, Theorem 2 of {cite}`Dixmier1981`). If $\nu$ is a bounded Radon measure, the
strong closure of the algebra of multiplications by functions in $C_0(T)$ is
this algebra (Proposition 3.4.2 of {cite}`Pedersen2018`).
:::

:::{prf:proposition}
:label: prop-masa-cyclic

A commutative von Neumann algebra on $H$ with a cyclic vector is maximal
commutative in $B(H)$, and the converse holds if $H$ is separable
(Proposition 2.8.3 of {cite}`Pedersen2018`). More generally, a countably
decomposable commutative von Neumann algebra (one in which every family of
mutually orthogonal nonzero projections is countable) is a masa in $B(H)$ if
and only if it has a cyclic and separating vector
(III.1.2.1 and III.1.5.19 of {cite}`Blackadar2006`).
:::

:::{prf:theorem}
:label: thm-masa-separable

Every maximal commutative von Neumann algebra on a separable Hilbert space is
spatially isomorphic to an algebra $L^\infty(T,\mu)$ acting by multiplication
on $L^2(T,\mu)$, for some locally compact, second countable Hausdorff space
$T$ (Proposition 3.4.3 of {cite}`Pedersen2018`). More generally, if $Z$ is any
commutative von Neumann algebra on $H$, then $H$ decomposes uniquely as an
orthogonal sum $\bigoplus_nH_n$, $1\leq n\leq\infty$, of subspaces invariant
under $Z$ such that $Z$ restricted to $H_n$ is spatially isomorphic to the
$n$-fold amplification of $L^\infty(X_n,\mu_n)$ acting on $L^2(X_n,\mu_n)$,
for locally finite measure spaces $(X_n,\mu_n)$
(III.1.5.18 of {cite}`Blackadar2006`).
:::

:::{prf:theorem}
:label: thm-vn-via-masas

For a C*-subalgebra $M$ of $B(H)$ the following are equivalent
(Theorem 2.8.4 of {cite}`Pedersen2018`):

1. $M$ is a von Neumann algebra;
1. $M$ contains the limit of each bounded increasing net of mutually
   commuting self-adjoint elements of $M$;
1. each maximal commutative C*-subalgebra of $M$ is a von Neumann
   algebra;
1. $M$ contains the spectral projections of each of its self-adjoint
   elements, and the sum of every family of mutually orthogonal projections of
   $M$.

If $H$ is separable, the first part of the last condition suffices
(Corollary 2.8.8 of {cite}`Pedersen2018`). Pedersen traces the idea of
characterising von Neumann algebras by their maximal commutative subalgebras
to Kaplansky, and the theorem is his own (2.8.9 of {cite}`Pedersen2018`).
:::
