(sec-bohr-recurrence)=
# Bohr recurrence and topological recurrence

A set of positive integers is topologically recurrent if in every minimal system each nonempty open set meets its translate by some element of the set, and it is Bohr recurrent if this holds for the rotations of compact abelian groups. For example,
the set of the positive multiples of a fixed positive integer is topologically recurrent, and the set of the odd numbers is not even Bohr recurrent, because the rotation of a group with two elements separates the odd numbers from $0$. Every topologically recurrent set is Bohr recurrent, and whether the converse holds
is a question that has equivalent forms for graphs, for difference sets of integers, and, in one direction, for topological groups with a dense cyclic subgroup.

This page contains the following statements.

- {prf:ref}`def-syndetic-set`: syndetic sets of integers.
- {prf:ref}`def-recurrent-set`: topologically recurrent and Bohr recurrent sets.
- {prf:ref}`thm-topological-recurrence`: topological recurrence, chromatic numbers, and difference sets.
- {prf:ref}`prop-bohr-recurrence`: Bohr recurrence and simultaneous approximation.
- {prf:ref}`thm-bohr-topological-recurrence`: equivalent forms of the question whether Bohr recurrent sets are topologically recurrent.
- {prf:ref}`lem-colouring-from-rotations`: colourings of the integers from rotations of the circle.
- {prf:ref}`ex-lacunary-sets-recurrence`: lacunary sets.
- {prf:ref}`cor-sidon-sets-not-bohr-recurrent`: Sidon sets are not Bohr recurrent, and a bound for the chromatic numbers of their graphs.
- {prf:ref}`thm-monothetic-criteria`: minimal almost periodicity and extreme amenability of monothetic groups in terms of sets of integers.
- {prf:ref}`cor-glasner-katznelson`: a minimally almost periodic monothetic group that is not extremely amenable gives a Bohr recurrent set
  that is not topologically recurrent.

As in the whole area, topological groups and compact spaces are Hausdorff, and flows are nonempty. A $\mathbb{Z}$-flow is a nonempty compact space $X$ with a homeomorphism $T\colon X\to X$. For $t\in\mathbb{R}$ let $\|t\|$ be the distance from $t$ to the nearest integer. For sets $A$ and $B$ of integers, $A+B$ and $A-B$ are the sets of the sums and of the differences of
an element of $A$ and an element of $B$. Bohr neighbourhoods of $0$ in $\mathbb{Z}$ are described in {prf:ref}`ex-bohr-integers`.

## Recurrent sets of integers

:::{prf:definition} Syndetic set
:label: def-syndetic-set

A set $S\subseteq\mathbb{Z}$ is *syndetic*, or *relatively dense*, if there is a finite set $F\subseteq\mathbb{Z}$ with $S+F=\mathbb{Z}$.
:::

This means that $S$ is unbounded in both directions and that the distances between consecutive elements of $S$ are bounded.

:::{prf:definition} Recurrent sets
:label: def-recurrent-set

Let $\Lambda$ be a set of positive integers. It is *topologically recurrent* if for every minimal $\mathbb{Z}$-flow $(X,T)$ and every nonempty open set $U\subseteq X$ there is $\lambda\in\Lambda$ with $U\cap T^{-\lambda}U\neq\emptyset$. It is *Bohr recurrent* if for every compact abelian group $K$, written additively, for every $b\in K$, and for every neighbourhood $V$
of $0$ in $K$ there is $\lambda\in\Lambda$ with $\lambda b\in V$.
:::

For a set $\Lambda$ of positive integers let $\mathbb{Z}_\Lambda$ be the graph whose vertices are the integers and in which $m$ and $n$ are adjacent if $|m-n|\in\Lambda$.

:::{prf:theorem} Topological recurrence
:label: thm-topological-recurrence

Let $\Lambda$ be a set of positive integers. The following are equivalent:

- (a) $\Lambda$ is topologically recurrent;
- (b) the graph with vertex set $\mathbb{Z}$ in which $m$ and $n$ are adjacent if $|m-n|\in\Lambda$ has infinite chromatic number;
- (c) $(S-S)\cap\Lambda\neq\emptyset$ for every syndetic set $S\subseteq\mathbb{Z}$.
:::

