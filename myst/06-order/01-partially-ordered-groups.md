(sec-po-groups)=
# Partially ordered groups

A partially ordered group is a group with a partial order that both
multiplications preserve. The order is determined by its positive elements,
which form a normal subsemigroup meeting its inverse only in the identity, and
the classes of directed, lattice-ordered, and totally ordered groups are
singled out by properties of this semigroup. The totally ordered groups are
the subject of the next entries, and the lattice-ordered groups of
[](#sec-l-groups).

:::{prf:definition} Partially ordered group
:label: def-po-group

A *partially ordered group* is a group $G$ with a partial order $\leq$
such that $f\leq g$ implies $hf\leq hg$ and $fh\leq gh$ for all
$f,g,h\in G$; if only $fh\leq gh$ is required, $G$ is a *right partially
ordered group*. A partially ordered
group is *directed* if every two elements have an upper and a lower
bound, *lattice-ordered*, or an *$\ell$-group*, if every two
elements $g,h$ have a least upper bound $g\vee h$ and a greatest lower bound
$g\wedge h$, and *totally ordered* if every two elements are comparable. The set $G^+=\{g\in G : g\geq1\}$ is the
*positive cone* of $G$, also called the set of positive elements of
$G$.
:::

:::{prf:theorem} Positive cones
:label: thm-po-positive-cone

A subset $P$ of a group $G$ is the positive cone of a partial order making $G$
a partially ordered group if and only if $P\cap P^{-1}=\{1\}$, $PP\subseteq P$,
and $xPx^{-1}\subseteq P$ for all $x\in G$. The order is then given by $f\leq g$
if and only if $f^{-1}g\in P$.
:::

:::{prf:proof}
If $G$ is a partially ordered group, then $f\leq g$ if and only if
$1\leq f^{-1}g$, by invariance; the three conditions on $P=G^+$ follow from
antisymmetry, transitivity, and invariance under conjugation. Conversely, the
three conditions make the relation $f^{-1}g\in P$ reflexive, antisymmetric,
transitive, and invariant under multiplication on both sides; since
$gf^{-1}=f(f^{-1}g)f^{-1}$ and $P$ is normal, $f^{-1}g\in P$ if and only if
$gf^{-1}\in P$.
:::

:::{prf:proposition}
:label: prop-directed

A partially ordered group $G$ is directed if and only if $G^+$ generates $G$; it is totally ordered if and only if
$G=G^+\cup(G^+)^{-1}$.
:::

:::{prf:proof}
If $G$ is directed and $g\in G$, let $h$ be an upper bound of $g$ and $1$;
then $h$ and $hg^{-1}$ lie in $G^+$ and $g=(hg^{-1})^{-1}h$. Conversely, since $G^+$ is a normal
subsemigroup, every element of the subgroup it generates has the form
$g=fh^{-1}$ with $f,h\in G^+$, and then $f=gh\geq g$ and $f\geq1$, so every element
has an upper bound in common with $1$; translating, every two elements have an
upper bound, and similarly a lower bound.
:::

:::{prf:lemma}
:label: lem-po-inverse

In a partially ordered group, $g\leq h$ if and only if $h^{-1}\leq g^{-1}$. If
$g\vee h$ exists, then so does $g^{-1}\wedge h^{-1}$, and
$g^{-1}\wedge h^{-1}=(g\vee h)^{-1}$; dually, $g^{-1}\vee h^{-1}=(g\wedge
h)^{-1}$ whenever $g\wedge h$ exists.
:::

:::{prf:example}
:label: ex-po-groups

1. The additive groups $\mathbb{Z}$, $\mathbb{Q}$, and $\mathbb{R}$ are
   totally ordered groups under their usual orders.
1. The cartesian product of a family of partially ordered groups, ordered
   coordinatewise (the *cardinal order*), is a partially ordered group, and
   it is directed or lattice-ordered if all the factors are. The group of all
   real sequences is lattice-ordered in this way, and so are its subgroups of the
   bounded, the convergent, and the eventually zero sequences.
1. The additive group of all polynomial functions on $[0,1]$ with real
   coefficients, with the functions that are non-negative on $[0,1]$ as positive
   cone, is directed but not lattice-ordered.
1. For a partially ordered set $(\Omega,\leq)$, the group $A(\Omega)$ of
   order-preserving permutations of $\Omega$, ordered by $f\leq g$ if $f$ lies
   below $g$ at every point, is a partially ordered group; it is lattice-ordered
   when $\Omega$ is totally ordered.
:::

:::{prf:definition} O-groups and O*-groups
:label: def-o-group

A group is an *O-group* if it admits a total order making it a partially
ordered group, and an *O*-group* if every partial order making it a
partially ordered group can be extended to such a total order. In the language of
[](#sec-bi-orderable), the O-groups are the bi-orderable groups.
:::

:::{prf:theorem}
:label: thm-abelian-o-star

An abelian group is an O*-group if and only if it is torsion-free.
:::

:::{prf:remark}
:label: rem-positive-cone-conventions

For a total order the positive cone of {prf:ref}`def-po-group` contains
the identity, whereas the positive cone of an order in the later sections does
not; the two differ by $\{1\}$.
:::

% history

Total orders on groups were studied before partial ones. Hölder gave axioms for the measurement
of magnitudes in 1901 {cite:p}`Hoelder1901`, and Hahn determined in 1907 the totally ordered
abelian groups in general, without the axiom of Archimedes {cite:p}`Hahn1907`. Partial orders
entered in two ways. One is divisibility: Levi, who took up axioms of Dedekind, studied in 1913
the groups, abelian ones above all, in which a greatest common divisor can be defined
{cite:p}`Levi1913`, and Lorenzen based the theory of ideals in 1939 on commutative semigroups
with cancellation and their groups of quotients {cite:p}`Lorenzen1939`. The other is functional
analysis: the partially ordered linear spaces of Kantorovich, of 1937, are defined by conditions
on their positive elements {cite:p}`Kantorovich1937`.

In 1940 Clifford studied partially ordered abelian groups for their own sake, under the
assumption that every two elements have an upper bound, and remarked that their theory is
contained in Lorenzen's {cite:p}`Clifford1940`. Birkhoff's paper of 1942 on lattice-ordered
groups admits groups that are not commutative, and determines which semigroups are positive
cones {cite:p}`Birkhoff1942`; see also Chapter II, Theorem 4 of {cite}`Fuchs1963`. Fuchs
attributes the first statement of {prf:ref}`prop-directed` to Clifford, and to Birkhoff most
examples of the list, from which the polynomial functions in {prf:ref}`ex-po-groups` are taken
(Chapter II, Sections 2 and 3 of {cite}`Fuchs1963`).

That a partial order on a set extends to a total order was proved by Szpilrajn in 1930
{cite:p}`Szpilrajn1930`. For groups the total order must be invariant as well.
{prf:ref}`thm-abelian-o-star` on abelian groups is attributed by Fuchs (Chapter III, Corollary
13 of {cite}`Fuchs1963`) to Lorenzen {cite:p}`Lorenzen1939`, to Šimbireva
{cite:p}`Simbireva1947`, whose paper of 1947 treats partially ordered groups in general, and to
Everett {cite:p}`Everett1950`, whose note takes up a paper of Fuchs on the extension of partial
orders {cite:p}`Fuchs1950`. In the same year Ohnishi characterised the groups in which every
partial order extends to a total one {cite:p}`Ohnishi1950`; Fuchs derives the abelian case from
this criterion.

The text follows the books of Fuchs {cite:p}`Fuchs1963` and Glass {cite:p}`Glass1999`. The names
O-group and O*-group are taken from Fuchs (Chapter III, Sections 2 and 4 of {cite}`Fuchs1963`).
The positive cone of Fuchs contains the identity, as it does here; that of Clay and Rolfsen
(Section 1.4 of {cite}`ClayRolfsen2016`) does not. Glass, who calls $G^+$ the set of positive
elements, warns of the ambiguity (Section 1.1 of {cite}`Glass1999`).
