(sec-abelian-classification)=
# Classification of countable abelian groups

Countable abelian groups are classified completely in two classical cases: the
torsion groups, by their Ulm invariants, and the torsion-free groups of rank
one, by their types. Borel reducibility explains why no comparable
classification has been found beyond these cases. Isomorphism of torsion-free
groups of finite rank is a countable Borel equivalence relation that grows
strictly more complicated with the rank, and torsion-free groups of
arbitrary rank are as complicated to classify as countable graphs.

:::{prf:example} Finitely generated abelian groups
:label: ex-fg-abelian

A finitely generated abelian group is isomorphic to a unique direct sum
$\mathbb{Z}/p_1^{r_1}\mathbb{Z}\oplus\cdots\oplus\mathbb{Z}/p_n^{r_n}\mathbb{Z}\oplus\mathbb{Z}^m$,
up to the order of the summands, with $m,n\in\mathbb{N}$, primes $p_1,\dots,p_n$,
and $r_1,\dots,r_n\geq1$. Hence isomorphism of finitely generated abelian groups
is Borel bireducible with $\mathrm{id}(\mathbb{N})$.
:::

:::{prf:theorem} Ulm's theorem
:label: thm-ulm-classification

Let $p$ be a prime and $A$ a countable abelian group. Put $p^0A=A$,
$p^{\alpha+1}A=p(p^\alpha A)$, and $p^\lambda A=\bigcap_{\alpha<\lambda}p^\alpha A$
for a limit $\lambda$. If $A$ is $p$-torsion, its $\alpha$-th *Ulm invariant*
$f_\alpha(A)\in\mathbb{N}\cup\{\infty\}$ is the dimension over $\mathbb{Z}/p\mathbb{Z}$
of $(p^\alpha A)[p]/(p^{\alpha+1}A)[p]$, where $B[p]=\{b\in B : pb=0\}$. Two
countable $p$-torsion abelian groups $G$ and $H$ are isomorphic if and only if
$f_\alpha(G)=f_\alpha(H)$ for all $\alpha<\omega_1$, and the Ulm invariants for all primes classify
the countable torsion abelian groups.
Isomorphism of countable $p$-torsion abelian groups is not smooth, while
$E_0$ is not Borel reducible to it, so the Glimm–Effros dichotomy
({prf:ref}`thm-hkl`) fails for it. Isomorphism of
countable torsion abelian groups is one of the benchmarks among the non-Borel
orbit equivalence relations of $S_\infty$.
:::

:::{prf:theorem} Torsion-free abelian groups of rank one
:label: thm-baer-rank-one