:::{prf:proof}
We show that if one of the conditions fails, the preceding one in cyclic order fails as well.

*If (b) fails, (a) fails.* Let $c\colon\mathbb{Z}\to\{1,\dots,k\}$ be a colouring of $\mathbb{Z}_\Lambda$. Let $T$ be the homeomorphism of the compact space $\{1,\dots,k\}^{\mathbb{Z}}$ with $(T\omega)(n)=\omega(n+1)$. The set of the $\omega$ with $\omega(n)\neq\omega(n+\lambda)$ for all $n\in\mathbb{Z}$ and $\lambda\in\Lambda$ is closed, it is mapped onto itself by $T$,
and it contains $c$. So it contains a minimal $\mathbb{Z}$-flow $X$ ({prf:ref}`prop-minimal-subflow`). Choose $i$ such that the open set $U=\{\omega\in X:\omega(0)=i\}$ is not empty. If $\omega\in U\cap T^{-\lambda}U$ with $\lambda\in\Lambda$, then $\omega(0)=i=\omega(\lambda)$, which is impossible.

*If (a) fails, (c) fails.* Let $(X,T)$ be a minimal $\mathbb{Z}$-flow and $U\subseteq X$ a nonempty open set with $U\cap T^{-\lambda}U=\emptyset$ for every $\lambda\in\Lambda$. Let $x\in X$ and $S=\{n\in\mathbb{Z}:T^nx\in U\}$. By minimality the sets $T^{-j}U$ with $j\in\mathbb{Z}$ cover $X$, so $X=\bigcup_{j\in F}T^{-j}U$ with a finite set $F$. For $n\in\mathbb{Z}$ there is $j\in F$
with $T^{n+j}x\in U$, that is, $n+j\in S$. So $S$ is syndetic. If $m$ and $m+\lambda$ are in $S$ with $\lambda\in\Lambda$, then $T^mx\in U\cap T^{-\lambda}U$, which is impossible. So $(S-S)\cap\Lambda=\emptyset$.

*If (c) fails, (b) fails.* Let $S+F=\mathbb{Z}$ with a finite set $F$, and $(S-S)\cap\Lambda=\emptyset$. For $n\in\mathbb{Z}$ choose $c(n)\in F$ with $n-c(n)\in S$. If $c(n)=c(n+\lambda)=j$ with $\lambda\in\Lambda$, then $\lambda=(n+\lambda-j)-(n-j)\in S-S$, which is impossible. So $c$ is a colouring with finitely many colours.
:::

:::{prf:proposition} Bohr recurrence
:label: prop-bohr-recurrence

Let $\Lambda$ be a set of positive integers.

1. The following are equivalent: (a) $\Lambda$ is Bohr recurrent; (b) $\Lambda$ meets every Bohr neighbourhood of $0$ in $\mathbb{Z}$; (c)
   for all $k\geq1$, $\alpha_1,\dots,\alpha_k\in\mathbb{R}$, and $\varepsilon>0$ there is $\lambda\in\Lambda$ with
   $\|\lambda\alpha_i\|<\varepsilon$ for $i=1,\dots,k$.
1. If $\Lambda$ is topologically recurrent, it is Bohr recurrent.
:::

:::{prf:proof}
(i) The conditions (b) and (c) are equivalent by {prf:ref}`ex-bohr-integers`. If (a) holds, apply the definition to the point $(\alpha_1,\dots,\alpha_k)$ of the group $(\mathbb{R}/\mathbb{Z})^k$ to get (c). Suppose that (b) holds, and let $K$, $b$, and $V$ be as in the definition. The homomorphism $\mathbb{Z}\to K$, $n\mapsto nb$, is the composition of the map
$\mathbb{Z}\to b\mathbb{Z}$ to the Bohr compactification with a continuous homomorphism. So $\{n\in\mathbb{Z}:nb\in V\}$ is a Bohr neighbourhood of $0$, and it meets $\Lambda$.

