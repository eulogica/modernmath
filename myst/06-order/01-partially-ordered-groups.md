(sec-po-groups)=
# Partially ordered groups

A partially ordered group is a group with a partial order that both
multiplications preserve. The order is determined by its positive elements,
which form a normal subsemigroup meeting its inverse only in the identity, and
the classes of directed, lattice-ordered and totally ordered groups are
singled out by properties of this semigroup. The totally ordered groups are
the subject of the rest of this strand, the lattice-ordered groups of
[](#sec-l-groups).

:::{prf:definition} Partially ordered group
:label: def-po-group

A *partially ordered group* is a group $G$ with a partial order $\leq$
such that $f\leq g$ implies $hf\leq hg$ and $fh\leq gh$ for all
$f,g,h\in G$; if only $fh\leq gh$ is required, $G$ is a *right partially
ordered group* (Sections 1.1 and 1.2 of {cite}`Glass1999`). A partially ordered
group is *directed* if every two elements have an upper and a lower
bound, *lattice-ordered*, or an *$\ell$-group*, if every two
elements $g,h$ have a least upper bound $g\vee h$ and a greatest lower bound
$g\wedge h$, and *totally ordered* if every two elements are comparable
(Section 1.2 of {cite}`Glass1999`). The set $G^+=\{g\in G : g\geq1\}$ is the
*positive cone* of $G$, which Glass calls the set of positive elements of
$G$ (Section 1.1 of {cite}`Glass1999`).
:::

:::{prf:theorem} Positive cones
:label: thm-po-positive-cone

A subset $P$ of a group $G$ is the positive cone of a partial order making $G$
a partially ordered group if and only if $P\cap P^{-1}=\{1\}$, $PP\subseteq P$
and $xPx^{-1}\subseteq P$ for all $x\in G$
(Chapter II, Theorem 2 of {cite}`Fuchs1963`). The order is then given by $f\leq g$
if and only if $f^{-1}g\in P$.
:::

:::{prf:proof}
If $G$ is a partially ordered group, then $f\leq g$ if and only if
$1\leq f^{-1}g$, by invariance; the three conditions on $P=G^+$ follow from
antisymmetry, transitivity and invariance under conjugation. Conversely, the
three conditions make the relation $f^{-1}g\in P$ reflexive, antisymmetric,
transitive and invariant under multiplication on both sides; since
$gf^{-1}=f(f^{-1}g)f^{-1}$ and $P$ is normal, $f^{-1}g\in P$ if and only if
$gf^{-1}\in P$.
:::

:::{prf:proposition}
:label: prop-directed

A partially ordered group $G$ is directed if and only if $G^+$ generates $G$
(Lemma 2.1.8 of {cite}`Glass1999`); it is totally ordered if and only if
$G=G^+\cup(G^+)^{-1}$ (Chapter II, Proposition 3 of {cite}`Fuchs1963`). Fuchs
attributes the first statement to Clifford
(Chapter II, Proposition 1 of {cite}`Fuchs1963`).
:::

:::{prf:proof}
If $G$ is directed and $g\in G$, let $h$ be an upper bound of $g$ and $1$;
then $h$ and $hg^{-1}$ lie in $G^+$ and $g=(hg^{-1})^{-1}h$. Conversely, since $G^+$ is a normal
subsemigroup, every element of the subgroup it generates has the form
$g=fh^{-1}$ with $f,h\in G^+$, and then $f=gh\geq g$ and $f\geq1$, so every element
has an upper bound in common with $1$; translating, every two elements have an
upper bound, and similarly a lower bound (Lemma 2.1.8 of {cite}`Glass1999`).
:::

:::{prf:lemma}
:label: lem-po-inverse

In a partially ordered group, $g\leq h$ if and only if $h^{-1}\leq g^{-1}$. If
$g\vee h$ exists, then so does $g^{-1}\wedge h^{-1}$, and
$g^{-1}\wedge h^{-1}=(g\vee h)^{-1}$; dually, $g^{-1}\vee h^{-1}=(g\wedge
h)^{-1}$ whenever $g\wedge h$ exists (Lemmas 2.3.1 and 2.3.2 of {cite}`Glass1999`).
:::

:::{prf:example}
:label: ex-po-groups

1. The additive groups $\mathbb{Z}$, $\mathbb{Q}$ and $\mathbb{R}$ are
   totally ordered groups under their usual orders.
1. The cartesian product of a family of partially ordered groups, ordered
   coordinatewise (the *cardinal order*), is a partially ordered group, and
   it is directed or lattice-ordered if all the factors are. The group of all
   real sequences is lattice-ordered in this way, and so are its subgroups of the
   bounded, the convergent and the eventually zero sequences
   (Example 1.3.13 of {cite}`Glass1999`).
1. The additive group of all polynomial functions on $[0,1]$ with real
   coefficients, with the functions that are non-negative on $[0,1]$ as positive
   cone, is directed but not lattice-ordered
   (Chapter II, Section 3, Example 7 of {cite}`Fuchs1963`).
1. For a partially ordered set $(\Omega,\leq)$, the group $A(\Omega)$ of
   order-preserving permutations of $\Omega$, ordered by $f\leq g$ if $f$ lies
   below $g$ at every point, is a partially ordered group; it is lattice-ordered
   when $\Omega$ is totally ordered (Example 1.3.19 of {cite}`Glass1999`).
:::

:::{prf:definition} O-groups and O*-groups
:label: def-o-group

A group is an *O-group* if it admits a total order making it a partially
ordered group, and an *O*-group* if every partial order making it a
partially ordered group can be extended to such a total order
(Chapter III, Sections 2 and 4 of {cite}`Fuchs1963`). In the language of
[](#sec-bi-orderable), the O-groups are the bi-orderable groups.
:::

:::{prf:theorem}
:label: thm-abelian-o-star

An abelian group is an O*-group if and only if it is torsion-free
(Chapter III, Corollary 13 of {cite}`Fuchs1963`). Fuchs attributes this theorem to
Lorenzen, Šimbireva and Everett (Chapter III, Corollary 13 of {cite}`Fuchs1963`).
:::

:::{prf:remark}
:label: rem-positive-cone-conventions

For a total order the positive cone of {prf:ref}`def-po-group` contains
the identity, whereas the positive cone of an order in the later sections does
not, as in (Section 1.4 of {cite}`ClayRolfsen2016`); the two differ by $\{1\}$.
Glass warns of the same ambiguity (Section 1.1 of {cite}`Glass1999`).
:::
