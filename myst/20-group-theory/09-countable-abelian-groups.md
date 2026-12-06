(sec-abelian-classification)=
# Classification of countable abelian groups

Countable abelian groups are classified completely in two classical cases: the
torsion groups, by their Ulm invariants, and the torsion-free groups of rank
one, by Baer's types. Borel reducibility explains why no comparable
classification has been found beyond these cases. Isomorphism of torsion-free
groups of finite rank is a countable Borel equivalence relation that grows
strictly more complicated with the rank (Thomas), and torsion-free groups of
arbitrary rank are as complicated to classify as countable graphs (Paolini and
Shelah).

:::{prf:example} Finitely generated abelian groups
:label: ex-fg-abelian

A finitely generated abelian group is isomorphic to a unique direct sum
$\mathbb{Z}/p_1^{r_1}\mathbb{Z}\oplus\cdots\oplus\mathbb{Z}/p_n^{r_n}\mathbb{Z}\oplus\mathbb{Z}^m$,
up to the order of the summands, with $m,n\in\mathbb{N}$, primes $p_1,\dots,p_n$
and $r_1,\dots,r_n\geq1$. Hence isomorphism of finitely generated abelian groups
is Borel bireducible with $\mathrm{id}(\mathbb{N})$
(Example 15.1.2 of {cite}`Gao2009`).
:::

:::{prf:theorem} Ulm
:label: thm-ulm-classification

Let $p$ be a prime and $A$ a countable abelian group. Put $p^0A=A$,
$p^{\alpha+1}A=p(p^\alpha A)$ and $p^\lambda A=\bigcap_{\alpha<\lambda}p^\alpha A$
for a limit $\lambda$. If $A$ is $p$-torsion, its $\alpha$-th *Ulm invariant*
$f_\alpha(A)\in\mathbb{N}\cup\{\infty\}$ is the dimension over $\mathbb{Z}/p\mathbb{Z}$
of $(p^\alpha A)[p]/(p^{\alpha+1}A)[p]$, where $B[p]=\{b\in B : pb=0\}$. Two
countable $p$-torsion abelian groups $G$ and $H$ are isomorphic if and only if
$f_\alpha(G)=f_\alpha(H)$ for all $\alpha<\omega_1$
(Theorem 13.4.3 of {cite}`Gao2009`), and the Ulm invariants for all primes classify
the countable torsion abelian groups (Section 13.4 of {cite}`Gao2009`). Gao records
that isomorphism of countable $p$-torsion abelian groups is not smooth, while
$E_0$ is not Borel reducible to it, so the Glimm–Effros dichotomy
({prf:ref}`thm-hkl`) fails for it (Section 13.4 of {cite}`Gao2009`). Isomorphism of
countable torsion abelian groups is one of the benchmarks among the non-Borel
orbit equivalence relations of $S_\infty$ (Section 15.3 of {cite}`Gao2009`).
:::

:::{prf:theorem} Baer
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
$g'\in G'$ (Theorem 13.4.6 of {cite}`Gao2009`). Consequently, isomorphism of countable
torsion-free abelian groups of rank one is Borel bireducible with $E_0$
(Corollary 13.4.7 of {cite}`Gao2009`; Theorem 6.13 of {cite}`Kechris2024`).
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
$GL_n(\mathbb{Q})$ (Section 1 of {cite}`Thomas2003JAMS`). The groups of rank exactly $n$
form a Borel subset $R(\mathbb{Q}^n)$ (Notation 1.4 of {cite}`Thomas2003JAMS`).
:::

:::{prf:theorem} Thomas
:label: thm-thomas-rank

For every $n\geq1$, ${\cong_n}<_B{\cong_{n+1}}$
(Theorem 1.3 of {cite}`Thomas2003JAMS`; Theorem 6.14 of {cite}`Kechris2024`). In fact,
let ${\cong^*_{n+1}}$ be the restriction of ${\cong_{n+1}}$ to the *rigid*
groups, whose only automorphisms are $a\mapsto a$ and $a\mapsto-a$; then
${\cong^*_{n+1}}$ is not Borel reducible to ${\cong_n}$
(Theorem 1.2 of {cite}`Thomas2003JAMS`). In particular no ${\cong_n}$ is a universal
countable Borel equivalence relation, against a conjecture of Hjorth and
Kechris that ${\cong_n}\sim_BE_\infty$ for $n\geq2$
(Section 1 of {cite}`Thomas2003JAMS`; Conjecture 3 of {cite}`Kechris2000Rank2`). The proof uses Zimmer's superrigidity theory
(Section 13.4 of {cite}`Gao2009`), and makes essential use of earlier work of Adams
and Kechris (Section 1 of {cite}`HjorthThomas2006`).
:::

:::{prf:remark}
:label: rem-tfa-history

