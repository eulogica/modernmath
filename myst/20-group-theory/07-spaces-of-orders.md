(sec-spaces-of-orders)=
# Spaces of orders

Identifying a left order with its positive cone makes the set of all left
orders of a group a closed subspace of its power set, hence a compact, totally
disconnected space, on which the group acts by conjugation. Its topology
answers algebraic questions: a group has either finitely many or uncountably
many left orders, and the orders of $\mathbb{Z}^n$ form a Cantor set for
$n\geq2$.

:::{prf:definition} The space of left orders
:label: def-space-of-orders

The *space of left orders* $\mathrm{LO}(G)$ of a group $G$ is the set of
subsets $P\subseteq G$ such that $PP\subseteq P$, $P\cap P^{-1}=\emptyset$ and
$P\cup P^{-1}=G\setminus\{1\}$, that is, of positive cones of left orders
(Definition 1.37 of {cite}`ClayRolfsen2016`), with the topology induced by the
product topology of the power set $2^G$. The subspace $\mathrm{O}(G)$ consists
of the positive cones with $g^{-1}Pg\subseteq P$ for all $g$, those of
bi-orders (Section 1.5.2 of {cite}`ClayRolfsen2016`). According to Clay and
Rolfsen, the definition first appeared in work of Sikora
(Section 1.5.2 of {cite}`ClayRolfsen2016`). The left orders of $G$ are the linear
orders of the set $G$ that are invariant under left multiplication; the
notation $\mathrm{LO}$ is also used for the space of all linear orders of a
set (compare {prf:ref}`def-lo`).
:::

:::{prf:proposition}
:label: prop-lo-compact