(ii) Let $K$, $b$, and $V$ be as in the definition of Bohr recurrence, and let $H$ be the closure of $\{nb:n\in\mathbb{Z}\}$. The group $H$ with $Tx=x+b$ is a minimal $\mathbb{Z}$-flow, since the closure of the orbit of $x$ is $x+H=H$. Let $U$ be an open neighbourhood of $0$ in $H$ with $U-U\subseteq V$. There are $\lambda\in\Lambda$ and $x\in U$ with $x+\lambda b\in U$, and then $\lambda b\in U-U\subseteq V$.
:::

:::{prf:theorem} Equivalent forms of a question of recurrence
:label: thm-bohr-topological-recurrence

The following are equivalent:

- (a) every Bohr recurrent set of positive integers is topologically recurrent;
- (b) for every syndetic set $S\subseteq\mathbb{Z}$ the set $S-S$ is a Bohr neighbourhood of $0$ in $\mathbb{Z}$;
- (c) if $\Lambda$ is a set of positive integers and the graph with vertex set $\mathbb{Z}$ in which $m$ and $n$ are adjacent if $|m-n|\in\Lambda$ has a finite chromatic number, then there are $k\geq1$, $\alpha_1,\dots,\alpha_k\in\mathbb{R}$, and $\varepsilon>0$ such that every $\lambda\in\Lambda$ satisfies
  $\|\lambda\alpha_i\|\geq\varepsilon$ for some $i$.
:::

:::{prf:proof}
The conditions (a) and (c) are equivalent by {prf:ref}`thm-topological-recurrence` and {prf:ref}`prop-bohr-recurrence`(i).

Suppose that (b) holds. Let $\Lambda$ be Bohr recurrent and $S$ syndetic. Then $\Lambda$ meets the Bohr neighbourhood $S-S$ of $0$, by {prf:ref}`prop-bohr-recurrence`(i). So $\Lambda$ is topologically recurrent by {prf:ref}`thm-topological-recurrence`.

Suppose that (b) fails for the syndetic set $S$, and let $\Lambda$ be the set of the positive integers that are not in $S-S$. Let $B$ be the set of the $n\in\mathbb{Z}$ with $\|n\alpha_i\|<\varepsilon$ for $i=1,\dots,k$, where $\alpha_1,\dots,\alpha_k\in\mathbb{R}$ and $\varepsilon>0$. Since $S-S$ is not a Bohr neighbourhood of $0$, there is $n\in B$ that is not in $S-S$. Then
$n\neq0$, and $|n|$ is in $B$ and not in $S-S$, since $B=-B$ and $S-S=-(S-S)$. So $|n|\in B\cap\Lambda$. Hence $\Lambda$ is Bohr recurrent. But $(S-S)\cap\Lambda=\emptyset$, so $\Lambda$ is not topologically recurrent by {prf:ref}`thm-topological-recurrence`. So (a) fails.
:::

(sec-separation-by-rotations)=
## Separation by rotations

Suppose that there are finitely many rotations of the circle and a number $\varepsilon>0$ such that, for every $\lambda\in\Lambda$,
$\lambda$ steps of at least one of the rotations move the points by at least $\varepsilon$. Then $\Lambda$ is not Bohr recurrent, by
{prf:ref}`prop-bohr-recurrence`(i). The next lemma adds a bound for the chromatic number of the graph $\mathbb{Z}_\Lambda$. We apply it to
lacunary sets, for which the rotations are found by an elementary argument, and to the Sidon sets of harmonic analysis.

:::{prf:lemma} Colourings from rotations
:label: lem-colouring-from-rotations

Let $\Lambda$ be a set of positive integers, let $d\geq1$ and $N\geq1$ be integers, and let $\alpha_1,\dots,\alpha_d$ be real numbers such
that $\max_{1\leq i\leq d}\|\lambda\alpha_i\|\geq\frac1N$ for every $\lambda\in\Lambda$, where $\|t\|$ is the distance from $t\in\mathbb{R}$
to the nearest integer. Then $\Lambda$ is neither Bohr recurrent nor topologically recurrent, and the graph with vertex set $\mathbb{Z}$ in
which $m$ and $n$ are adjacent if $|m-n|\in\Lambda$ has a chromatic number of at most $N^d$.
:::