An abelian group is *torsion-free* if its only element of finite order is
$0$, and a torsion-free abelian group has *rank one* if any two of its
non-zero elements are linearly dependent; these are, up to isomorphism, the
non-trivial subgroups of $\mathbb{Q}$. For an element $g$ of such a group $G$ and
a prime $p$, the $p$-height $h_p(g)\in\mathbb{N}\cup\{\infty\}$ is the largest
$k$ with $g\in p^kG$, or $\infty$ if there is none, and
$h(g)=(h_p(g))_p$. Call two such sequences equivalent if they take the value
$\infty$ at the same primes and agree at all but finitely many primes. Two
countable torsion-free abelian groups $G$ and $G'$ of rank one are isomorphic if
and only if $h(g)$ and $h(g')$ are equivalent for some non-zero $g\in G$ and
$g'\in G'$. Consequently, isomorphism of countable
torsion-free abelian groups of rank one is Borel bireducible with $E_0$.
:::

:::{prf:definition} Torsion-free abelian groups of finite rank
:label: def-tfa-finite-rank

A torsion-free abelian group has *rank* $n$ if it has $n$ linearly
independent elements but not $n+1$. Up to isomorphism, the torsion-free abelian
groups of rank at most $n$ are the non-trivial subgroups of $\mathbb{Q}^n$. These
form a Borel subset $S(\mathbb{Q}^n)$ of $2^{\mathbb{Q}^n}$, a standard Borel space,
and $A\cong B$ if and only if $\varphi(A)=B$ for some $\varphi\in GL_n(\mathbb{Q})$;
so the isomorphism relation ${\cong_n}$ on $S(\mathbb{Q}^n)$ is a countable Borel
equivalence relation, the orbit equivalence relation of the action of
$GL_n(\mathbb{Q})$. The groups of rank exactly $n$
form a Borel subset $R(\mathbb{Q}^n)$.
:::

:::{prf:theorem} Complexity and rank
:label: thm-thomas-rank

For every $n\geq1$, ${\cong_n}<_B{\cong_{n+1}}$. In fact,
let ${\cong^*_{n+1}}$ be the restriction of ${\cong_{n+1}}$ to the *rigid*
groups, whose only automorphisms are $a\mapsto a$ and $a\mapsto-a$; then
${\cong^*_{n+1}}$ is not Borel reducible to ${\cong_n}$. In particular no ${\cong_n}$ is a universal
countable Borel equivalence relation. The proof uses Zimmer's superrigidity theory.
:::

:::{prf:remark}
:label: rem-tfa-history

For $n\geq2$, $E_0<_B{\cong_n}$, so that ${\cong_n}$ is not hyperfinite
({prf:ref}`thm-djk`); in particular ${\cong_1}<_B{\cong_2}$. A
countable Borel equivalence relation is *treeable* if it is the
connectedness relation of an acyclic Borel graph. For $n\geq2$, ${\cong_n}$
is not treeable.
The restrictions ${\cong^*_n}$ to the rigid groups
form a strictly increasing sequence under $\leq_B$.
:::

:::{prf:theorem} Local torsion-free abelian groups
:label: thm-local-tfa

An abelian group is *$p$-local*, for a prime $p$, if it is $q$-divisible for
every prime $q\neq p$, and *$S$-local*, for a set $S$ of primes, if it is
$q$-divisible for every prime $q\notin S$. Write ${\cong^p_n}$ for isomorphism of
$p$-local subgroups of $\mathbb{Q}^n$ of rank $n$.

1. If $p\neq q$ are primes, ${\cong^p_2}$ and ${\cong^q_2}$ are incomparable
   under $\leq_B$, and
   $E_0<_B{\cong^p_2}<_B{\cong_2}$, where ${\cong_2}$ is isomorphism on
   $R(\mathbb{Q}^2)$. For $n\geq3$, ${\cong^p_n}$ and ${\cong^q_n}$ are incomparable as well.
1. For $n\geq2$ and sets $S,T$ of primes, isomorphism of $S$-local
   torsion-free abelian groups of rank $n$ is Borel reducible to isomorphism of
   $T$-local torsion-free abelian groups of rank $n$ if and only if $S\subseteq T$.
:::

:::{prf:theorem} Torsion-free abelian groups and the Friedman–Stanley tower
:label: thm-hjorth-tfa-tower

Let ${\cong_{\mathrm{TFA}}}$ be isomorphism of countable torsion-free abelian
groups. Isomorphism of torsion-free abelian groups of rank at most $n$ is Borel
reducible to ${=^+}$ for every $n$, while every relation ${=^{k+}}$, $k<\omega$,
of the Friedman–Stanley tower is Borel reducible to ${\cong_{\mathrm{TFA}}}$. Since
${=^{k+}}<_B{=^{(k+1)+}}$ ({prf:ref}`thm-jump-increases`),
${\cong_{\mathrm{TFA}}}$ is not Borel reducible to any of them, and the same holds for all countable ordinals.
:::

:::{prf:theorem} Borel completeness of torsion-free abelian groups
:label: thm-paolini-shelah

The class of countable torsion-free abelian groups is Borel complete; in fact
there is a continuous map $B$ from the countable graphs with domain $\mathbb{N}$ to
the torsion-free abelian groups with domain $\mathbb{N}$ such that $H_1\cong H_2$
if and only if $B(H_1)\cong B(H_2)$.
Hence the class of countable abelian groups, which contains it, is Borel
complete as well, and isomorphism of countable torsion-free abelian groups is a
complete analytic set, in particular not Borel
({prf:ref}`thm-complete-analytic`).
:::

:::{prf:remark}
:label: rem-paolini-shelah-history

That the set of pairs of isomorphic
countable torsion-free abelian groups is $\Sigma^1_1$ complete is a necessary condition for Borel
completeness. It can also be proved without {prf:ref}`thm-paolini-shelah`.
:::

% history

Prüfer studied the countable abelian groups in which the orders of the elements are powers of
one prime in 1923 {cite:p}`Pruefer1923`. Ulm classified the countable torsion groups in 1933 by
a theory of elementary divisors for infinite matrices {cite:p}`Ulm1933`, and Zippin gave a proof
within group theory two years later {cite:p}`Zippin1935`. For torsion-free groups, Baer
introduced the types of elements in 1937, which classify the groups of rank one
{cite:p}`Baer1937`. Kurosh and Mal'cev described the groups of finite rank by matrices of
$p$-adic numbers, in papers of 1937 and 1938 ({cite}`Kurosch1937`; {cite}`Malcev1938`).

The study of these groups by Borel reducibility started from Friedman and Stanley, who
introduced it for classes of countable structures in 1989 {cite:p}`FriedmanStanley1989`. Hjorth
and Kechris conjectured that ${\cong_n}\sim_BE_\infty$ for $n\geq2$ (Conjecture 3 of
{cite}`Kechris2000Rank2`). Hjorth proved that ${\cong_2}$ is not hyperfinite, so that it lies
strictly above ${\cong_1}$ (Section 5 of {cite}`Hjorth1999`), and that ${\cong_n}$ is not
treeable for $n\geq3$, with the proof written for $n=3$ (Section 4 and Corollary 4.10 of
{cite}`Hjorth1999`); both results are also recorded by Kechris, who proved that ${\cong_2}$ is
not treeable (Theorems 4 and 5 of {cite}`Kechris2000Rank2`). Adams and Kechris showed that the
relations ${\cong^*_n}$ on the rigid groups increase strictly with $n$
{cite:p}`AdamsKechris2000`, see also Theorem 6.3 of {cite}`Hjorth1999`. With this work and
Zimmer's superrigidity theory, Thomas proved {prf:ref}`thm-thomas-rank` in 2003 and so refuted
the conjecture (Theorems 1.2 and 1.3 of {cite}`Thomas2003JAMS`); Section 1 of that paper
recounts the earlier results.

Part (1) of {prf:ref}`thm-local-tfa` is due to Hjorth and Thomas for rank two; for higher ranks
it is an earlier result of Thomas, as they recall (Section 1 of {cite}`HjorthThomas2006`). Part
(2) was proved by Thomas in 2011 {cite:p}`Thomas2011`.

For groups of arbitrary rank, Hjorth proved {prf:ref}`thm-hjorth-tfa-tower` in 2002
{cite:p}`Hjorth2002`. Downey and Montalbán showed in 2008 that isomorphism of torsion-free
abelian groups is a complete analytic set (Theorem 1.1 of {cite}`DowneyMontalban2008`). Gao's
book of 2009 still lists as open whether the countable abelian groups, and the torsion-free ones
of infinite rank, are Borel complete (Section 13.4 of {cite}`Gao2009`). Paolini and Shelah
answered both questions affirmatively in 2024 {cite:p}`PaoliniShelah2024`; by their account the
problem had been open since the paper of Friedman and Stanley, and Laskowski and Ulrich found
another proof (Section 1 of {cite}`PaoliniShelah2024`).

The text follows the book of Gao {cite:p}`Gao2009`, and for the groups of finite rank also the
paper of Thomas {cite:p}`Thomas2003JAMS` and the book of Kechris (Section 6.5 of
{cite}`Kechris2024`).
