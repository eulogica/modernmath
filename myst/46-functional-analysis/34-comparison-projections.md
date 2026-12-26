(sec-comparison-projections)=
# Comparison of projections in von Neumann algebras

In a von Neumann algebra, Murray–von Neumann equivalence of projections
({prf:ref}`def-mvn-equivalence`) behaves like equality of cardinality of sets: it is countably,
indeed completely, additive, it satisfies a Schröder–Bernstein theorem, and in a factor any two
projections are comparable. In a general von Neumann algebra comparability holds after cutting
by a central projection. [](#sec-hereditary-subalgebras) treats the comparison of projections in
C*-algebras, where these theorems fail.

:::{prf:definition} Factor
:label: def-factor

A von Neumann algebra $M$ is a *factor* if its centre
$Z(M)=M\cap M'$ consists of the scalar multiples of the identity. For example
$B(H)$ is a factor; $M$ is a factor if and only if $M'$ is, and if $M$ is a
factor and $p$ is a projection in $M$ or in $M'$, then $pMp$ is a factor.
Equivalently, $M$ is a factor if and only if $M$ and $M'$ together generate the von Neumann algebra $B(H)$. A von
Neumann algebra $M$ is a factor if and only if for all nonzero $x,y\in M$
there is $z\in M$ with $xzy\neq0$.
:::

:::{prf:proposition}
:label: prop-equivalence-additive

Let $M$ be a von Neumann algebra.

1. If $\{p_i\}$ and $\{q_i\}$ are families of mutually orthogonal
   projections of $M$ with $p_i\sim q_i$ for all $i$, then
   $\sum_ip_i\sim\sum_iq_i$; similarly, $p_i\precsim q_i$ for all $i$ implies
   $\sum_ip_i\precsim\sum_iq_i$. The partial isometries can be added in the
   strong operator topology.
1. If $x\in M$, its right and left support projections, the source and
   range projections $u^*u$ and $uu^*$ of the partial isometry $u$ in its polar
   decomposition $x=u|x|$, are equivalent in $M$.
1. For projections $p$, $q$ of $M$,
   $(p\vee q)-p\sim q-(p\wedge q)$: they are the source and range projections
   of $q(1-p)$.
:::

:::{prf:definition} Central support
:label: def-central-support

The *central support* (or *central carrier*) of a projection $p$ in
a von Neumann algebra $M$ is the smallest projection $z_p$ in the centre
$Z(M)$ such that $p\leq z_p$. If $M$ acts on $H$, $z_p$ is the projection onto
the closed linear span of $M(pH)$, and $1-z_p=\bigvee\{q\in M:qMp=0\}$.
:::

:::{prf:proposition}
:label: prop-central-support-equivalence

Let $p$, $q$ be projections in a von Neumann algebra $M$.

1. If $qMp\neq0$, there are nonzero projections $p'\leq p$ and $q'\leq q$
   with $p'\sim q'$; hence $p$ and $q$ have
   nonzero equivalent subprojections if and only if $z_pz_q\neq0$.
1. If $p\precsim q$, then $z_p\leq z_q$, and if $p\sim q$, then $z_p=z_q$.
1. If $x,y\in M$ and $yMx=0$, there is a central projection $z$ with $xz=x$
   and $yz=0$.
:::

:::{prf:theorem} Schröder–Bernstein theorem for projections
:label: thm-vn-schroeder-bernstein

Let $p$, $q$ be projections in a von Neumann algebra $M$. If $p\precsim q$ and
$q\precsim p$, then $p\sim q$.
:::

:::{prf:proof}

Let $p\sim q_1\leq q$ and $q\sim p_1\leq p$. The partial isometry from $q$ to
$p_1$ carries $q_1$ to a projection $p_2\leq p_1$ with $q_1\sim p_2$, so
$p\sim p_2\leq p_1\leq p$, and it suffices to show $p\sim p_1$. Let $u\in M$
with $u^*u=p$ and $uu^*=p_2$, and put $e_0=p$, $e_1=p_1$, and
$e_{n+2}=ue_nu^*$. Since $u$ maps $pH$ isometrically onto $p_2H$, the sequence
$(e_n)$ is decreasing; let $e=\bigwedge_ne_n$. Then
$$
p=e+\sum_{n\geq0}(e_n-e_{n+1}),\qquad p_1=e+\sum_{n\geq1}(e_n-e_{n+1}),
$$
and $u$ implements $e_n-e_{n+1}\sim e_{n+2}-e_{n+3}$. Pairing the terms
$e_{2k}-e_{2k+1}$ of $p$ with the terms $e_{2k+2}-e_{2k+3}$ of $p_1$, and each
other term with itself, the additivity of equivalence
({prf:ref}`prop-equivalence-additive`) gives $p\sim p_1$.
:::

:::{prf:theorem} Comparison theorem
:label: thm-comparison-theorem

Let $p$, $q$ be projections in a von Neumann algebra $M$. There is a central
projection $z$ of $M$ such that $pz\precsim qz$ and $q(1-z)\precsim p(1-z)$.
:::

:::{prf:proof}

Let $\{(p_i,q_i)\}$ be a maximal family of pairs of projections with
$p_i\leq p$, $q_i\leq q$, $p_i\sim q_i$, the $p_i$ mutually orthogonal, and
the $q_i$ mutually orthogonal. Put $p'=\sum_ip_i$, $q'=\sum_iq_i$, $r=p-p'$,
and $s=q-q'$. By maximality and
{prf:ref}`prop-central-support-equivalence`, $sMr=0$, so there is a
central projection $z$ with $rz=0$ and $sz=s$. Then
$pz=p'z\sim q'z\leq qz$ and $q(1-z)=q'(1-z)\sim p'(1-z)\leq p(1-z)$.
:::

:::{prf:corollary} Comparability in factors
:label: cor-factor-comparability

If $p$ and $q$ are projections in a factor, then $p\precsim q$ or
$q\precsim p$. Thus, in a factor, $\precsim$ is a total preorder whose associated equivalence relation is
$\sim$.
:::

:::{prf:proposition} Weakly closed ideals
:label: prop-vn-ideals

Let $M$ be a von Neumann algebra. The two-sided ideals of $M$ closed in the
weak (or $\sigma$-weak, or strong) operator topology are the ideals $Mz$ with
$z$ a central projection, and then $M\cong Mz\oplus M(1-z)$; the weakly closed
left ideals are the ideals $Mp$ with $p$ a projection of $M$. Norm-closed
ideals need not be weakly closed: $\mathcal{K}(H)$ is a norm-closed ideal of
$B(H)$.
:::

% history

Factors were introduced by Murray and von Neumann in 1936. They looked for the rings of
operators $M$ for which $M$ and $M'$ together generate $B(H)$, and proved that these are the
rings with trivial centre (Section 3.1 of {cite}`MurrayvonNeumann1936`). The reasons they gave
are the calculus of rings of operators, unitary representations of groups, and quantum
mechanics, where such a pair $M$, $M'$ corresponds to a division of a system into two parts.

The comparison of projections in a factor is in the same paper. It is modelled on Cantor's
theory of cardinal numbers. The authors prove additivity, an analogue of the equivalence theorem
of Cantor and Bernstein, and an analogue of the comparability theorem of set theory (Section 6.1
and Lemmas 6.1.3 and 6.2.3 of {cite}`MurrayvonNeumann1936`). They note that the second of these
is a case of a generalisation of the equivalence theorem due to Kuratowski and Tarski. They
compare closed subspaces instead of projections, and assume that the Hilbert space is separable.

Dixmier proved the comparison theorem in an arbitrary von Neumann algebra in 1949, without
separability, in the paper on the trace {cite:p}`Dixmier1949`. In place of central projections
it speaks of closed subspaces invariant under $M$ and $M'$. Kaplansky extended the theory in
1951 to AW*-algebras, where weak limits are not available and only suprema of projections can be
used {cite:p}`Kaplansky1951Projections`.

The text follows the books of Blackadar and Dixmier {cite:p}`Blackadar2006, Dixmier1981`.

% formalisation-note

Most of the results on this page are formalised in Tau Ceti by the Tau Ceti contributors, in the
folder `TauCeti/Analysis/VonNeumannAlgebra`. Factors are in `Factor.lean`, the ideals are in
`Ideal.lean`, and the equivalence of projections, central supports, and
{prf:ref}`thm-comparison-theorem` are in the files `Equivalence.lean`, `CentralSupport.lean`, and
`Comparison.lean` of the folder `Projection`. {prf:ref}`thm-vn-schroeder-bernstein` and the sums of
infinite families in {prf:ref}`prop-equivalence-additive` were not found in Mathlib or in Tau Ceti.