:::{prf:proof}
Condition (c) of {prf:ref}`prop-bohr-recurrence`(i) fails for $k=d$, the numbers $\alpha_1,\dots,\alpha_d$, and $\varepsilon=\frac1N$. So
$\Lambda$ is not Bohr recurrent, and by {prf:ref}`prop-bohr-recurrence`(ii) it is not topologically recurrent.

For $n\in\mathbb{Z}$ and $1\leq i\leq d$ let $c_i(n)$ be the integer in $\{0,\dots,N-1\}$ with

$$
\frac{c_i(n)}N\leq n\alpha_i-\lfloor n\alpha_i\rfloor<\frac{c_i(n)+1}N ,
$$

and let $c(n)=(c_1(n),\dots,c_d(n))$. Suppose that $c(m)=c(n)$. Then for every $i$ the number $(m-n)\alpha_i$ differs from the integer
$\lfloor m\alpha_i\rfloor-\lfloor n\alpha_i\rfloor$ by less than $\frac1N$, so $\||m-n|\alpha_i\|=\|(m-n)\alpha_i\|<\frac1N$. By the
hypothesis $|m-n|\notin\Lambda$. So $c(m)\neq c(n)$ if $m$ and $n$ are adjacent, and $c$ is a colouring with $N^d$ colours.
:::

:::{prf:example} Lacunary sets
:label: ex-lacunary-sets-recurrence

A set $\Lambda$ of positive integers is *lacunary* if there is a real number $q>1$ such that $\lambda'\geq q\lambda$ for all
$\lambda,\lambda'\in\Lambda$ with $\lambda<\lambda'$. Let $\Lambda$ be such a set, and let $k\geq1$ be an integer with $q^k\geq3$.

1. There are $\alpha_1,\dots,\alpha_k\in\mathbb{R}$ such that $\max_{1\leq i\leq k}\|\lambda\alpha_i\|\geq\frac14$ for every
   $\lambda\in\Lambda$. So $\Lambda$ is neither Bohr recurrent nor topologically recurrent, and the graph with vertex set $\mathbb{Z}$ in
   which $m$ and $n$ are adjacent if $|m-n|\in\Lambda$ has a chromatic number of at most $4^k$.
1. The set $\Lambda$ is a Sidon set in the sense of harmonic analysis ({prf:ref}`def-sidon-set-harmonic-analysis`), where the integer $n$ is
   identified with the character $t\mapsto e^{2\pi int}$ of $\mathbb{R}/\mathbb{Z}$.
:::

:::{prf:proof}
Let $\lambda_1<\lambda_2<\cdots$ be the elements of $\Lambda$, finitely or infinitely many, and for $1\leq r\leq k$ let $\Lambda_r$ be the
set of the $\lambda_j$ for which $j-r$ is divisible by $k$. If $\lambda<\lambda'$ are elements of $\Lambda_r$, then $\lambda'\geq
q^k\lambda\geq3\lambda$.

(i) By {prf:ref}`lem-colouring-from-rotations` with $d=k$ and $N=4$ it suffices to find for every $r$ a real number $\alpha_r$ with
$\|\lambda\alpha_r\|\geq\frac14$ for all $\lambda\in\Lambda_r$. If $\Lambda_r$ is empty, let $\alpha_r=0$. Otherwise let
$\mu_1<\mu_2<\cdots$ be the elements of $\Lambda_r$. For a positive integer $\mu$, we call the intervals $[\frac{m+1/4}\mu,\frac{m+3/4}\mu]$
with $m\in\mathbb{Z}$ the middle intervals of $\mu$. They have the length $\frac1{2\mu}$, and $\|\mu x\|\geq\frac14$ for every $x$ in one of
them. Their left end points form a sequence with the distances $\frac1\mu$, so every closed interval of length at least
$\frac1\mu+\frac1{2\mu}=\frac3{2\mu}$ contains a middle interval of $\mu$. Since $\mu_{j+1}\geq3\mu_j$, a middle interval of $\mu_j$ has the
length $\frac1{2\mu_j}\geq\frac3{2\mu_{j+1}}$, and it contains a middle interval of $\mu_{j+1}$. So there are compact intervals
$I_1\supseteq I_2\supseteq\cdots$ such that $I_j$ is a middle interval of $\mu_j$ for every $j$. A point $\alpha_r$ of their intersection
has the required property.