$\mathrm{LO}(G)$ and $\mathrm{O}(G)$ are closed subsets of the power set of
$G$, and therefore compact and totally disconnected
(Theorem 1.32 and Problems 1.38 and 1.40 of {cite}`ClayRolfsen2016`). The sets of
left orders in which finitely many given elements are positive form a basis of
the topology (Problem 1.39 of {cite}`ClayRolfsen2016`). If $G$ is countable, with
$G\setminus\{1\}=\{g_1,g_2,\dots\}$, then $d(<,<')=2^{-n}$, for the least $n$
at which the two orders disagree on $g_n$, is a metric defining the topology
(Problem 1.41 of {cite}`ClayRolfsen2016`).
:::

:::{prf:remark}
:label: rem-isolated-orders

An order is isolated in $\mathrm{LO}(G)$ if and only if it is the only left
order in which some finite set of elements are all positive. For a countable
group $G$, the space $\mathrm{LO}(G)$ is metrisable, compact and totally
disconnected, so, if it is non-empty, it is homeomorphic to the Cantor set if
and only if it has no isolated points (Chapter 10 of {cite}`ClayRolfsen2016`).
:::

:::{prf:proposition}
:label: prop-lo-actions

Every automorphism $\varphi$ of $G$ acts on $\mathrm{LO}(G)$ by the
homeomorphism $P\mapsto\varphi(P)$, giving a homomorphism
$\mathrm{Aut}(G)\to\mathrm{Homeo}(\mathrm{LO}(G))$. In particular $G$ acts by
conjugation, $P\mapsto gPg^{-1}$, and the fixed points of this action are the
bi-orders, so $\mathrm{O}(G)$ is closed and $\mathrm{Out}(G)$ acts on it
(Section 10.1 and Problems 10.1 to 10.4 of {cite}`ClayRolfsen2016`). Clay and
Rolfsen write these actions on the right, sending $P$ to $\varphi^{-1}(P)$,
the positive cone of the order in which $x$ precedes $y$ when
$\varphi(x)<\varphi(y)$, and to $g^{-1}Pg$ (Problems 10.1 and 10.3 of
{cite}`ClayRolfsen2016`). With the discrete topology on $G$, the conjugation
action makes $\mathrm{LO}(G)$, when it is non-empty, a $G$-flow in the sense
of {prf:ref}`def-flow`.
:::

:::{prf:theorem} Sikora
:label: thm-sikora

For $n\geq2$ the space $\mathrm{LO}(\mathbb{Z}^n)=\mathrm{O}(\mathbb{Z}^n)$
has no isolated points, and is therefore homeomorphic to the Cantor set
(Theorem 10.5 of {cite}`ClayRolfsen2016`). Clay and Rolfsen attribute the theorem
to Sikora. More generally, $\mathrm{LO}(A)$ has no isolated points for every
torsion-free abelian group $A$ of rank greater than one
(Theorem 10.7 of {cite}`ClayRolfsen2016`), while a torsion-free abelian group of
rank one has exactly two orders (Problem 10.10 of {cite}`ClayRolfsen2016`).
:::

:::{prf:proof}
Given an order of $\mathbb{Z}^n$ and finitely many positive elements
$g_1,\dots,g_k$, one finds another order in which they remain positive. For
$n=2$, the positive and the negative elements lie on the two sides of a line
through the origin, on which the positive elements, if there are any, lie on
one half-line ({prf:ref}`ex-orders-z2`), and a small perturbation of the line
gives such an order. Let $n\geq3$. If the order is Archimedean, Hölder's
{prf:ref}`thm-holder` makes it the order given by the dot product with a
vector $v$ whose orthogonal hyperplane meets $\mathbb{Z}^n$ only in $0$, and a
small perturbation of $v$ keeps the $g_i$ positive. Otherwise there is a
proper non-trivial convex subgroup $K$, and the order is the lexicographic
order of {prf:ref}`prop-left-extensions` given by orders of
$K\cong\mathbb{Z}^p$ and of $\mathbb{Z}^n/K\cong\mathbb{Z}^q$, with $p+q=n$;
since $p$ or $q$ is at least $2$, induction on $n$ applies to the kernel or to
the quotient (Theorem 10.5 and Problem 10.6 of {cite}`ClayRolfsen2016`).
:::

:::{prf:example}
:label: ex-klein-lo

For the Klein bottle group $K$, $\mathrm{LO}(K)$ is a discrete space with four
points, and every orbit of the conjugation action has more than one point,
since $K$ is not bi-orderable (Section 10.1 of {cite}`ClayRolfsen2016`).
:::

:::{prf:theorem}
:label: thm-conradian-finite-or-uncountable

If a group admits a Conradian left order, then it has either finitely many or
uncountably many left orders (Theorem 10.29 of {cite}`ClayRolfsen2016`). Clay and
Rolfsen cite Kopytov and Medvedev for this theorem
(Theorem 10.29 of {cite}`ClayRolfsen2016`).
:::

:::{prf:theorem} Linnell
:label: thm-linnell

Every left-orderable group has either finitely many or uncountably many left
orders (Theorem 10.38 of {cite}`ClayRolfsen2016`). Clay and Rolfsen attribute the
theorem to Linnell.
:::

:::{prf:proof}
Since $G$ is left-orderable, $\mathrm{LO}(G)$ is non-empty, and it is a
$G$-flow under conjugation ({prf:ref}`prop-lo-actions`), so it contains a
minimal subflow $M$, a minimal non-empty closed subset invariant under
conjugation ({prf:ref}`prop-minimal-subflow`), and every orbit in $M$ is dense
in it ({prf:ref}`def-minimal`). If $M$ is finite, an order in $M$ has a
stabiliser of finite index, on which it restricts to a bi-order, so it is
Conradian by {prf:ref}`cor-bi-conradian`, and
{prf:ref}`thm-conradian-finite-or-uncountable` applies. If $M$ is infinite, it
has no isolated points, and a non-empty compact Hausdorff space without
isolated points is uncountable (Theorem 10.38 of {cite}`ClayRolfsen2016`).
:::