Thomas recounts the earlier results (Section 1 of {cite}`Thomas2003JAMS`). Hjorth
proved $E_0<_B{\cong_n}$ for $n\geq2$, so that ${\cong_n}$ is not hyperfinite
({prf:ref}`thm-djk`), and ${\cong_1}<_B{\cong_2}$: he showed that ${\cong_2}$ is
not hyperfinite (Section 5 of {cite}`Hjorth1999`; Theorem 4 of {cite}`Kechris2000Rank2`);
see also (Section 6.5 of {cite}`Kechris2024`) and Section 1 of {cite}`HjorthThomas2006`. A
countable Borel equivalence relation is *treeable* if it is the
connectedness relation of an acyclic Borel graph. Hjorth proved that ${\cong_n}$
is not treeable for $n\geq3$, writing the proof for $n=3$
(Section 4 and Corollary 4.10 of {cite}`Hjorth1999`; Theorem 4 of {cite}`Kechris2000Rank2`),
and Kechris that ${\cong_2}$ is not treeable (Theorem 5 of {cite}`Kechris2000Rank2`).
Adams and Kechris proved that the restrictions ${\cong^*_n}$ to the rigid groups
form a strictly increasing sequence under $\leq_B$ (Theorem 6.3 of {cite}`Hjorth1999`; Section 1 of {cite}`Kechris2000Rank2`).
:::

:::{prf:theorem} Hjorth–Thomas, Thomas
:label: thm-local-tfa

An abelian group is *$p$-local*, for a prime $p$, if it is $q$-divisible for
every prime $q\neq p$, and *$S$-local*, for a set $S$ of primes, if it is
$q$-divisible for every prime $q\notin S$. Write ${\cong^p_n}$ for isomorphism of
$p$-local subgroups of $\mathbb{Q}^n$ of rank $n$.

1. If $p\neq q$ are primes, ${\cong^p_2}$ and ${\cong^q_2}$ are incomparable
   under $\leq_B$ (Theorem 1.1 of {cite}`HjorthThomas2006`), and
   $E_0<_B{\cong^p_2}<_B{\cong_2}$, where ${\cong_2}$ is isomorphism on
   $R(\mathbb{Q}^2)$ (Corollary 1.2 of {cite}`HjorthThomas2006`). For $n\geq3$ the
   incomparability of ${\cong^p_n}$ and ${\cong^q_n}$ is due to Thomas
   (Section 1 of {cite}`HjorthThomas2006`).
1. For $n\geq2$ and sets $S,T$ of primes, isomorphism of $S$-local
   torsion-free abelian groups of rank $n$ is Borel reducible to isomorphism of
   $T$-local torsion-free abelian groups of rank $n$ if and only if $S\subseteq T$
   (Theorem 1.1 of {cite}`Thomas2011`).
:::

:::{prf:theorem} Hjorth
:label: thm-hjorth-tfa-tower

Let ${\cong_{\mathrm{TFA}}}$ be isomorphism of countable torsion-free abelian
groups. Isomorphism of torsion-free abelian groups of rank at most $n$ is Borel
reducible to ${=^+}$ for every $n$, while every relation ${=^{k+}}$, $k<\omega$,
of the Friedman–Stanley tower is Borel reducible to ${\cong_{\mathrm{TFA}}}$
(Section 4 of {cite}`Hjorth2002`; Section 13.4 of {cite}`Gao2009`). Since
${=^{k+}}<_B{=^{(k+1)+}}$ ({prf:ref}`thm-jump-increases`),
${\cong_{\mathrm{TFA}}}$ is not Borel reducible to any of them, and Hjorth adds
that the same holds for all countable ordinals (Section 4 of {cite}`Hjorth2002`).
:::

:::{prf:theorem} Paolini–Shelah
:label: thm-paolini-shelah

The class of countable torsion-free abelian groups is Borel complete; in fact
there is a continuous map $B$ from the countable graphs with domain $\mathbb{N}$ to
the torsion-free abelian groups with domain $\mathbb{N}$ such that $H_1\cong H_2$
if and only if $B(H_1)\cong B(H_2)$ (Main Theorem of {cite}`PaoliniShelah2024`).
Hence the class of countable abelian groups, which contains it, is Borel
complete as well, and isomorphism of countable torsion-free abelian groups is a
complete analytic set, in particular not Borel
({prf:ref}`thm-complete-analytic`).
:::

:::{prf:remark}
:label: rem-paolini-shelah-history

Paolini and Shelah solved a problem open since the work of Friedman and Stanley
in 1989 (abstract of {cite}`PaoliniShelah2024`); Gao records as open whether the
countable abelian groups, and whether the countable torsion-free abelian groups
of infinite rank, form Borel complete classes (Section 13.4 of {cite}`Gao2009`).
Earlier, Downey and Montalbán had shown that the set of pairs of isomorphic
countable torsion-free abelian groups is $\Sigma^1_1$ complete
(Theorem 1.1 of {cite}`DowneyMontalban2008`), a necessary condition for Borel
completeness (Section 1 of {cite}`PaoliniShelah2024`). Paolini and Shelah report that
Laskowski and Ulrich found another proof of their Main Theorem
(Section 1 of {cite}`PaoliniShelah2024`).
:::
