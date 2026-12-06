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
$\equiv_T$ is $\boldsymbol{\Sigma}^0_3$ (Section 4.2 of {cite}`JacksonKechrisLouveau2002`).
For a Polish space $X$, two points $x,y\in X^{\mathbb{N}}$ are *recursively
isomorphic*, $x\equiv^r_Xy$, if $x\circ\pi=y$ for some recursive permutation $\pi$
of $\mathbb{N}$ (Section 4.2 of {cite}`JacksonKechrisLouveau2002`); recursive
isomorphism of countable structures with universe $\mathbb{N}$ is defined in the
same way (Section 11.2.1 of {cite}`Kechris2024`).
:::

:::{prf:theorem}
:label: thm-turing-not-hyperfinite

Turing equivalence is not hyperfinite, by a theorem of Slaman and Steel
(Section 1 of {cite}`JacksonKechrisLouveau2002`). They proved, assuming that all sets
of reals are Lebesgue measurable, that no equivalence relation on
$2^{\mathbb{N}}$ containing recursive isomorphism $\equiv^r_2$, in particular not
$\equiv_T$, is the union of countably many equivalence relations with finite
classes (Section 3, Theorem 4 and its Corollary of {cite}`SlamanSteel1988`). It is neither amenable, by a theorem
of Kechris, nor treeable (Section 4.2 of {cite}`JacksonKechrisLouveau2002`): the orbit
equivalence relation of the shift action of $F_2$ on $2^{F_2}$ is Borel isomorphic
to a subequivalence relation of $\equiv_T$, and this rules out treeability; the
same holds for $\equiv_A$ (Section 3.7 of {cite}`JacksonKechrisLouveau2002`).
:::

:::{prf:remark} Is Turing equivalence universal?
:label: rem-turing-universal

Whether $\equiv_T$ is a universal countable Borel equivalence relation is open
(Problem 4.5 of {cite}`JacksonKechrisLouveau2002`; Problem 11.5 of {cite}`Kechris2024`).
*Martin's conjecture* states that for every Borel homomorphism $f$ from
$\equiv_T$ to $\equiv_T$, either $f$ is constant up to $\equiv_T$ on a cone, that
is, on $\{y : y\geq_Tx\}$ for some $x$, or $y\leq_Tf(y)$ for all $y$ in a cone
(Section 7.5 of {cite}`Kechris2024`). Martin's conjecture implies that $\equiv_T$ is
not universal; it even implies that $\equiv_T$ is not Borel bireducible with the
direct sum of two copies of $\equiv_T$ (Section 11.2.1 of {cite}`Kechris2024`). Lutz
and Siskind showed that Turing reducibility $\leq_T$ is not a universal countable
Borel quasi-order (Section 11.2.7 of {cite}`Kechris2024`).
:::

:::{prf:theorem}
:label: thm-computability-universal

The following countable Borel equivalence relations are universal.

1. Arithmetical equivalence $\equiv_A$, by a theorem of Slaman and Steel
   (Theorem 4.6 of {cite}`JacksonKechrisLouveau2002`; Theorem 11.4 of {cite}`Kechris2024`).
1. Polynomial-time Turing equivalence, by a theorem of Marks
   (Theorem 11.8 of {cite}`Kechris2024`).
1. Recursive isomorphism $\equiv^r_X$ for $X=\mathbb{N}$ (Dougherty and Kechris),
   for $X=5=\{0,1,2,3,4\}$ (Andretta, Camerlo and Hjorth), and for $X=3$ (Marks)
   (Section 11.2.1 and Theorem 11.6 of {cite}`Kechris2024`; Theorem 4.7 of {cite}`JacksonKechrisLouveau2002`); whether recursive isomorphism of
   subsets of $\mathbb{N}$, that is $X=2$, is universal is open
   (Problem 11.7 of {cite}`Kechris2024`).
1. Recursive isomorphism of permutations of $\mathbb{N}$ and of equivalence
   relations on $\mathbb{N}$ (Andretta, Camerlo and Hjorth), and of countable trees,
   groups, Boolean algebras, fields and linear orders (Camerlo)
   (Theorem 11.9 of {cite}`Kechris2024`).
:::