(ii) We show that $\Lambda_r$ is quasi-independent ({prf:ref}`def-height-independent-set`). Suppose that
$\sum_{\lambda\in\Lambda_r}b_\lambda\lambda=0$ with integers $b_\lambda\in\{-1,0,1\}$, of which at least one and only finitely many are not
$0$. Let $\mu$ be the largest $\lambda\in\Lambda_r$ with $b_\lambda\neq0$. The smaller elements of $\Lambda_r$ are, in decreasing order, at
most $\frac\mu3$, $\frac\mu9$, and so on. So

$$
\mu=\Bigl|\sum_{\lambda\in\Lambda_r,\,\lambda<\mu}b_\lambda\lambda\Bigr|\leq\sum_{\lambda\in\Lambda_r,\,\lambda<\mu}\lambda
\leq\sum_{i\geq1}\frac\mu{3^i}=\frac\mu2 ,
$$

which is impossible. By {prf:ref}`prop-dissociated-sets-are-sidon`(1) the sets $\Lambda_1,\dots,\Lambda_k$ are Sidon sets, and so is their
union $\Lambda$ by {prf:ref}`cor-union-of-sidon-sets`.
:::

:::{prf:corollary} Sidon sets are not Bohr recurrent
:label: cor-sidon-sets-not-bohr-recurrent

Let $\Lambda$ be a set of positive integers that is a Sidon set in the sense of harmonic analysis
({prf:ref}`def-sidon-set-harmonic-analysis`), where the integer $n$ is identified with the character $t\mapsto e^{2\pi int}$ of
$\mathbb{R}/\mathbb{Z}$. Then $\Lambda$ is neither Bohr recurrent nor topologically recurrent. More exactly, for every real number $C\geq1$
there is an integer $d\geq1$ that depends only on $C$ and has the following properties for every set $\Lambda$ of positive integers whose
Sidon constant is at most $C$.

1. There are $\alpha_1,\dots,\alpha_d\in\mathbb{R}$, which depend on $\Lambda$, such that

   $$
     \max_{1\leq i\leq d}\|\lambda\alpha_i\|\geq\frac18\qquad\text{for every }\lambda\in\Lambda,
   $$

   where $\|t\|$ is the distance from $t\in\mathbb{R}$ to the nearest integer.
1. The graph with vertex set $\mathbb{Z}$ in which $m$ and $n$ are adjacent if $|m-n|\in\Lambda$ has a chromatic number of at most $8^d$.

