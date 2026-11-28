(sec-archimedean)=
# Archimedean ordered groups

An order is Archimedean when no positive element is infinitely small compared
with another. Hölder's theorem says that the Archimedean ordered groups are
exactly the subgroups of the additive reals, so they are abelian, and Hion's
lemma that their order-preserving homomorphisms are multiplications by
positive reals. These are the building blocks of every ordered group, through
the convex subgroups of [](#sec-convex-subgroups).

:::{prf:definition} Archimedean order
:label: def-archimedean

An order $<$ of a group $G$ is *Archimedean* if for every pair of
positive elements $g,h\in G$ there is $n>0$ with $h<g^n$
(Section 2.1 of {cite}`ClayRolfsen2016`). The usual orders of $\mathbb{Q}$ and
$\mathbb{R}$ are Archimedean.
:::

:::{prf:example}
:label: ex-archimedean-z2

The orders of $\mathbb{Z}^2$ given by a vector of irrational slope
({prf:ref}`ex-orders-z2`) are Archimedean; the lexicographic order is not
(Problem 2.1 of {cite}`ClayRolfsen2016`).
:::

:::{prf:lemma}
:label: lem-halving

If a bi-ordered group has no least positive element, then for every $p>1$
there is $q>1$ with $q^2<p$ (Lemma 2.5 of {cite}`ClayRolfsen2016`).
:::

:::{prf:proof}
Choose $p>r>s>1$. If $(rs^{-1})^2\geq r$, then $s^{-1}rs^{-1}\geq1$, so
$r\geq s^2$ and $q=s$ will do; otherwise $q=rs^{-1}$ will do
(Lemma 2.5 of {cite}`ClayRolfsen2016`).
:::

:::{prf:lemma}
:label: lem-archimedean-abelian

Every Archimedean bi-ordered group is abelian
(Lemma 2.4 of {cite}`ClayRolfsen2016`).
:::

:::{prf:proof}
If the positive cone has a least element $p$, then every $g$ lies between
consecutive powers $p^n\leq g<p^{n+1}$, so $1\leq p^{-n}g<p$ forces $g=p^n$ and
$G=\langle p\rangle$. Otherwise suppose that $g$, $h$ and
$ghg^{-1}h^{-1}$ are positive, choose $x>1$ with $x^2<ghg^{-1}h^{-1}$ by
{prf:ref}`lem-halving`, and integers with $x^m\leq g<x^{m+1}$ and
$x^n\leq h<x^{n+1}$; multiplying the inequalities gives
$ghg^{-1}h^{-1}<x^2$, a contradiction (Lemma 2.4 of {cite}`ClayRolfsen2016`).
:::

:::{prf:theorem} Hölder's theorem
:label: thm-holder

A bi-ordered group is Archimedean if and only if it is isomorphic to a
subgroup of the additive group of real numbers by an isomorphism that carries
its order to the usual order of $\mathbb{R}$
(Theorem 2.6 of {cite}`ClayRolfsen2016`; Chapter IV, Theorem 1 of {cite}`Fuchs1963`).
Both books attribute the theorem to Hölder (1901).
:::

:::{prf:proof}
Fix $f>1$. For $g\in G$ and $k\geq0$ let $a_k$ be the integer with
$f^{a_k}\leq g^{2^k}<f^{a_k+1}$, given by the Archimedean property, and put
$\varphi_k(g)=a_k/2^k$. Then $|\varphi_{k+1}(g)-\varphi_k(g)|\leq2^{-k}$, so
$\varphi(g)=\lim_k\varphi_k(g)$ exists, and since $G$ is abelian by
{prf:ref}`lem-archimedean-abelian`,
$|\varphi_k(gh)-\varphi_k(g)-\varphi_k(h)|\leq2^{-k}$, so $\varphi$ is a
homomorphism. If $g>1$ then $\varphi(g)>0$, so $\varphi$ is injective and
order-preserving (Theorem 2.6 and Problem 2.7 of {cite}`ClayRolfsen2016`).
:::

:::{prf:proposition} Hion's lemma
:label: prop-hion

Let $A\neq0$ and $B$ be subgroups of $(\mathbb{R},+)$ with the usual order and
$\varphi\colon A\to B$ an order-preserving homomorphism. Then there is a real
number $r\geq0$ with $\varphi(a)=ra$ for all $a\in A$, and $r>0$ if $\varphi$
is injective (Chapter IV, Proposition 2 of {cite}`Fuchs1963`). Clay and
Rolfsen state the case of order-preserving isomorphisms (Lemma 10.33 of
{cite}`ClayRolfsen2016`). Both books attribute this lemma to Hion.
:::

:::{prf:proof}
If $\varphi$ is not identically zero, it vanishes on no positive element. If
$\varphi(a_1)/\varphi(a_2)<a_1/a_2$ for some $a_1,a_2>0$, a rational $m/n$
between the two quotients gives $ma_2<na_1$ but $m\varphi(a_2)>n\varphi(a_1)$,
which is impossible; so $\varphi(a)/a$ is constant
(Chapter IV, Proposition 2 of {cite}`Fuchs1963`).
:::

:::{prf:corollary}
:label: cor-archimedean-automorphisms

The order-preserving automorphisms of an Archimedean ordered group form a
subgroup of the multiplicative group of positive real numbers
(Chapter IV, Corollary 3 of {cite}`Fuchs1963`).
:::

:::{prf:corollary}
:label: cor-continuous-ordered-group

An ordered group $G\neq\{1\}$ that is *continuous*, in the sense that
every Dedekind cut is determined by one and only one element, is
order-isomorphic to the ordered group of real numbers
(Chapter IV, Corollary 4 of {cite}`Fuchs1963`). Fuchs attributes this to Loonstra.
The uniqueness cannot be dropped: in $\mathbb{Z}$ every cut is determined both
by the largest element of its lower part and by the least element of its upper
part.
:::
