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
positive elements $g,h\in G$ there is $n>0$ with $h<g^n$. The usual orders of $\mathbb{Q}$ and
$\mathbb{R}$ are Archimedean.
:::

:::{prf:example}
:label: ex-archimedean-z2

The orders of $\mathbb{Z}^2$ given by a vector of irrational slope
({prf:ref}`ex-orders-z2`) are Archimedean; the lexicographic order is not.
:::

:::{prf:lemma}
:label: lem-halving

If a bi-ordered group has no least positive element, then for every $p>1$
there is $q>1$ with $q^2<p$.
:::

:::{prf:proof}
Choose $p>r>s>1$. If $(rs^{-1})^2\geq r$, then $s^{-1}rs^{-1}\geq1$, so
$r\geq s^2$ and $q=s$ will do; otherwise $q=rs^{-1}$ will do.
:::

:::{prf:lemma}
:label: lem-archimedean-abelian

Every Archimedean bi-ordered group is abelian.
:::

:::{prf:proof}
If the positive cone has a least element $p$, then every $g$ lies between
consecutive powers $p^n\leq g<p^{n+1}$, so $1\leq p^{-n}g<p$ forces $g=p^n$ and
$G=\langle p\rangle$. Otherwise suppose that $g$, $h$, and
$ghg^{-1}h^{-1}$ are positive, choose $x>1$ with $x^2<ghg^{-1}h^{-1}$ by
{prf:ref}`lem-halving`, and integers with $x^m\leq g<x^{m+1}$ and
$x^n\leq h<x^{n+1}$; multiplying the inequalities gives
$ghg^{-1}h^{-1}<x^2$, a contradiction.
:::

:::{prf:theorem} Hölder's theorem
:label: thm-holder

A bi-ordered group is Archimedean if and only if it is isomorphic to a
subgroup of the additive group of real numbers by an isomorphism that carries
its order to the usual order of $\mathbb{R}$.
:::

:::{prf:proof}
Fix $f>1$. For $g\in G$ and $k\geq0$ let $a_k$ be the integer with
$f^{a_k}\leq g^{2^k}<f^{a_k+1}$, given by the Archimedean property, and put
$\varphi_k(g)=a_k/2^k$. Then $|\varphi_{k+1}(g)-\varphi_k(g)|\leq2^{-k}$, so
$\varphi(g)=\lim_k\varphi_k(g)$ exists, and since $G$ is abelian by
{prf:ref}`lem-archimedean-abelian`,
$|\varphi_k(gh)-\varphi_k(g)-\varphi_k(h)|\leq2^{-k}$, so $\varphi$ is a
homomorphism. If $g>1$ then $\varphi(g)>0$, so $\varphi$ is injective and
order-preserving.
:::

:::{prf:proposition} Hion's lemma
:label: prop-hion

Let $A\neq0$ and $B$ be subgroups of $(\mathbb{R},+)$ with the usual order and
$\varphi\colon A\to B$ an order-preserving homomorphism. Then there is a real
number $r\geq0$ with $\varphi(a)=ra$ for all $a\in A$, and $r>0$ if $\varphi$
is injective.
:::

:::{prf:proof}
If $\varphi$ is not identically zero, it vanishes on no positive element. If
$\varphi(a_1)/\varphi(a_2)<a_1/a_2$ for some $a_1,a_2>0$, a rational $m/n$
between the two quotients gives $ma_2<na_1$ but $m\varphi(a_2)>n\varphi(a_1)$,
which is impossible; so $\varphi(a)/a$ is constant.
:::

:::{prf:corollary}
:label: cor-archimedean-automorphisms

The order-preserving automorphisms of an Archimedean ordered group form a
subgroup of the multiplicative group of positive real numbers.
:::

:::{prf:corollary}
:label: cor-continuous-ordered-group

An ordered group $G\neq\{1\}$ that is *continuous*, in the sense that
every Dedekind cut is determined by one and only one element, is
order-isomorphic to the ordered group of real numbers.
The uniqueness cannot be dropped: in $\mathbb{Z}$ every cut is determined both
by the largest element of its lower part and by the least element of its upper
part.
:::

% history

In the early 1880s Stolz drew attention to an assumption, under the name of axiom of Archimedes:
some multiple of a magnitude exceeds any other magnitude of the same kind. It does not follow
from the rules for comparing, adding, and dividing magnitudes, since the orders of infinity of
functions studied by du Bois-Reymond do not satisfy it, but it does follow, according to Stolz,
when the magnitudes are also continuous {cite:p}`Stolz1883`. Ehrlich's history of the
non-Archimedean systems of magnitudes describes this work, and points out that the argument was
flawed {cite:p}`Ehrlich2006`.

In 1901 Hölder gave a list of axioms for magnitudes, one of which says that every cut is made by
a magnitude, and derived from them the Archimedean property and the commutativity of addition
{cite:p}`Hoelder1901`. {prf:ref}`thm-holder` is attributed to this paper by Fuchs (Chapter IV,
Theorem 1 of {cite}`Fuchs1963`) and by Clay and Rolfsen (Theorem 2.6 of
{cite}`ClayRolfsen2016`). Cartan proved again in 1939, with the notion of order alone, that
Archimedean ordered groups are commutative {cite:p}`Cartan1939`, and Fuchs based the proof of
the whole theorem on Cartan's. {prf:ref}`cor-continuous-ordered-group`, which has continuity as
its hypothesis, is attributed by Fuchs to Loonstra {cite:p}`Loonstra1946`. Hion's lemma
({prf:ref}`prop-hion`) comes from a paper of 1954 on Archimedean ordered rings
{cite:p}`Hion1954`.

The text follows the first section of Chapter IV of Fuchs's book {cite:p}`Fuchs1963` and Section
2.1 of the book of Clay and Rolfsen {cite:p}`ClayRolfsen2016`, from which the proof of
{prf:ref}`thm-holder` by dyadic approximations is taken. Clay and Rolfsen state Hion's lemma for
order-preserving isomorphisms (Lemma 10.33 of {cite}`ClayRolfsen2016`), Fuchs for homomorphisms,
as here (Chapter IV, Proposition 2 of {cite}`Fuchs1963`).