This corollary rests on {prf:ref}`thm-lattice-covering-energy`, which is stated on [](#sec-characters-of-a-lattice-small-vectors) without
proof.
:::

:::{prf:proof}
Let $C\geq1$, and let $d=d(C)$ be a number as in {prf:ref}`thm-bohr-separation-sidon`(1). Let $\Lambda$ be a Sidon set of positive integers
whose Sidon constant is at most $C$. The elements of $\Lambda$ are not $0$, so by that theorem there are points $t_1,\dots,t_d$ of
$\mathbb{R}/\mathbb{Z}$ such that for every $\lambda\in\Lambda$ at least one of the points $\lambda t_i$ has a distance of at least
$\frac18$ from $0$. We choose for $\alpha_i$ a real number in the class $t_i$. This gives (i), and {prf:ref}`lem-colouring-from-rotations`
with $N=8$ gives (ii) and shows that $\Lambda$ is neither Bohr recurrent nor topologically recurrent. Every Sidon set $\Lambda$ of positive
integers is covered, because its Sidon constant is a real number $C\geq1$ ({prf:ref}`prop-sidon-constant-elementary`(1)).
:::

By {prf:ref}`ex-lacunary-sets-recurrence`(ii) the corollary applies to all lacunary sets, and item (i) of the example gives an explicit
bound for them. In general the proof of {prf:ref}`thm-bohr-separation-sidon` gives no explicit value of $d$ in terms of $C$. For the
quasi-independent sets of positive integers, which are the dissociated sets of {prf:ref}`def-dissociated-set`, one number $d$ is enough by
{prf:ref}`thm-bohr-separation-sidon`(3). So the chromatic numbers of their graphs have a common upper bound, by
{prf:ref}`lem-colouring-from-rotations`. The converse of the corollary is false. The set of the odd positive integers is not Bohr recurrent,
and it is not a Sidon set, because it contains arbitrarily long arithmetic progressions ({prf:ref}`ex-sidon-constants-of-integers`(2)).

## Monothetic groups

A topological group is *monothetic* if it has a dense cyclic subgroup. Since it is Hausdorff, it is then abelian.

:::{prf:theorem} Sets of integers and monothetic groups
:label: thm-monothetic-criteria

Let $G$ be a topological group and $g\in G$ an element that generates a dense subgroup of $G$.

1. The group $G$ is minimally almost periodic if and only if for every Bohr neighbourhood $B$ of $0$ in $\mathbb{Z}$ the set $\{g^n:n\in
   B\}$ is dense in $G$.
1. The group $G$ is extremely amenable if and only if for every syndetic set $S\subseteq\mathbb{Z}$ the set $\{g^n:n\in S-S\}$ is dense in
   $G$.
:::

:::{prf:proof}
(i) Suppose that the sets $\{g^n:n\in B\}$ are dense, and let $\chi\colon G\to\mathbb{T}$ be a continuous homomorphism, where $\mathbb{T}=\mathbb{R}/\mathbb{Z}$. For $\varepsilon>0$ the set $B=\{n:\|n\chi(g)\|<\varepsilon\}$ is a Bohr neighbourhood of $0$. So $\chi$ maps a dense set, and hence $G$, into the closed set $\{t:\|t\|\leq\varepsilon\}$. Since $\varepsilon$ is arbitrary, $\chi$ is trivial,
and $G$ is minimally almost periodic by {prf:ref}`prop-minimally-almost-periodic-criteria`(iii).

Conversely, let $G$ be minimally almost periodic. By {prf:ref}`ex-bohr-integers` it suffices to consider $B=\{n:\|n\alpha_i\|<\varepsilon\text{ for }i=1,\dots,k\}$. Let $K=\mathbb{T}^k$ and $\alpha=(\alpha_1,\dots,\alpha_k)\in K$. Let $\Gamma$ be the closure of the subgroup $\{(g^n,n\alpha):n\in\mathbb{Z}\}$ of $G\times K$. Since $K$ is compact, the projection $G\times K\to G$ maps closed sets to closed
sets, by {prf:ref}`thm-tube-lemma`. So the image of $\Gamma$ is closed. It contains the powers of $g$, so it is $G$. Let $N=\{t\in K:(e,t)\in\Gamma\}$, a closed subgroup of $K$, since $\Gamma$ is a closed subgroup of $G\times K$ ({prf:ref}`prop-closures-in-groups`). For $h\in G$ the elements $t\in K$ with $(h,t)\in\Gamma$ form a coset $\varphi(h)$ of $N$. The map $\varphi\colon G\to K/N$ is a homomorphism. It is continuous, because for a closed set $C\subseteq K/N$ with inverse image $C'$ in $K$
the set $\varphi^{-1}(C)$ is the projection of $\Gamma\cap(G\times C')$. Since $K/N$ is a compact group ({prf:ref}`prop-quotient-groups`), $\varphi$ is trivial by {prf:ref}`prop-minimally-almost-periodic-criteria`(ii). So $(h,0)\in\Gamma$ for every $h\in G$. Hence for every neighbourhood $W$ of $h$ there is $n\in\mathbb{Z}$ with $g^n\in W$ and $\|n\alpha_i\|<\varepsilon$ for all $i$.

(ii) Suppose that $G$ is not extremely amenable. Then there is a $G$-flow without fixed points, and it contains a minimal flow $X$. We have $gx\neq x$ for every $x\in X$, because the stabiliser of $x$ is a closed subgroup and is not $G$. Let $x\in X$, and let $V$ be an open neighbourhood of $x$ whose closure $\overline V$ satisfies $g\overline V\cap\overline V=\emptyset$. Let $S=\{n\in\mathbb{Z}:g^nx\in V\}$. A closed subset of $X$ that is
invariant under $g$ and $g^{-1}$ is invariant under $G$. So the sets $g^{-j}V$ with $j\in\mathbb{Z}$ cover $X$, finitely many of them cover $X$, and $S$ is syndetic. For $n\in S-S$ we have $g^n\overline V\cap\overline V\neq\emptyset$. The set of the $h\in G$ with $h\overline V\cap\overline V=\emptyset$ is open by {prf:ref}`thm-tube-lemma`, and it contains $g$. So $g$ is not in the closure of $\{g^n:n\in S-S\}$.

Conversely, let $G$ be extremely amenable and $S+F=\mathbb{Z}$ with a finite set $F$. Let $h\in G$, and let $V$ be a symmetric neighbourhood of $e$. We show that $h$ is in the closure of $\{g^n:n\in S-S\}$, and for this it suffices to find $m,n\in S$ with $h\in VVg^{m-n}$. By {prf:ref}`lem-continuous-pseudonorm` there are a continuous pseudonorm $v$ on $G$ and $\delta>0$ such that $u\in V$ if $v(u)<\delta$. The function

$$
f(x)=\max\bigl(0,\,1-\delta^{-1}\inf_{n\in S}v(xg^{-n})\bigr)
$$

on $G$ satisfies $|f(ux)-f(x)|\leq\delta^{-1}v(u)$ for $u,x\in G$. So it is right uniformly continuous. It has the value $1$ at $g^n$ for $n\in S$, and if $f(x)>0$ then $x\in Vg^n$ for some $n\in S$. For every $j\in\mathbb{Z}$ there is $k\in F$ with $j-k\in S$. So the function $\sum_{k\in F}f(g^{-k}x)$ of $x$ is at least $1$ at the powers of $g$, and hence at all points of $G$. Since $G$ is
extremely amenable, there is a fixed point $\varphi$ in the greatest ambit $S(G)$ ({prf:ref}`def-samuel`). With $f^{h'}(x)=f(h'x)$ we have $\varphi(f^{h'})=(h'\varphi)(f)=\varphi(f)$ for all $h'\in G$. So $|F|\varphi(f)=\sum_{k\in F}\varphi(f^{g^{-k}})\geq1$, and $\varphi(f)>0$. The set of the $\psi\in S(G)$ with $\psi(f)>0$ and $\psi(f^h)>0$ is open and contains $\varphi$. Since
$G$ is dense in $S(G)$, there is $x\in G$ with $f(x)>0$ and $f(hx)>0$. So $x\in Vg^n$ and $hx\in Vg^m$ with $m,n\in S$, and $h=(hx)x^{-1}\in Vg^{m-n}V^{-1}=VVg^{m-n}$, since $G$ is abelian and $V$ is symmetric.
:::

:::{prf:corollary} Monothetic groups and Bohr recurrence
:label: cor-glasner-katznelson

Suppose that there is a topological group with a dense cyclic subgroup that is minimally almost periodic and not extremely amenable. Then there is a syndetic set $S\subseteq\mathbb{Z}$ such that $S-S$ is not a Bohr neighbourhood of $0$ in $\mathbb{Z}$, and there is a Bohr recurrent set of positive integers that is not topologically recurrent.
:::

:::{prf:proof}
Let $g$ generate a dense subgroup of the group. By {prf:ref}`thm-monothetic-criteria`(ii) there is a syndetic set $S$ such that $\{g^n:n\in S-S\}$ is not dense. By part (i) of the theorem $S-S$ is not a Bohr neighbourhood of $0$. The second assertion follows from {prf:ref}`thm-bohr-topological-recurrence`.
:::

% history

Glasner constructed in 1998 an infinite monothetic Polish group that is extremely amenable, and asked whether there is a monothetic group that is minimally almost periodic and not extremely amenable {cite:p}`Glasner1998`. Pestov repeated the question in 2007 as the first in a list of open problems on the dynamics of large groups, and showed that a positive answer gives a syndetic set $S$ of integers for which $S-S$ is
not a Bohr neighbourhood of $0$, and traced the question whether such sets exist to works of Bogoliuboff, Følner, Cotlar and Ricabarra, Veech, and Ellis and Keynes (pp. 439–440 of {cite}`Pestov2007`). {prf:ref}`thm-monothetic-criteria` contains this argument, which is partly a sketch in Pestov's text, together with the converse implications. Pestov also attributes an example of an extremely amenable monothetic group to unpublished work of Furstenberg and Weiss.

There are minimally almost periodic group topologies on $\mathbb{Z}$ for which $\mathbb{Z}$ is a $k_\omega$-group. So Glasner's question has a positive answer if every abelian $k_\omega$-group acts freely on some compact space, which was the fifth of Pestov's problems (p. 440 of {cite}`Pestov2007`). But some nontrivial abelian $k_\omega$-groups are extremely amenable, by
{prf:ref}`thm-abelian-k-omega-ea`, which is from a manuscript of Codenotti, Geiß, and Lupini of December 2026 {cite:p}`CodenottiGeissLupini2026`. So this condition is not satisfied.

Katznelson studied the chromatic numbers of the graphs $\mathbb{Z}_\Lambda$ in a paper of 2001, in answer to a question of Erdős of 1987.
The question was whether the chromatic number is finite if $\Lambda$ is lacunary. {prf:ref}`ex-lacunary-sets-recurrence`(i) gives the answer
with the argument of the paper, in which several rotations are used at the same time (Theorem 1.1, p. 211, and Section 1.2, p. 212 of
{cite}`Katznelson2001`). The paper also shows that one rotation is enough for every lacunary set (Theorem 1.2, p. 212 of
{cite}`Katznelson2001`). It adds that Erdős had asked in 1975 whether a variant of this statement holds, and that de Mathan and Pollington
had answered the question independently (p. 212 of {cite}`Katznelson2001`). The paper proves that the chromatic numbers of the graphs
$\mathbb{Z}_\Lambda$ are infinite exactly for topologically recurrent sets, and asks whether Bohr recurrent sets are topologically recurrent
{cite:p}`Katznelson2001`. This is condition (a) of {prf:ref}`thm-bohr-topological-recurrence`, and condition (b) is the question of the
works that Pestov names.

In December 2026 Alweiss posted a preprint that announces a negative answer to this question, with a construction of a Bohr recurrent set whose graph has a finite chromatic number {cite:p}`Alweiss2026`. According to the provenance statement of the preprint, its text was generated by artificial intelligence and has been checked only by such systems. It has not been refereed, and no result on this page depends on it.


{prf:ref}`cor-sidon-sets-not-bohr-recurrent` is a consequence of a theorem in a preprint of Lupini of December 2026, which has not been
refereed (Theorem 3.3 of {cite}`LupiniSidon2026`). The preprint does not mention recurrence. It proves that the nonzero elements of a Sidon
set of integers are separated from $0$ by finitely many rotations, whose number is bounded in terms of the Sidon constant, and that no
integer is an accumulation point of a Sidon set for the Bohr topology (Theorem 4.4 of {cite}`LupiniSidon2026`). The older works on the Bohr
topology of Sidon sets, and the origin of the covering theorem on which the proof rests, are described on
[](#sec-bohr-separation-sidon-sets).
