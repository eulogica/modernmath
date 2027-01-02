(sec-computability-relations)=
# Turing equivalence and computability

The reducibilities of computability theory give countable Borel equivalence
relations on $2^{\mathbb{N}}$. Turing equivalence is not hyperfinite, and whether it
is universal is a central open problem, related to Martin's conjecture on Turing
degrees. Several coarser and finer notions are known to be universal:
arithmetical equivalence, polynomial-time Turing equivalence, and recursive
isomorphism.

:::{prf:definition} Turing and arithmetical equivalence
:label: def-turing-equivalence

For $x,y\in2^{\mathbb{N}}$, $x\equiv_Ty$ if $x$ is recursive in $y$ and $y$ is
recursive in $x$, and $x\equiv_Ay$ if $x$ is arithmetical in $y$ and $y$ is
arithmetical in $x$. These are countable Borel equivalence relations;
$\equiv_T$ is $\boldsymbol{\Sigma}^0_3$.
For a Polish space $X$, two points $x,y\in X^{\mathbb{N}}$ are *recursively
isomorphic*, $x\equiv^r_Xy$, if $x\circ\pi=y$ for some recursive permutation $\pi$
of $\mathbb{N}$; recursive
isomorphism of countable structures with universe $\mathbb{N}$ is defined in the
same way.
:::

:::{prf:theorem}
:label: thm-turing-not-hyperfinite

Turing equivalence is not hyperfinite. More generally, if all sets
of reals are Lebesgue measurable, then no equivalence relation on
$2^{\mathbb{N}}$ containing recursive isomorphism $\equiv^r_2$, in particular not
$\equiv_T$, is the union of an increasing sequence of equivalence relations with finite
classes. Turing equivalence is neither amenable nor treeable: the orbit
equivalence relation of the shift action of $F_2$ on $2^{F_2}$ is Borel isomorphic
to a subequivalence relation of $\equiv_T$, and this rules out treeability; the
same holds for $\equiv_A$.
:::

:::{prf:remark} Is Turing equivalence universal?
:label: rem-turing-universal

Whether $\equiv_T$ is a universal countable Borel equivalence relation is open.
*Martin's conjecture* states that for every Borel homomorphism $f$ from
$\equiv_T$ to $\equiv_T$, either $f$ is constant up to $\equiv_T$ on a cone, that
is, on $\{y : y\geq_Tx\}$ for some $x$, or $y\leq_Tf(y)$ for all $y$ in a cone. Martin's conjecture implies that $\equiv_T$ is
not universal; it even implies that $\equiv_T$ is not Borel bireducible with the
direct sum of two copies of $\equiv_T$. Turing reducibility $\leq_T$ is not a universal countable
Borel quasi-order.
:::

:::{prf:theorem}
:label: thm-computability-universal

The following countable Borel equivalence relations are universal.

1. Arithmetical equivalence $\equiv_A$.
1. Polynomial-time Turing equivalence.
1. Recursive isomorphism $\equiv^r_X$ for $X=\mathbb{N}$,
   for $X=5=\{0,1,2,3,4\}$, and for $X=3$; whether recursive isomorphism of
   subsets of $\mathbb{N}$, that is $X=2$, is universal is open.
1. Recursive isomorphism of permutations of $\mathbb{N}$ and of equivalence
   relations on $\mathbb{N}$, and of countable trees,
   groups, Boolean algebras, fields, and linear orders.
:::

% history

Turing reducibility and its degrees come from papers of Turing (Section 4, pp. 172–173 of
{cite}`Turing1939`) and Post (p. 289 of {cite}`Post1944`); Kleene and Post studied the partial
order of all degrees in 1954 {cite:p}`KleenePost1954`. Recursive isomorphism of sets of natural
numbers is in Post's paper of 1944 (p. 292 of {cite}`Post1944`), and in Myhill's paper of 1955 on
creative sets {cite:p}`Myhill1955`. The link of the degrees with countable Borel equivalence
relations was made by way of Martin's conjecture, a statement on the functions on degrees that was
printed in a list of problems in 1978 and grew out of a question of Sacks on Post's problem
(Section 1 of {cite}`MarksSlamanSteel2016`). Work on it led Slaman and Steel, in 1988, to the
theorem that Turing equivalence is not hyperfinite (Section 3, Theorem 4, and its Corollary of
{cite}`SlamanSteel1988`). Kechris brought the methods of amenability to a question of theirs on
linear orders of the degrees in 1991, and proved there that Turing equivalence is not amenable
(Theorem 4.2 of {cite}`Kechris1991`).

The question which of the equivalence relations of computability theory are universal was surveyed
by Dougherty and Kechris in 2000 {cite:p}`DoughertyKechris2000`, and by Jackson, Kechris, and
Louveau in 2002 (Sections 3.7 and 4.2 of {cite}`JacksonKechrisLouveau2002`), who state the problem
for Turing equivalence. Kechris asked whether it is universal, and Dougherty and Kechris stated in
2000 the conjecture that it is, which contradicts Martin's conjecture (pp. 85–86 of
{cite}`DoughertyKechris2000`). The universality of arithmetical equivalence is an older theorem of
Slaman and Steel; its proof was published in 2016, in a joint paper with Marks
{cite:p}`MarksSlamanSteel2016`. For recursive isomorphism, Dougherty and Kechris proved
universality on sequences of natural numbers, Andretta, Camerlo, and Hjorth reduced the number of
values to five in 2001 {cite:p}`AndrettaCamerloHjorth2001`, and Marks to three in 2017 (Theorem
1.6 of {cite}`Marks2017`); the proof omits a case, which the errata on the web page of the author
supply. Marks conjectures that with two values it is not universal, and shows that no measure can
detect this (Theorem 1.7 and Conjecture 1.2 of {cite}`Marks2017`). The case of permutations and
equivalence relations is in the paper of Andretta, Camerlo, and Hjorth (Proposition 3.8 of
{cite}`AndrettaCamerloHjorth2001`). Kechris credits that of trees, groups, Boolean algebras,
fields, and linear orders to Camerlo ({cite}`Camerlo2002`; see Theorem 11.9, p. 112 of
{cite}`Kechris2024`), and that of polynomial-time Turing equivalence to Marks (Theorem 1.1 of
{cite}`Marks2018`). In 2025 Lutz and Siskind proved a part of Martin's conjecture for
order-preserving functions, and deduced that Turing reducibility is not universal among the
countable Borel quasi-orders (Section 4.4 of {cite}`LutzSiskind2025`).

The text follows the paper of Jackson, Kechris, and Louveau {cite:p}`JacksonKechrisLouveau2002`
and Kechris's book, where the state of these problems is described (Sections 7.5, 11.2.1, and
11.2.7 of {cite}`Kechris2024`).