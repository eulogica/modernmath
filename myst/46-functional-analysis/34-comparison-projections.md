(sec-comparison-projections)=
# Comparison of projections in von Neumann algebras

In a von Neumann algebra, Murray–von Neumann equivalence of projections
({prf:ref}`def-mvn-equivalence`) behaves like equality of cardinality
of sets: it is countably, indeed completely, additive, it satisfies a
Schröder–Bernstein theorem, and in a factor any two projections are
comparable. Murray and von Neumann proved these facts for factors, comparing
them with the equivalence and comparability theorems of set theory
(Section 6.1 and Lemmas 6.1.3 and 6.2.3 of {cite}`MurrayvonNeumann1936`); in a
general von Neumann algebra comparability holds after cutting by a central
projection. [](#sec-hereditary-subalgebras) treats the comparison of
projections in C*-algebras, where these theorems fail.

:::{prf:definition} Factor
:label: def-factor

A von Neumann algebra $M$ is a *factor* if its centre
$Z(M)=M\cap M'$ consists of the scalar multiples of the identity. For example
$B(H)$ is a factor; $M$ is a factor if and only if $M'$ is, and if $M$ is a
factor and $p$ is a projection in $M$ or in $M'$, then $pMp$ is a factor
(I.9.1.5 of {cite}`Blackadar2006`). Murray and von Neumann introduced factors as
the rings $M$ for which $M$ and $M'$ together generate $B(H)$, equivalently
whose centre is trivial (Section 3.1 of {cite}`MurrayvonNeumann1936`). A von
Neumann algebra $M$ is a factor if and only if for all nonzero $x,y\in M$
there is $z\in M$ with $xzy\neq0$ (I.1.4, Proposition 7, Corollary 3 of {cite}`Dixmier1981`).
:::

:::{prf:proposition}
:label: prop-equivalence-additive

Let $M$ be a von Neumann algebra.

1. If $\{p_i\}$ and $\{q_i\}$ are families of mutually orthogonal
   projections of $M$ with $p_i\sim q_i$ for all $i$, then
   $\sum_ip_i\sim\sum_iq_i$; similarly, $p_i\precsim q_i$ for all $i$ implies
   $\sum_ip_i\precsim\sum_iq_i$. The partial isometries can be added in the
   strong operator topology (III.1.1.2 of {cite}`Blackadar2006`; III.1.1 of {cite}`Dixmier1981`).
1. If $x\in M$, its right and left support projections, the source and
   range projections $u^*u$ and $uu^*$ of the partial isometry $u$ in its polar
   decomposition $x=u|x|$, are equivalent in $M$ (III.1.1.2 of {cite}`Blackadar2006`; III.1.1, Proposition 2 of {cite}`Dixmier1981`).
1. For projections $p$, $q$ of $M$,
   $(p\vee q)-p\sim q-(p\wedge q)$: they are the source and range projections
   of $q(1-p)$ (III.1.1.3 of {cite}`Blackadar2006`; III.1.1, Proposition 2, Corollary 1 of {cite}`Dixmier1981`).
:::

:::{prf:definition} Central support
:label: def-central-support

The *central support* (or *central carrier*) of a projection $p$ in
a von Neumann algebra $M$ is the smallest projection $z_p$ in the centre
$Z(M)$ such that $p\leq z_p$. If $M$ acts on $H$, $z_p$ is the projection onto
the closed linear span of $M(pH)$ (I.1.4, Proposition 7, Corollary 1 of {cite}`Dixmier1981`), and $1-z_p=\bigvee\{q\in M:qMp=0\}$
(III.1.1.5 of {cite}`Blackadar2006`).
:::

:::{prf:proposition}
:label: prop-central-support-equivalence

Let $p$, $q$ be projections in a von Neumann algebra $M$.

1. If $qMp\neq0$, there are nonzero projections $p'\leq p$ and $q'\leq q$
   with $p'\sim q'$ (III.1.1.4 of {cite}`Blackadar2006`); hence $p$ and $q$ have
   nonzero equivalent subprojections if and only if $z_pz_q\neq0$
  (III.1.1.5 of {cite}`Blackadar2006`; III.1.2, Lemma 1 of {cite}`Dixmier1981`).
1. If $p\precsim q$, then $z_p\leq z_q$, and if $p\sim q$, then $z_p=z_q$
  (III.1.1 of {cite}`Dixmier1981`).
1. If $x,y\in M$ and $yMx=0$, there is a central projection $z$ with $xz=x$
   and $yz=0$ (III.1.1.7 of {cite}`Blackadar2006`).
:::

:::{prf:theorem} Schröder–Bernstein for projections
:label: thm-vn-schroeder-bernstein

Let $p$, $q$ be projections in a von Neumann algebra $M$. If $p\precsim q$ and
$q\precsim p$, then $p\sim q$ (III.1.1.9 of {cite}`Blackadar2006`; III.1.1, Proposition 1 of {cite}`Dixmier1981`). Murray and von Neumann proved it
for factors, as an analogue of the Cantor–Bernstein theorem
(Lemma 6.1.3 of {cite}`MurrayvonNeumann1936`).
:::

:::{prf:proof}

Let $p\sim q_1\leq q$ and $q\sim p_1\leq p$. The partial isometry from $q$ to
$p_1$ carries $q_1$ to a projection $p_2\leq p_1$ with $q_1\sim p_2$, so
$p\sim p_2\leq p_1\leq p$, and it suffices to show $p\sim p_1$. Let $u\in M$
with $u^*u=p$ and $uu^*=p_2$, and put $e_0=p$, $e_1=p_1$ and
$e_{n+2}=ue_nu^*$. Since $u$ maps $pH$ isometrically onto $p_2H$, the sequence
$(e_n)$ is decreasing; let $e=\bigwedge_ne_n$. Then
$$
p=e+\sum_{n\geq0}(e_n-e_{n+1}),\qquad p_1=e+\sum_{n\geq1}(e_n-e_{n+1}),
$$
and $u$ implements $e_n-e_{n+1}\sim e_{n+2}-e_{n+3}$. Pairing the terms
$e_{2k}-e_{2k+1}$ of $p$ with the terms $e_{2k+2}-e_{2k+3}$ of $p_1$, and each
other term with itself, the additivity of equivalence
({prf:ref}`prop-equivalence-additive`) gives $p\sim p_1$
(proof of III.1.1, Proposition 1 of {cite}`Dixmier1981`).
:::

:::{prf:theorem} Comparison theorem
:label: thm-comparison-theorem

Let $p$, $q$ be projections in a von Neumann algebra $M$. There is a central
projection $z$ of $M$ such that $pz\precsim qz$ and $q(1-z)\precsim p(1-z)$
(III.1.1.10 of {cite}`Blackadar2006`; III.1.2, Theorem 1 of {cite}`Dixmier1981`).
:::

:::{prf:proof}

Let $\{(p_i,q_i)\}$ be a maximal family of pairs of projections with
$p_i\leq p$, $q_i\leq q$, $p_i\sim q_i$, the $p_i$ mutually orthogonal and
the $q_i$ mutually orthogonal. Put $p'=\sum_ip_i$, $q'=\sum_iq_i$, $r=p-p'$
and $s=q-q'$. By maximality and
{prf:ref}`prop-central-support-equivalence`, $sMr=0$, so there is a
central projection $z$ with $rz=0$ and $sz=s$. Then
$pz=p'z\sim q'z\leq qz$ and $q(1-z)=q'(1-z)\sim p'(1-z)\leq p(1-z)$
(proof of III.1.1.10 of {cite}`Blackadar2006`).
:::

:::{prf:corollary} Comparability in factors
:label: cor-factor-comparability

If $p$ and $q$ are projections in a factor, then $p\precsim q$ or
$q\precsim p$ (III.1.1.11 of {cite}`Blackadar2006`; III.1.2, Theorem 1, Corollary 1 of {cite}`Dixmier1981`). For factors, Murray and von Neumann proved
that $\precsim$ is a total preorder whose associated equivalence relation is
$\sim$ (Lemma 6.2.3 and Theorem VI of {cite}`MurrayvonNeumann1936`).
:::

:::{prf:proposition} Weakly closed ideals
:label: prop-vn-ideals

Let $M$ be a von Neumann algebra. The two-sided ideals of $M$ closed in the
weak (or $\sigma$-weak, or strong) operator topology are the ideals $Mz$ with
$z$ a central projection, and then $M\cong Mz\oplus M(1-z)$; the weakly closed
left ideals are the ideals $Mp$ with $p$ a projection of $M$. Norm-closed
ideals need not be weakly closed: $\mathcal{K}(H)$ is a norm-closed ideal of
$B(H)$ (III.1.1.13 of {cite}`Blackadar2006`).
:::
