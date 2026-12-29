(sec-kakutani-equivalence-and-circular-systems)=
# Kakutani equivalence of products with circular systems

A circular shift that is attached to a tree is isomorphic to its inverse if the tree has an infinite branch. This page proves the converse
in a strong form, in which isomorphism is weakened to Kakutani equivalence and both maps are multiplied by the same further map.

For example, let the further map be the shift on the two-sided sequences of tosses of a fair coin. A point of the product of the circular
shift with this map is a pair that consists of a sequence of letters and a sequence of tosses. Suppose that the circular shift and its
inverse, both multiplied by the coin tossing shift, induce isomorphic maps on two sets of positive measure. The isomorphism can use the
tosses to decide which part of the second sequence of letters belongs to a given part of the first one. But a word of the circular shift is
repeated many times without interruption, each time with other tosses, and so the influence of the tosses averages out. It turns out that
the first sequence of letters alone determines, at almost all places, a class of the words in the second one, and that this forces the tree
to have an infinite branch.

The further map is called a decoration here. All that is needed from it is that its positive powers are ergodic and that finitely many
values describe it, if the numbers of the repetitions in the circular words are chosen large enough for it.

This page contains, as its main results, the ergodicity of the products of a circular shift, or of its inverse, with a decoration
({prf:ref}`prop-products-with-decorations-are-ergodic`); the comparison of an orbit of the first product with an orbit of the second one
that a Kakutani equivalence gives ({prf:ref}`lem-matching-from-an-isomorphism-of-induced-maps`); the theorem that the tree has an infinite
branch if the two products are Kakutani equivalent ({prf:ref}`thm-branch-from-a-kakutani-equivalence`); and its consequence that for these
products, and for the circular shift and its inverse themselves, isomorphism and Kakutani equivalence are both equivalent to the existence
of an infinite branch ({prf:ref}`cor-branches-and-products-with-decorations`).

It also contains the definitions of decorations ({prf:ref}`def-admissible-decoration`), of repetitions that are adapted to a decoration
({prf:ref}`def-repetitions-adapted-to-a-decoration`), of the runs of a point ({prf:ref}`def-runs-of-a-point`), of matchings of intervals
({prf:ref}`def-matching-of-intervals`), of comparisons of orbits ({prf:ref}`def-comparison-of-orbits`), of the matching that belongs to a
comparison ({prf:ref}`def-matching-of-a-comparison`), of the windows of a word ({prf:ref}`def-windows-of-periodic-words`), of the decoder
({prf:ref}`def-decoder-of-a-comparison`), and of the slots of a subsection ({prf:ref}`def-slots-of-a-subsection`); examples of decorations
({prf:ref}`prop-examples-of-admissible-decorations`); the choice of adapted repetitions
({prf:ref}`lem-repetitions-adapted-to-a-decoration`); lemmas on the runs of a point ({prf:ref}`lem-runs-of-a-point`), on the cells of a
matching ({prf:ref}`lem-cells-of-a-matching-of-intervals`), on the matching of a comparison ({prf:ref}`lem-matching-of-a-comparison`), and
on the distance of factors of periodic words ({prf:ref}`lem-separation-of-periodic-windows`); the steps of the proof of the theorem, which
are the decoding of classes ({prf:ref}`lem-decoding-classes-from-a-matching`), the rule for the letters at matched places
({prf:ref}`lem-letters-at-matched-places`), the equality of the indices of matched patterns
({prf:ref}`lem-matched-cells-have-equal-indices`), the ratio and the parity of a comparison
({prf:ref}`lem-ratio-and-parity-of-a-comparison`), and the stabilisation of the decoded group elements
({prf:ref}`lem-stable-decoded-group-elements`); and a lemma on inverses and products of isomorphic maps
({prf:ref}`lem-inverses-and-products-of-isomorphic-maps`).

**Conventions.** Words, their length $|w|$, their concatenation, the reversal $w^R$, and the set $A^*$ of all words over $A$ are those of
{prf:ref}`def-formal-language`. Factors, ordered matchings, the numbers $m(x,y)$, and the insertion-deletion distances
$\Delta(x,y)=|x|+|y|-2m(x,y)$ and $\bar f$ are those of {prf:ref}`def-insertion-deletion-distance`. For a uniform construction sequence
$(W_n)$, $(k_n)$ and a sequence of repetitions $(\ell_n)$ ({prf:ref}`def-uniform-construction-sequence`) the numbers $q_n$ and
$L_n=k_n\ell_nq_n$, the residues $j_i=j_i^n$, the circular words $c_n(w)$, the spacers, and the packets, runs, and subsections of a circular
word are those of {prf:ref}`def-circular-operator`. The locations $\Lambda_n$ and $\Lambda_n^*$, the coordinates of a location, and the maps
$\pi_n$ and $\pi_{n,m}$ are those of {prf:ref}`def-locations-in-circular-words`. The space $Y$, the map $S$, the names $\varphi(y)$, and the
$n$-copies of a point $y\in Y$ are those of {prf:ref}`def-space-of-a-circular-system`, and $\lambda$ is the invariant measure of
{prf:ref}`thm-measure-of-a-circular-system`. The circular shift $\sigma$ and its measure $\nu=\varphi_*\lambda$ are those of
{prf:ref}`def-circular-shift`. For a tree of unbounded height and its word systems the notation is that of
{prf:ref}`def-groups-of-a-finite-tree` and {prf:ref}`def-word-system-of-a-tree`. The sets $W_n$ and the numbers $k_n$ of a word system form
a uniform construction sequence, by the properties (1), (3), and (5) in {prf:ref}`def-word-system-of-a-tree`.

If $a\leq b$ are integers, then $[a,b)$ denotes, according to the context, the interval of the real numbers $u$ with $a\leq u<b$ or the set
of the integers in it, which is called an interval of integers. The integer part $\lfloor u\rfloor$ of a real number $u$ is its *place*. A
half-open interval is an interval $[a,b)$ with real numbers $a\leq b$, and its length is $b-a$. The number of elements of a finite set $X$
is $|X|$. Finite sets carry the $\sigma$-algebra of all their subsets, topological spaces carry the $\sigma$-algebra of their Borel sets,
and products of measurable spaces carry the product $\sigma$-algebra. For measurable maps $R\colon X\to X$ and $V\colon Z\to Z$ the map
$R\times V$ takes $(x,z)$ to $(R(x),V(z))$.

(sec-decorations-and-adapted-repetitions)=
## Decorations and adapted repetitions

:::{prf:definition} Decorations
:label: def-admissible-decoration

A *decoration* consists of a probability space $(Z,\mathcal{Z},\zeta)$, a bijective map $V\colon Z\to Z$ such that $V$ and $V^{-1}$ are
measurable and preserve $\zeta$, and a measurable map $\beta\colon Z\to\Xi$ into a finite set $\Xi$.

1. The decoration is *admissible* if it has the following two properties.

   - (a) For every $q\geq1$ the map $V^q$ is ergodic for $\zeta$.
   - (b) The partition of $Z$ into the nonempty sets among the sets $\{z\in Z:\beta(z)=\xi\}$ is a two-sided generator of $V$. In other
     words, every set in $\mathcal{Z}$ is equal almost everywhere to a set in the $\sigma$-algebra that is generated by the maps $\beta\circ
     V^i$ with $i\in\mathbb{Z}$.
1. For $q\geq1$ and $z\in Z$ the *$q$-name* of $z$ is

   $$
     \beta_q(z)=\big(\beta(z),\beta(Vz),\dots,\beta(V^{q-1}z)\big)\in\Xi^q,
   $$

   and $\zeta_q=(\beta_q)_*\zeta$ is the distribution of the $q$-names, a probability measure on the finite set $\Xi^q$.
1. For integers $q,l\geq1$ and $z\in Z$ the *discrepancy* of the first $l$ successive $q$-names of $z$ is the number

   $$
     \operatorname{disc}_{q,l}(z)=\max_{0\leq a\leq b\leq l}\;\frac1{2l}\sum_{\xi\in\Xi^q}
     \Big|\big|\{i\in[a,b):\beta_q(V^{iq}z)=\xi\}\big|-(b-a)\,\zeta_q(\{\xi\})\Big| .
   $$ (eq-discrepancy-of-names)
:::

The function $\operatorname{disc}_{q,l}$ is measurable. If the numbers $x_\xi$ with $\xi\in\Xi^q$ are the differences in
{eq}`eq-discrepancy-of-names` without the absolute values, then $\sum_\xi x_\xi=(b-a)-(b-a)=0$, and so $|\sum_{\xi\in\Xi'}x_\xi|\leq
\frac12\sum_\xi|x_\xi|$ for every set $\Xi'\subseteq\Xi^q$. Hence

$$
\Big|\big|\{i\in[a,b):\beta_q(V^{iq}z)\in\Xi'\}\big|-(b-a)\,\zeta_q(\Xi')\Big|\leq l\operatorname{disc}_{q,l}(z)
$$ (eq-counts-of-names)

for all $\Xi'\subseteq\Xi^q$ and all integers $a$ and $b$ with $0\leq a\leq b\leq l$. The set $\Xi'$ and the interval $[a,b)$ can depend on
$z$. The left side is at most $b-a$, and so $0\leq\operatorname{disc}_{q,l}\leq1$, as one sees if $\Xi'$ is the set of the $\xi$ with
$x_\xi>0$, for which $\sum_{\xi\in\Xi'}x_\xi=\frac12\sum_\xi|x_\xi|$.

:::{prf:proposition} Examples of decorations
:label: prop-examples-of-admissible-decorations

1. A set with one point, with its identity map and a constant map $\beta$, is an admissible decoration. Its discrepancies are $0$.
1. Let $\kappa$ be a probability measure on a finite set $\Xi$. The two-sided Bernoulli shift $V$ on $Z=\Xi^{\mathbb{Z}}$ with the base
   $(\Xi,\kappa)$ and the map $\beta(z)=z_0$ form an admissible decoration.
1. Let $V$ be a bijective map of a measurable space $Z$ with $V$ and $V^{-1}$ measurable, let every power $V^q$ with $q\geq1$ be uniquely
   ergodic, let $\zeta$ be the invariant probability measure of $V$, and let $\beta\colon Z\to\Xi$ be a measurable map into a finite set
   whose fibres form a two-sided generator of $V$. Then $V$ and $\beta$ form an admissible decoration.
1. Let $V$ be a bijective map with $V$ and $V^{-1}$ measurable that preserves a probability measure $\zeta$ and is mixing for $\zeta$. Then
   every power $V^q$ with $q\geq1$ is ergodic for $\zeta$.
:::

:::{prf:proof}
(1) is clear from the definitions, because every set in the space has the measure $0$ or $1$, and because there is only one $q$-name.

(4) The map $V^q$ is mixing ({prf:ref}`prop-powers-of-mixing-maps`). If $R$ is mixing and $R^{-1}(B)=B$, then $\zeta(B)=\zeta(B\cap
R^{-n}(B))$ for all $n$, and this tends to $\zeta(B)^2$. So $\zeta(B)\in\{0,1\}$, and $R$ is ergodic
({prf:ref}`thm-ergodicity-and-invariant-sets`(2)).

(2) The shift $V$ is bijective, $V$ and $V^{-1}$ are measurable and preserve the product measure, and $V$ is mixing
({prf:ref}`thm-bernoulli-shifts-are-mixing`). So (4) gives property (a). Since $\beta(V^iz)=z_i$, the maps $\beta\circ V^i$ generate the
product $\sigma$-algebra.

(3) The map $V^{-1}$ preserves $\zeta$, because $\zeta(V(B))=\zeta(V^{-1}(V(B)))=\zeta(B)$ for measurable $B$. The measure $\zeta$ is
invariant under $V^q$, and so it is the only invariant probability measure of $V^q$. Hence $V^q$ is ergodic for $\zeta$
({prf:ref}`prop-unique-invariant-measure-is-ergodic`).
:::

In a circular word $c_{n+1}(w)$ every word $c_n(w_a)$ is repeated $\ell_n-1$ times in succession. If a decoration runs along with the word,
then it is cut into $\ell_n-1$ successive $q_n$-names during these repetitions. The following condition says that for most points of $Z$
these names have approximately the distribution $\zeta_{q_n}$, and that this holds also for every interval of repetitions that is not too
short.

:::{prf:definition} Adapted repetitions
:label: def-repetitions-adapted-to-a-decoration

Let a uniform construction sequence and a sequence $(\ell_n)$ of repetitions be given, let $q_n$ be the lengths of the circular words, and
let $(Z,\zeta)$, $V$, and $\beta$ form a decoration. The repetitions are *adapted* to the decoration if

$$
\int_Z\operatorname{disc}_{q_n,\,\ell_n-1}\,d\zeta\leq4^{-n}\qquad\text{for all }n\geq1 .
$$
:::

:::{prf:lemma} Choice of adapted repetitions
:label: lem-repetitions-adapted-to-a-decoration

Let $(Z,\zeta)$, $V$, and $\beta$ form a decoration such that every power $V^q$ with $q\geq1$ is ergodic.

1. For every $q\geq1$ the integrals $\int\operatorname{disc}_{q,l}\,d\zeta$ tend to $0$ for $l\to\infty$.
1. There are integers $M(q,n)\geq2$ for $q,n\geq1$, which depend only on the decoration, such that the following holds. If $(\ell_n)$ is a
   sequence of repetitions for a uniform construction sequence, and if $\ell_n\geq M(q_n,n)$ for all $n\geq1$, then $(\ell_n)$ is adapted to
   the decoration. Here $q_n$ depends on $k_0,\dots,k_{n-1}$ and $\ell_0,\dots,\ell_{n-1}$, but not on $\ell_n$.
1. Let parameters of word systems, the assignment of word systems to the trees $\mathcal{T}\in\mathrm{Tr}_\infty$, the spacers, and the
   functions $\Phi_n$ be given as in {prf:ref}`prop-choice-of-repetitions`, and let finitely many decorations be given whose positive powers
   are ergodic. Then one can assign to every $\mathcal{T}\in\mathrm{Tr}_\infty$ a sequence $(\ell_n(\mathcal{T}))_{n\geq0}$ that is adapted
   to each of these decorations and has the properties (1) and (2) of {prf:ref}`prop-choice-of-repetitions`. So it is rapid, it satisfies
   $\ell_n(\mathcal{T})\geq\Phi_n(\mathcal{T};\ell_0(\mathcal{T}),\dots,\ell_{n-1}(\mathcal{T}))$ for all $n\geq0$, and
   $\ell_n(\mathcal{T})$ depends only on the nodes $\sigma_i(\mathcal{T})$ with $i\leq n+1$.
:::

:::{prf:proof}
(1) For $\xi\in\Xi^q$, $z\in Z$, and $b\geq0$ let

$$
F_{\xi,b}(z)=\big|\{i\in[0,b):\beta_q(V^{iq}z)=\xi\}\big|-b\,\zeta_q(\{\xi\}).
$$

Since $V^q$ is ergodic, {prf:ref}`thm-birkhoff-theorem-for-ergodic-maps` gives $F_{\xi,b}(z)/b\to0$ for $b\to\infty$, for almost every $z$
and all $\xi\in\Xi^q$. For such a $z$ and $\varepsilon>0$ there is $b_0$ with $|F_{\xi,b}(z)|\leq\varepsilon b$ for all $b\geq b_0$ and
$\xi$, and $|F_{\xi,b}(z)|\leq b_0$ for $b\leq b_0$. So $\frac1l\max_{0\leq b\leq l}|F_{\xi,b}(z)|\leq\max(\varepsilon,b_0/l)$, and this
maximum tends to $0$ for $l\to\infty$. The difference in {eq}`eq-discrepancy-of-names` that belongs to $a$, $b$, and $\xi$ is $F_{\xi,b}(z)-
F_{\xi,a}(z)$. Therefore

$$
\operatorname{disc}_{q,l}(z)\leq\sum_{\xi\in\Xi^q}\frac1l\max_{0\leq b\leq l}|F_{\xi,b}(z)|\longrightarrow0\qquad(l\to\infty)
$$

for almost every $z$. Since $0\leq\operatorname{disc}_{q,l}\leq1$, the integrals tend to $0$ by {prf:ref}`thm-dominated-convergence`.

(2) Let $M(q,n)$ be the least integer $M\geq2$ with $\int\operatorname{disc}_{q,l}\,d\zeta\leq4^{-n}$ for all $l\geq M-1$. It exists by (1).
If $\ell_n\geq M(q_n,n)$, then $\ell_n-1\geq M(q_n,n)-1$, and so the inequality of {prf:ref}`def-repetitions-adapted-to-a-decoration` holds
for $n$. The last assertion follows from the recursion $q_{i+1}=k_i\ell_iq_i^2$ with $q_0=1$.

(3) Let $M_1,\dots,M_r$ be the functions of (2) for the given decorations. For $n\geq1$ the numbers $k_0,\dots,k_{n-1}$ of the word system
of $\mathcal{T}$ depend only on the nodes $\sigma_i(\mathcal{T})$ with $i\leq n$ ({prf:ref}`thm-word-systems-of-trees-exist`(2)). For
integers $\ell_0,\dots,\ell_{n-1}\geq2$ let $q_n$ be the number that they determine together with $k_0,\dots,k_{n-1}$ by the recursion, and
let

$$
\Phi_n'(\mathcal{T};\ell_0,\dots,\ell_{n-1})=\max\big(\Phi_n(\mathcal{T};\ell_0,\dots,\ell_{n-1}),\,M_1(q_n,n),\dots,M_r(q_n,n)\big).
$$

Let $\Phi_0'=\Phi_0$. The functions $\Phi_n'$ satisfy the hypothesis of {prf:ref}`prop-choice-of-repetitions`. The sequences that this
proposition gives for them have the properties (1) and (2) for the smaller functions $\Phi_n$ as well, and they are adapted to all the
decorations by (2).
:::

By (3) lower bounds for the repetitions that come from other constructions can be imposed at the same time, as long as they can be written
as functions $\Phi_n$. If only one tree and one word system are given, then (2) and the conditions {eq}`eq-rapid-repetitions` are lower
bounds for $\ell_n$ in terms of data that are known before $\ell_n$ is chosen, and so there are rapid repetitions that are adapted to any
finite number of admissible decorations.

(sec-runs-and-ergodicity-of-the-products)=
## Runs and the ergodicity of the products

A run of a circular word is a block of repetitions of one word. The following definition transfers the packets and the runs from the words
to the integers, which are the places in the name of a point $y\in Y$.

:::{prf:definition} Packets and runs of a point
:label: def-runs-of-a-point

Let a uniform construction sequence and a sequence of repetitions be given. Let $y$ be a point of the space $Y$ of
{prf:ref}`def-space-of-a-circular-system`, let $n\geq0$, and let $[b,b+q_{n+1})$ be an $(n+1)$-copy of $y$ of type $w=w_1\cdots w_{k_n}$
with $w_a\in W_n$. For $0\leq i<q_n$ and $1\leq a\leq k_n$ let $b_{i,a}=b+iL_n+(a-1)\ell_nq_n$. The interval $[b_{i,a},b_{i,a}+\ell_nq_n)$
is a *packet* of the copy, and its *letter* is $w_a$. Its *run* is the interval of integers

$$
\big[\,b_{i,a}+q_n-j_i,\;b_{i,a}+q_n-j_i+(\ell_n-1)q_n\big).
$$

The runs of the packets of the $(n+1)$-copies of $y$ are the *$n$-runs* of $y$. The *type* of an $n$-run is the letter in $W_n$ of its
packet.
:::

:::{prf:lemma} Runs of a point
:label: lem-runs-of-a-point

Let a uniform construction sequence and a sequence of repetitions be given, let $Y$ and $S$ be as in
{prf:ref}`def-space-of-a-circular-system`, and let $\lambda$ be the measure of {prf:ref}`thm-measure-of-a-circular-system`. Let $y\in Y$ and
$n\geq0$, and let $l=\ell_n-1$.

1. If $[a,a+lq_n)$ is an $n$-run of $y$ of type $v$, then the $l$ intervals $[a+iq_n,a+(i+1)q_n)$ with $0\leq i<l$ are $n$-copies of $y$ of
   type $v$.
1. An integer $i$ belongs to an $n$-run of $y$ if and only if $(S^iy)_n\neq*$. Different $n$-runs of $y$ are disjoint. Every $n$-copy of $y$
   is contained in exactly one $n$-run.
1. If $0\leq m\leq n$, then an $m$-copy of $y$ that meets an $n$-copy of $y$ is contained in it.
1. Let $B_n\subseteq Y$ be the set of the points $y$ that have an $n$-run which begins at $0$. The sets $S^k(B_n)$ with $0\leq k<lq_n$ are
   pairwise disjoint Borel sets, their union is $\{y\in Y:y_n\neq*\}$, and $lq_n\,\lambda(B_n)=\lambda(\{y\in Y:y_n\neq*\})\leq1$. A point
   $y$ belongs to $S^k(B_n)$ if and only if $y$ has an $n$-run that begins at $-k$.
:::

:::{prf:proof}
(1) Let $[b,b+q_{n+1})$ be the $(n+1)$-copy of type $w$ and $(i',a')$ the packet to which the run belongs, so that $v=w_{a'}$. For $0\leq
t<q_{n+1}$ we have $(S^{b+t}y)_{n+1}=(w,t)$ by {eq}`eq-shift-of-a-location`, and so $(S^{b+t}y)_n=\pi_n(w,t)$. Let
$t=i'L_n+(a'-1)\ell_nq_n+\tau$ with $0\leq\tau<\ell_nq_n$. By {eq}`eq-location-of-the-lower-stage` the location $\pi_n(w,t)$ is not $*$ if
and only if $b+t$ belongs to the run of the packet. In this case it is $(v,t')$ with $t'\equiv\tau+j_{i'}$ modulo $q_n$. At the place
$a+iq_n$ we have $\tau=q_n-j_{i'}+iq_n$, and so $t'=0$. Hence $(S^{a+iq_n}y)_n=(v,0)$, which means that $[a+iq_n,a+(i+1)q_n)$ is an $n$-copy
of type $v$.

(2) By (1) and {prf:ref}`lem-copies-and-names`(3) we have $(S^iy)_n\neq*$ if $i$ belongs to an $n$-run. Conversely let $(S^iy)_n\neq*$. Then
$(S^iy)_{n+1}\neq*$, because $\pi_n(*)=*$. Let $(S^iy)_{n+1}=(w,t)$. Then $(S^{i-t}y)_{n+1}=(w,0)$ by {eq}`eq-shift-of-a-location`, and so
$[i-t,i-t+q_{n+1})$ is an $(n+1)$-copy that contains $i$. As we saw in the proof of (1), the integer $i$ belongs to the run of a packet of
this copy, because $\pi_n(w,t)\neq*$. Different runs of one $(n+1)$-copy are disjoint, because they lie in different packets, and different
$(n+1)$-copies are disjoint ({prf:ref}`lem-copies-and-names`(3)). So different $n$-runs are disjoint. Finally let $I$ be an $n$-copy. Any of
its elements belongs to an $n$-run, which is a union of $n$-copies by (1). Since different $n$-copies are disjoint, $I$ is one of these.

(3) Let $i$ belong to both copies, and let $(S^iy)_n=(w,t)$ and $(S^iy)_m=(v,\delta)=\pi_{n,m}(w,t)$. By {eq}`eq-shift-of-a-location` and
the disjointness of the copies, the $n$-copy is $[i-t,i-t+q_n)$, and the $m$-copy is $[i-\delta,i-\delta+q_m)$. By
{prf:ref}`prop-counting-locations`(1) we have $0\leq t+d<q_n$ for all integers $d$ with $0\leq\delta+d<q_m$. So the $m$-copy is contained in
the $n$-copy.

(4) By the definition of the shift, $y$ has an $n$-run that begins at $-k$ if and only if $S^{-k}y$ has an $n$-run that begins at $0$, that
is, if $S^{-k}y\in B_n$. This proves the last assertion. The point $y$ belongs to the union of the sets $S^k(B_n)$ with $0\leq k<lq_n$ if
and only if $0$ belongs to an $n$-run of $y$, and this means $y_n\neq*$ by (2). The sets are disjoint, because different $n$-runs are
disjoint. Whether $y$ belongs to $B_n$ depends only on $y_{n+1}$, by the proof of (1), and so $B_n$ is a Borel set. Since $S$ preserves
$\lambda$ and is bijective with a continuous inverse, all the sets $S^k(B_n)$ are Borel sets with the measure $\lambda(B_n)$.
:::

:::{prf:proposition} Products with decorations are ergodic
:label: prop-products-with-decorations-are-ergodic

Let a uniform construction sequence and a sequence of repetitions be given that is adapted to the admissible decoration $(Z,\zeta)$, $V$,
$\beta$. Let $Y$, $S$, $\lambda$, $A$, $\sigma$, and $\nu$ be as in {prf:ref}`def-circular-shift`, and let $\varepsilon\in\{1,-1\}$. Then
the map $S^\varepsilon\times V$ of $Y\times Z$ is ergodic for $\lambda\otimes\zeta$, and the map $\sigma^\varepsilon\times V$ of
$A^{\mathbb{Z}}\times Z$ is ergodic for $\nu\otimes\zeta$.
:::

:::{prf:proof}
Let $\mu=\lambda\otimes\zeta$ and $T=S^\varepsilon\times V$. This is a bijective map, $T$ and $T^{-1}$ are measurable, and they preserve
$\mu$ ({prf:ref}`prop-rules-for-product-measures`(2)). Let $E\subseteq Y\times Z$ be a measurable set with $T^{-1}(E)=E$. We show that
$\mu(E\cap D)=\mu(E)\mu(D)$ for every measurable set $D$. For $D=E$ this gives $\mu(E)\in\{0,1\}$, and then $T$ is ergodic by
{prf:ref}`thm-ergodicity-and-invariant-sets`(2).

*Special sets.* Let $m\geq0$, $x\in\Lambda_m$, and $C=\{y\in Y:y_m=x\}$. Let $h\geq0$ and $\xi_{-h},\dots,\xi_h\in\Xi$, and let $G$ be the
set of the $z\in Z$ with $\beta(V^iz)=\xi_i$ for $|i|\leq h$. Let $f$ be the indicator function of $C\times G$. Let $n>m$, let $q=q_n$ and
$l=\ell_n-1$, and let $B_n$ be the set of {prf:ref}`lem-runs-of-a-point`(4). Let $B=B_n$ if $\varepsilon=1$ and $B=S^{lq-1}(B_n)$ if
$\varepsilon=-1$. The sets $S^{\varepsilon k}(B)$ with $0\leq k<lq$ are the sets $S^k(B_n)$ with $0\leq k<lq$ in one of the two orders. So
the set $\{y\in Y:y_n\neq*\}\times Z$ is the disjoint union of the sets $T^k(B\times Z)$ with $0\leq k<lq$. Since $T$ preserves $\mu$ and
$E$ is invariant, we obtain

$$
\mu\big(E\cap(C\times G)\cap\{y_n\neq*\}\big)=\int_{E\cap(B\times Z)}\;\sum_{0\leq k<lq}f(T^kp)\,d\mu(p).
$$ (eq-sum-along-a-run)

Let $y\in B$. By {prf:ref}`lem-runs-of-a-point`(1) and {eq}`eq-shift-of-a-location` there is a word $v\in W_n$, the type of the run, such
that the following holds. If $k=iq+o$ with $0\leq i<l$ and $0\leq o<q$, then

$$
(S^{\varepsilon k}y)_n=
\begin{cases}
(v,o)&\text{if }\varepsilon=1,\\
(v,q-1-o)&\text{if }\varepsilon=-1 .
\end{cases}
$$

Let $O$ be the set of the $o\in\{0,\dots,q-1\}$ for which $\pi_{n,m}$ takes this location to $x$. The points of $Y$ satisfy
$y_m=\pi_{n,m}(y_n)$. So $S^{\varepsilon k}y\in C$ if and only if $o\in O$. By {prf:ref}`prop-counting-locations`(3)

$$
|O|=q\,\kappa_n,\qquad\kappa_n=\frac1{|W_m|\,q_m}\prod_{m\leq j<n}\Big(1-\frac1{\ell_j}\Big),
$$

and this number does not depend on $v$. For $z\in Z$ we conclude that

$$
\sum_{0\leq k<lq}f\big(T^k(y,z)\big)=\sum_{o\in O}\big|\{i\in[0,l):V^{iq+o}z\in G\}\big| .
$$

Let $o\in O$ with $h\leq o<q-h$. Whether $V^{iq+o}z$ belongs to $G$ depends only on the entries of the name $\beta_q(V^{iq}z)$ at the places
that belong to $V^{iq+o-h}z,\dots,V^{iq+o+h}z$. So there is a set $\Xi'\subseteq\Xi^q$ such that $V^{iq+o}z\in G$ holds if and only if
$\beta_q(V^{iq}z)\in\Xi'$, for all $z$ and $i$, and $\zeta_q(\Xi')=\zeta(V^{-o}(G))=\zeta(G)$. By {eq}`eq-counts-of-names` the number of the
$i\in[0,l)$ with $V^{iq+o}z\in G$ differs from $l\,\zeta(G)$ by at most $l\operatorname{disc}_{q,l}(z)$. For the at most $2h$ other elements
$o\in O$ it differs from $l\,\zeta(G)$ by at most $l$. Altogether

$$
\Big|\sum_{0\leq k<lq}f\big(T^k(y,z)\big)-lq\,\kappa_n\,\zeta(G)\Big|\leq lq\operatorname{disc}_{q,l}(z)+2hl\qquad(y\in B,\ z\in Z).
$$

We integrate this over $E\cap(B\times Z)$. Since $lq\,\mu(E\cap(B\times Z))=\mu(E\cap\{y_n\neq*\})$, by the same decomposition with the
constant function $1$ in the place of $f$, and since $lq\,\lambda(B)\leq1$, the equation {eq}`eq-sum-along-a-run` gives

$$
\begin{aligned}
\Big|\mu\big(E\cap(C\times G)\cap\{y_n\neq*\}\big)-\kappa_n\,\zeta(G)\,\mu\big(E\cap\{y_n\neq*\}\big)\Big|&\\
\leq\int_Z\operatorname{disc}_{q_n,\ell_n-1}\,d\zeta+\frac{2h}{q_n}\leq4^{-n}+\frac{2h}{q_n}&\,.
\end{aligned}
$$

Let $n\to\infty$. Then $\lambda(\{y_n=*\})\to0$, and $\kappa_n$ tends to $\frac1{|W_m|q_m}\prod_{j\geq m}(1-1/\ell_j)=\lambda(C)$ by
{eq}`eq-measure-of-a-location`. So

$$
\mu(E\cap D)=\mu(E)\,\mu(D)\qquad\text{for }D=C\times G .
$$ (eq-independence-of-an-invariant-set)

*All sets.* Let $\mathcal{D}$ be the set of the measurable sets $D\subseteq Y\times Z$ with $\mu(E\cap D)=\mu(E)\mu(D)$. It is a Dynkin
system, it contains $D\setminus D'$ if it contains $D$ and $D'\subseteq D$, and with $D$ it contains every measurable set $D'$ such that
$D\mathbin{\triangle}D'$ is a null set. If there are $D_m\in\mathcal{D}$ with $\mu(D\mathbin{\triangle}D_m)\to0$, then $D\in\mathcal{D}$.
Let $G$ be as above. For every $m\geq0$ the set $\{y_m\neq*\}\times G$ belongs to $\mathcal{D}$, because it is a finite disjoint union of
sets {eq}`eq-independence-of-an-invariant-set`. Since $\lambda(\{y_m=*\})\to0$, the set $Y\times G$ belongs to $\mathcal{D}$, and so
$\{y_m=*\}\times G$ does as well. Hence $\mathcal{D}$ contains all products $C\times G$, where $C$ is empty or one of the sets $\{y_m=x\}$
with $m\geq0$ and $x\in\Lambda_m^*$, and $G$ is empty or one of the sets above for some $h$ and $\xi_{-h},\dots,\xi_h$. These products form
a $\pi$-system. Indeed the sets $C$ form a $\pi$-system by {prf:ref}`lem-copies-and-names`(1), and the intersection of two sets $G$ with the
numbers $h\leq h'$ is empty or one of the two sets. The sets $C$ generate the Borel sets of $Y$ ({prf:ref}`lem-copies-and-names`(1)), and
the sets $G$ generate the $\sigma$-algebra $\mathcal{Z}_0$ that is generated by the maps $\beta\circ V^i$. For fixed $m$ and $h$ finitely
many of the sets cover $Y$ and $Z$. By {prf:ref}`prop-generators-of-products`(2) and {prf:ref}`thm-pi-lambda` the system $\mathcal{D}$
contains all measurable sets for the product of the Borel sets of $Y$ and $\mathcal{Z}_0$. By property (b) in
{prf:ref}`def-admissible-decoration` every $G\in\mathcal{Z}$ is equal almost everywhere to some $G_0\in\mathcal{Z}_0$, and then $(C\times
G)\mathbin{\triangle}(C\times G_0)$ is a null set for every Borel set $C\subseteq Y$. So $\mathcal{D}$ contains all products $C\times G$ of
measurable sets. These form a $\pi$-system that generates the $\sigma$-algebra of $Y\times Z$, and by {prf:ref}`thm-pi-lambda` the system
$\mathcal{D}$ contains all measurable sets.

*The shift.* The map $(y,z)\mapsto(\varphi(y),z)$ takes $\lambda\otimes\zeta$ to $\nu\otimes\zeta$
({prf:ref}`prop-rules-for-product-measures`(2)). Since $\varphi\circ S=\sigma\circ\varphi$ ({prf:ref}`lem-copies-and-names`(2)), and so
$\varphi\circ S^{-1}=\sigma^{-1}\circ\varphi$, it satisfies the hypothesis of {prf:ref}`prop-factors-of-ergodic-maps`(1) for the maps
$S^\varepsilon\times V$ and $\sigma^\varepsilon\times V$. So $\sigma^\varepsilon\times V$ is ergodic.
:::

(sec-matchings-of-intervals)=
## Matchings of intervals

Two orbits are compared by a matching of two intervals of time. The matched parts of the intervals correspond to each other by translations,
and the order of time is preserved.

:::{prf:definition} Matching of intervals
:label: def-matching-of-intervals

Let $L,L'\geq0$ be real numbers. A *matching* of the intervals $[0,L)$ and $[0,L')$ is a strictly increasing map $\gamma\colon D\to[0,L')$
on a set $D\subseteq[0,L)$ that is the union of finitely many disjoint half-open intervals on each of which $\gamma$ is a translation. We
write $\operatorname{dom}\gamma=D$ and $\operatorname{im}\gamma=\gamma(D)$, and $|\gamma|$ for the total length of $D$, which is also the
total length of $\operatorname{im}\gamma$. The numbers $L-|\gamma|$ and $L'-|\gamma|$ are the *unmatched lengths* of $\gamma$ in $[0,L)$ and
in $[0,L')$. The pairs $(u,\gamma(u))$ with $u\in D$ are the *matched pairs*.

A *part* of $\gamma$ is the restriction $\gamma'$ of $\gamma$ to a subset of $D$ that is again a finite union of half-open intervals. If
$|\gamma'|>0$, then the *hulls* of $\gamma'$ are the intervals $[\inf\operatorname{dom}\gamma',\sup\operatorname{dom}\gamma')$ and
$[\inf\operatorname{im}\gamma',\sup\operatorname{im}\gamma')$. The first one is the *source hull*, and the second one is the *target hull*.
:::

:::{prf:lemma} Cells of a matching
:label: lem-cells-of-a-matching-of-intervals

Let $\gamma$ be a matching of $[0,L)$ and $[0,L')$ with $|\gamma|>0$.

1. Let $u_1<u_2$ belong to $\operatorname{dom}\gamma$. Then the difference of $\gamma(u_2)-\gamma(u_1)$ and $u_2-u_1$ has at most the
   absolute value $e_1+e_2$, where $e_1$ is the length of $[u_1,u_2)\setminus\operatorname{dom}\gamma$ and $e_2$ is the length of
   $[\gamma(u_1),\gamma(u_2))\setminus\operatorname{im}\gamma$.
1. Let $A_1,\dots,A_p$ be disjoint half-open intervals in $[0,L)$, and let $A_1',\dots,A_{p'}'$ be disjoint half-open intervals in $[0,L')$,
   both numbered from left to right. Suppose that $\operatorname{dom}\gamma\subseteq A_1\cup\dots\cup A_p$ and
   $\operatorname{im}\gamma\subseteq A_1'\cup\dots\cup A_{p'}'$. For $1\leq k\leq p$ and $1\leq k'\leq p'$ let $\gamma_{k,k'}$ be the part
   of $\gamma$ with the domain $A_k\cap\gamma^{-1}(A_{k'}')$. The parts $\gamma_{k,k'}$ with $|\gamma_{k,k'}|>0$ are the *cells* of $\gamma$
   for these intervals. There are at most $p+p'-1$ cells.
1. The source hulls of different cells are disjoint, and so are the target hulls. The source hull of a cell $\gamma_{k,k'}$ is contained in
   $A_k$ and its target hull in $A_{k'}'$. The length of a hull of a cell is the sum of the matched length $|\gamma_{k,k'}|$ of the cell and
   of the unmatched length in the hull. The sum of the unmatched lengths in the source hulls of all cells is at most $L-|\gamma|$, and the
   sum of the unmatched lengths in the target hulls is at most $L'-|\gamma|$.
:::

:::{prf:proof}
(1) Since $\gamma$ is increasing, it takes $[u_1,u_2)\cap\operatorname{dom}\gamma$ onto
$[\gamma(u_1),\gamma(u_2))\cap\operatorname{im}\gamma$. These two sets have the same length $\varrho$. So $u_2-u_1=\varrho+e_1$ and
$\gamma(u_2)-\gamma(u_1)=\varrho+e_2$.

(2) Let $\gamma_{k,k'}$ and $\gamma_{l,l'}$ be two different cells, and let $u$ and $u'$ be elements of their domains with $u<u'$. Then
$k\leq l$, and $k'\leq l'$, because $\gamma(u)<\gamma(u')$. So the pairs $(k,k')$ that belong to the cells can be ordered in such a way that
both entries do not decrease, and one of them increases at each step. The number $k+k'$ increases at each step and lies between $2$ and
$p+p'$.

(3) Let $\gamma_{k,k'}$ be a cell, and let $u_1<u<u_2$ with $u_1,u_2\in\operatorname{dom}\gamma_{k,k'}$ and $u\in\operatorname{dom}\gamma$.
Then $u\in A_k$, because $A_k$ is an interval, and $\gamma(u_1)<\gamma(u)<\gamma(u_2)$ gives $\gamma(u)\in A_{k'}'$. So all elements of
$\operatorname{dom}\gamma$ between two elements of the domain of a cell belong to this domain. Hence the domains of different cells lie on
different sides of each other, and their hulls are disjoint. The hull of the domain of the cell contains no elements of
$\operatorname{dom}\gamma$ except those of the domain of the cell, and the same is true for the images. This gives the statement on the
lengths. Since the source hulls are disjoint, their parts outside $\operatorname{dom}\gamma$ have together at most the length $L-|\gamma|$.
The same argument applies to the target hulls. The hulls are contained in $A_k$ and $A_{k'}'$, because these are half-open intervals.
:::

(sec-comparisons-of-orbits)=
## Comparisons of orbits

Let $(Z,\zeta)$, $V$, and $\beta$ form a decoration. An isomorphism between maps that are induced by $S\times V$ and by $S^{-1}\times V$
takes an orbit of the first map to an orbit of the second one and preserves the order of the returns. Between two returns the first orbit
and the second one need different times. A piece of the first orbit, which is called the source, corresponds to a piece of the second one,
the target, whose length is a certain multiple of the length of the first piece up to small errors. The following definition lists the data
and the estimates that are used later. It mentions neither the isomorphism nor the measures.

:::{prf:definition} Comparison of orbits
:label: def-comparison-of-orbits

Let a uniform construction sequence and a sequence of repetitions $(\ell_n)$ be given, let $A=W_0\cup\{\mathsf b,\mathsf e\}$ be the
alphabet of the circular words, let $Y$ and $\varphi$ be as in {prf:ref}`def-space-of-a-circular-system`, and let $(Z,\zeta)$, $V$, and
$\beta$ form a decoration. A *comparison* with the *ratio* $c>0$ consists of the real number $c$, of maps $\Phi_m\colon
W_m\times\Xi^{q_m}\to A^*$ for $m\geq1$, of points $y,y'\in Y$ and $z\in Z$, of a map $t\colon\mathbb{N}\to\mathbb{N}$ with $t(0)=0$ and
$t(a)\leq t(a+1)$ for all $a$, and of integers $h_n\geq1$ and real numbers $\delta_n\geq0$ for $n\geq1$ with $\delta_n\to0$, such that the
conditions (C1) to (C4) hold. They use the following notation.

1. The *target name* is the sequence $\eta=(\eta_i)_{i\geq0}$ with $\eta_i=\varphi(y')_{-i}$. If $I$ is an $m$-copy or an $m$-run of $y'$ of
   type $v$, then the interval $\{-i:i\in I\}$ is a *target $m$-copy* or a *target $m$-run* of type $v$. The $m$-copies and $m$-runs of $y$
   are also called *source $m$-copies* and *source $m$-runs*.
1. The *output* of an interval $I=[a,b)$ of integers with $0\leq a\leq b$ is the interval $K(I)=[t(a),t(b))$, and $\eta[K(I)]$ is the word
   $\eta_{t(a)}\eta_{t(a)+1}\cdots\eta_{t(b)-1}$ of length $|K(I)|=t(b)-t(a)$.
1. An $m$-run of $y$ that begins at $a$ is *exceptional* if $\operatorname{disc}_{q_m,\ell_m-1}(V^az)>2^{-m}$.

For every $n\geq1$ and every $m\in\{n,n+1,n+2,n+3\}$ the following holds.

- (C1) $q_{n+4}\leq\delta_nh_n$ and $|t(h_n)-ch_n|\leq\delta_nh_n$.
- (C2) At most $\delta_nh_n$ integers in $[0,h_n)$ belong to no source $m$-copy, and at most $\delta_nh_n$ integers in $[0,t(h_n))$ belong
  to no target $m$-copy.
- (C3) At most $\delta_nh_n$ integers in $[0,h_n)$ belong to an exceptional source $m$-run.
- (C4) Let $I_1,\dots,I_r$ be the source $m$-copies that are contained in $[0,h_n)$, let $a_i$ be the least element of $I_i$, and let $w_i$
  be the type of $I_i$. Then

  $$
    \begin{aligned}
    \sum_{i=1}^r\big|\,|K(I_i)|-cq_m\big|&\leq\delta_nh_n,\\
    \sum_{i=1}^r\Delta\Big(\Phi_m\big(w_i,\beta_{q_m}(V^{a_i}z)\big),\,\eta[K(I_i)]\Big)&\leq\delta_nh_n .
    \end{aligned}
  $$

The number $h_n$ is the *horizon* of the comparison at stage $n$.
:::

The letters of the target name on a target $m$-copy of type $v$ that contains no negative numbers form the reversed word $c_m(v)^R$, by
{prf:ref}`lem-copies-and-names`(4). The outputs of disjoint intervals are disjoint and have the same order as the intervals. The maps
$\Phi_m$ and the ratio $c$ belong to the whole comparison and do not depend on $n$, while the conditions for the number $n$ concern four
successive stages and one horizon. A word $\Phi_m(w,\xi)$ is a prediction of the part of the target name that belongs to a source $m$-copy
of type $w$ that is accompanied by the $q_m$-name $\xi$. By (C4) the prediction is good on the average.

:::{prf:lemma} Comparison from an isomorphism of induced maps
:label: lem-matching-from-an-isomorphism-of-induced-maps

Let a uniform construction sequence and a sequence of repetitions be given that is adapted to the admissible decoration $(Z,\zeta)$, $V$,
$\beta$. Let $Y$, $S$, and $\lambda$ be as in {prf:ref}`def-circular-shift`, and let $\mu=\lambda\otimes\zeta$. Let $T=S\times V$ and
$T'=S^{-1}\times V$. These maps of $Y\times Z$ are ergodic for $\mu$ ({prf:ref}`prop-products-with-decorations-are-ergodic`). Let
$E,F\subseteq Y\times Z$ be measurable sets of positive measure such that the restrictions of the induced maps $T_E$ to $E$ and $T'_F$ to
$F$ are isomorphic modulo null sets, for the normalised measures. Then there is a comparison with the ratio $c=\mu(E)/\mu(F)$. In particular
there is a comparison if $T$ and $T'$ are Kakutani equivalent.
:::

:::{prf:proof}
*Return words.* Let $\theta\colon E_0\to F_0$ be an isomorphism modulo null sets between the restrictions of $T_E$ and $T'_F$. So $E_0$ and
$F_0$ are measurable subsets of $E$ and $F$ with $\mu(E\setminus E_0)=\mu(F\setminus F_0)=0$, we have $T_E(E_0)\subseteq E_0$ and
$\theta\circ T_E=T'_F\circ\theta$ on $E_0$, and

$$
\mu(\theta^{-1}(B))=c\,\mu(B)\qquad\text{for all measurable }B\subseteq F_0 .
$$ (eq-measures-under-the-isomorphism)

By {prf:ref}`cor-kac-lemma` the return time $\tau_F$ of $T'$ is finite almost everywhere on $F$, and $\tau_E$ is finite almost everywhere on
$E$. For $p=(y,z)\in Y\times Z$ let $\varphi_0(p)=\varphi(y)_0\in A$ be the letter at the place $0$. We define a word $J(p)\in A^*$ by

$$
J(p)=\varphi_0(\theta p)\,\varphi_0(T'\theta p)\cdots\varphi_0\big(T'^{\,\tau_F(\theta p)-1}\theta p\big)\qquad\text{if }p\in E_0
\text{ and }\tau_F(\theta p)<\infty,
$$

and by $J(p)=\varepsilon$, the empty word, for all other $p$. Let $r(p)=|J(p)|$. So $r=\tau_F\circ\theta$ almost everywhere on $E$, and
$r=0$ outside $E$. By {eq}`eq-measures-under-the-isomorphism` and {prf:ref}`cor-kac-lemma` we have $\int r\,d\mu=c\int_F\tau_F\,d\mu=c$.

Let $E_1$ be the set of the $p\in E_0$ with $\tau_E(T_E^kp)<\infty$ and $\tau_F(\theta T_E^kp)<\infty$ for all $k\geq0$. Since $T_E$
preserves the restriction of $\mu$ to $E$ ({prf:ref}`cor-induced-maps-of-ergodic-maps`), and since $\theta^{-1}$ takes null sets to null
sets, we have $\mu(E\setminus E_1)=0$. Moreover $T_E(E_1)\subseteq E_1$. Let $p\in E_1$ and $\theta p=(y',z')$, and let

$$
t(a)=\sum_{0\leq i<a}r(T^ip)\quad(a\in\mathbb{N}),\qquad\eta_i=\varphi(y')_{-i}\quad(i\in\mathbb{N}).
$$

We claim that

$$
J(T^ap)\,J(T^{a+1}p)\cdots J(T^{b-1}p)=\eta_{t(a)}\eta_{t(a)+1}\cdots\eta_{t(b)-1}\qquad(0\leq a\leq b).
$$ (eq-concatenated-return-words)

Since $T'^{\,i}(y',z')=(S^{-i}y',V^iz')$, we have $\varphi_0(T'^{\,i}\theta p)=\varphi(S^{-i}y')_0=\eta_i$. Let $0=i_0<i_1<\cdots$ be the
integers $i\geq0$ with $T^ip\in E$. There are infinitely many, and $T^{i_k}p=T_E^kp\in E_1$ by {prf:ref}`lem-visits-and-the-induced-map`. If
$i$ is not one of them, then $J(T^ip)$ is empty. Let $s_k=t(i_k)=\sum_{l<k}r(T_E^lp)$. By induction on $k$ we have $T'^{\,s_k}\theta
p=\theta T_E^kp$. For $k=0$ this is trivial, and the step holds because

$$
T'^{\,s_{k+1}}\theta p=T'^{\,\tau_F(\theta T_E^kp)}(\theta T_E^kp)=T'_F(\theta T_E^kp)=\theta T_E^{k+1}p .
$$

So $J(T^{i_k}p)=\eta_{s_k}\eta_{s_k+1}\cdots\eta_{s_{k+1}-1}$. This proves {eq}`eq-concatenated-return-words`, first for $b=a+1$, and then
by concatenation for all $a\leq b$.

*Prediction by finite windows.* For $k\geq1$ let $J^{(k)}(p)=J(p)$ if $r(p)\leq k$, and $J^{(k)}(p)=\varepsilon$ otherwise. Then
$\int\Delta(J,J^{(k)})\,d\mu=\int_{\{r>k\}}r\,d\mu\to0$ for $k\to\infty$. For integers $\varrho\geq0$ let $\mathcal{R}_\varrho$ be the
finite algebra of the sets of those $p=(y,z)$ for which the pair of the word $\varphi(y)_{-\varrho}\cdots\varphi(y)_\varrho$ and the tuple
$(\beta(V^iz))_{|i|\leq\varrho}$ belongs to a given set, and let $\mathcal{R}=\bigcup_\varrho\mathcal{R}_\varrho$, which is an algebra.
Every measurable subset of $Y\times Z$ is equal almost everywhere to a set in $\sigma(\mathcal{R})$. Indeed, the sets with this property
form a $\sigma$-algebra. It contains $C\times Z$ for every Borel set $C\subseteq Y$, because $C$ is equal almost everywhere to
$\varphi^{-1}(D)$ for a Borel set $D\subseteq A^{\mathbb{Z}}$, as $\varphi$ is an isomorphism modulo null sets
({prf:ref}`prop-cuts-of-circular-names`(2)). It contains $Y\times G$ for every $G\in\mathcal{Z}$ by property (b) in
{prf:ref}`def-admissible-decoration`. So, by {prf:ref}`thm-approximation-by-generators`, every measurable set can be approximated by sets in
$\mathcal{R}$. We apply this to the finitely many sets $\{J^{(k)}=x\}$ with $x\in A^*$ and $|x|\leq k$. There are integers
$\varrho^{(k)}\geq0$ and sets $R_x\in\mathcal{R}_{\varrho^{(k)}}$ such that the sum of the measures of the sets
$\{J^{(k)}=x\}\mathbin{\triangle}R_x$ is at most $k^{-2}$. Let $\hat J^{(k)}(p)$ be the first word $x$ in a fixed order of these words with
$p\in R_x$, and the empty word if there is none. If $\hat J^{(k)}(p)\neq J^{(k)}(p)$, then $p$ belongs to one of the sets
$\{J^{(k)}=x\}\mathbin{\triangle}R_x$. So $\int\Delta(J^{(k)},\hat J^{(k)})\,d\mu\leq2k\cdot k^{-2}$, and therefore $\int\Delta(J,\hat
J^{(k)})\,d\mu\to0$ for $k\to\infty$.

For $m\geq1$ let $k(m)$ be the largest $k\in\{1,\dots,m\}$ with $k\,\varrho^{(k)}\leq\sqrt{q_m}$. Let $J_m=\hat J^{(k(m))}$,
$\varrho_m=\varrho^{(k(m))}$, and $C_m=k(m)$. If there is no such $k$, let $J_m$ be constant with the value $\varepsilon$, let
$\varrho_m=0$, and let $C_m=1$. Since $q_m\to\infty$, we have $k(m)\to\infty$. Hence

$$
\int\Delta(J,J_m)\,d\mu\to0,\qquad|J_m|\leq C_m,\qquad\frac{\varrho_mC_m}{q_m}\to0\qquad(m\to\infty),
$$ (eq-prediction-by-windows)

and $J_m(y,z)$ is a function of the letters $\varphi(y)_i$ and $\beta(V^iz)$ with $|i|\leq\varrho_m$. For $w\in W_m$ and
$\xi=(\xi_0,\dots,\xi_{q_m-1})\in\Xi^{q_m}$ let $\Phi_m(w,\xi)$ be the concatenation, over the integers $o$ with $\varrho_m\leq
o<q_m-\varrho_m$ in increasing order, of the values of this function at the letters of $c_m(w)$ and the entries of $\xi$ that have the
numbers $o-\varrho_m,\dots,o+\varrho_m$, where the letters of $c_m(w)$ are numbered from $0$ to $q_m-1$.

Let $p=(y,z)$, and let $I=[a,a+q_m)$ be an $m$-copy of $y$ of type $w$, with $a\geq0$. The letters of $\varphi(y)$ on $I$ form the word
$c_m(w)$ ({prf:ref}`lem-copies-and-names`(4)), and $\beta(V^{a+o}z)$ is the entry with the number $o$ of $\beta_{q_m}(V^az)$. So
$\Phi_m(w,\beta_{q_m}(V^az))$ is the concatenation of the words $J_m(T^{a+o}p)$ with $\varrho_m\leq o<q_m-\varrho_m$. It arises from the
concatenation of all words $J_m(T^ip)$ with $i\in I$ by the deletion of at most $2\varrho_mC_m$ letters. If $p\in E_1$, then
{eq}`eq-concatenated-return-words`, {prf:ref}`prop-ordered-matchings-of-words`(3), and the triangle inequality for $\Delta$
({prf:ref}`prop-insertion-deletion-distance-is-a-metric`) give

$$
\Delta\Big(\Phi_m\big(w,\beta_{q_m}(V^az)\big),\eta[K(I)]\Big)\leq\sum_{i\in I}\Delta\big(J(T^ip),J_m(T^ip)\big)+2\varrho_mC_m .
$$ (eq-error-of-the-prediction)

*Lengths of the outputs.* For $q\geq1$ and $p\in Y\times Z$ let

$$
M_q(p)=\max_I\frac1q\Big|\sum_{i\in I}\big(r(T^ip)-c\big)\Big|,
$$

where $I$ runs through the $q$ intervals of $q$ integers that contain $0$. We show that $\int M_q\,d\mu\to0$ for $q\to\infty$. The function
$f=r-c$ has the integral $0$, and $T$ and $T^{-1}$ are ergodic ({prf:ref}`prop-rules-for-ergodic-maps`(2)). By
{prf:ref}`thm-birkhoff-theorem-for-ergodic-maps` the sums $\sum_{0\leq i<b}f(T^ip)$ and $\sum_{0\leq i<b}f(T^{-i}p)$, divided by $b$, tend
to $0$ for $b\to\infty$, for almost every $p$. So the largest absolute value of these sums with $0\leq b\leq q$, divided by $q$, tends to
$0$ for $q\to\infty$. If $I=[-a,b)$ with $a\geq0$, $b\geq1$, and $a+b=q$, then

$$
\sum_{i\in I}f(T^ip)=\sum_{0\leq i<b}f(T^ip)+\sum_{0\leq i<a+1}f(T^{-i}p)-f(p).
$$

Therefore $M_q\to0$ almost everywhere. If $r$ is bounded by a number $C$, then $M_q\leq C+c$, and the claim follows from
{prf:ref}`thm-dominated-convergence`. In general let $C>0$, let $r'=r$ where $r\leq C$ and $r'=0$ elsewhere, and let $r''=r-r'$. Let $M_q'$
be the function that is defined like $M_q$ with $r'$ and $\int r'\,d\mu$ in the place of $r$ and $c$. Every interval $I$ in the definition
is contained in $[-q+1,q)$. So

$$
\begin{aligned}
M_q(p)&\leq M_q'(p)+\frac1q\sum_{|i|<q}r''(T^ip)+\int r''\,d\mu,\\
\int M_q\,d\mu&\leq\int M_q'\,d\mu+3\int r''\,d\mu .
\end{aligned}
$$

The integral of $r''$ is as small as we like if $C$ is large, and for fixed $C$ the integral of $M_q'$ tends to $0$. This proves the claim.

Let $p\in E_1$, let $t$ be the function that belongs to $p$, and let $I=[a,a+q)$ with $a\geq0$. For $i\in I$ the interval $\{i'-i:i'\in I\}$
contains $0$. So $M_q(T^ip)\geq\frac1q\big||K(I)|-cq\big|$ for every $i\in I$, and the sum over the $q$ elements of $I$ gives

$$
\big||K(I)|-cq\big|\leq\sum_{i\in I}M_q(T^ip).
$$ (eq-error-of-the-length)

*Choice of the points.* For $m\geq1$ let $X_m\subseteq Y\times Z$ be the set of the $(y,z)$ such that $0$ belongs to an $m$-run $[a,b)$ of
$y$ with $\operatorname{disc}_{q_m,\ell_m-1}(V^az)>2^{-m}$. In the notation of {prf:ref}`lem-runs-of-a-point`(4) this is the disjoint union
of the sets $T^k(B_m\times\{\operatorname{disc}_{q_m,\ell_m-1}>2^{-m}\})$ with $0\leq k<(\ell_m-1)q_m$. Since
$(\ell_m-1)q_m\lambda(B_m)\leq1$, and since the repetitions are adapted to the decoration, Markov's inequality
({prf:ref}`prop-markov-inequality`) gives

$$
\mu(X_m)\leq\zeta\big(\{\operatorname{disc}_{q_m,\ell_m-1}>2^{-m}\}\big)\leq2^m\cdot4^{-m}=2^{-m}.
$$

Let $f_1,f_2,\dots$ be an enumeration of the integrable functions $r$, $\Delta(J,J_m)$, $M_{q_m}$, and the indicator functions of $X_m$ and
of $\{(y,z):y_m=*\}$, for all $m\geq1$. By {prf:ref}`thm-birkhoff-theorem-for-ergodic-maps` almost every $p\in E_1$ has the property that
$\frac1h\sum_{0\leq i<h}f_k(T^ip)\to\int f_k\,d\mu$ for $h\to\infty$ and all $k$. By the same theorem for $T'$, for almost every $(y',z')\in
Y\times Z$ and all $m\geq1$, the proportion of the $i\in[0,h)$ with $(S^{-i}y')_m=*$ tends to $\lambda(\{y_m=*\})$ for $h\to\infty$. By
{eq}`eq-measures-under-the-isomorphism` almost every $p\in E_1$ is such that $\theta p$ has this second property. Since $\mu(E_1)>0$, there
is a point $p=(y,z)\in E_1$ that has the first property and for which $\theta p=(y',z')$ has the second one. We fix it, together with $t$
and $\eta$. By the first property for the function $r$ we have $t(h)/h\to c>0$, and so $t(h)\to\infty$.

For $n\geq1$ we choose $h_n$ so large that $nq_{n+4}\leq h_n$ and $|t(h_n)-ch_n|\leq h_n/n$, and such that the following averages differ
from their limits by at most $1/n$, for $m\in\{n,\dots,n+3\}$: the averages over $[0,h_n)$ of the functions $\Delta(J,J_m)$, $M_{q_m}$, and
of the two indicator functions along the orbit of $p$, and the proportion of the $i\in[0,t(h_n))$ with $(S^{-i}y')_m=*$. We verify the
conditions. (C1) holds with the error $1/n$. An integer $i$ belongs to no source $m$-copy if and only if $(S^iy)_m=*$, and to no target
$m$-copy if and only if $(S^{-i}y')_m=*$ ({prf:ref}`lem-copies-and-names`(3)). By {prf:ref}`thm-measure-of-a-circular-system`

$$
\lambda(\{y_m=*\})\leq\omega_n,\qquad\omega_n=\sum_{j\geq n}\frac1{\ell_j}\to0 .
$$

So (C2) holds with the errors $\omega_n+1/n$ and $(\omega_n+1/n)(c+1/n)$, because $t(h_n)\leq(c+1/n)h_n$. An integer $i$ belongs to an
exceptional source $m$-run if and only if $T^ip\in X_m$, and so (C3) holds with the error $2^{-n}+1/n$. The number of the source $m$-copies
in $[0,h_n)$ is at most $h_n/q_m$. So, by {eq}`eq-error-of-the-length` and {eq}`eq-error-of-the-prediction`, (C4) holds with the errors

$$
\max_{n\leq m\leq n+3}\int M_{q_m}\,d\mu+\frac1n\qquad\text{and}\qquad
\max_{n\leq m\leq n+3}\Big(\int\Delta(J,J_m)\,d\mu+\frac{2\varrho_mC_m}{q_m}\Big)+\frac1n .
$$

All these errors tend to $0$. Let $\delta_n$ be the largest of them.

If $T$ and $T'$ are Kakutani equivalent, then sets $E$ and $F$ with the required property exist by {prf:ref}`def-kakutani-equivalence`.
:::

In the rest of the page a comparison is given, and quantities that depend on the stage $n$ are compared with the horizon $h_n$ for
$n\to\infty$. We write $a_n=o(h_n)$ if $a_n/h_n\to0$ for $n\to\infty$. How fast this happens can depend on the comparison and on the number
$s$ of the classes that are considered.

:::{prf:definition} Matching of a comparison
:label: def-matching-of-a-comparison

Let a comparison with the ratio $c$ be given, with the notation of {prf:ref}`def-comparison-of-orbits`. For $n\geq1$ let $\gamma_n$ be the
matching of $[0,ch_n)$ and $[0,t(h_n))$ that is defined as follows. For every source $n$-copy $I=[a,a+q_n)$ that is contained in $[0,h_n)$
the interval

$$
\big[ca,\,ca+\min(cq_n,|K(I)|)\big)
$$

belongs to $\operatorname{dom}\gamma_n$, and $\gamma_n$ translates it onto $[t(a),t(a)+\min(cq_n,|K(I)|))$. The domain is the union of these
intervals. The *source place* of a matched pair $(u,\gamma_n(u))$ is the integer $\lfloor u/c\rfloor$, and its *target place* is the integer
$\lfloor\gamma_n(u)\rfloor$.

For every sufficiently large $n$ let a property of the matched pairs of $\gamma_n$ be given that depends only on the source place and the
target place of the pair. It holds for *almost all pairs* if the set of the $u\in\operatorname{dom}\gamma_n$ for which $(u,\gamma_n(u))$
does not have the property has the length $o(h_n)$.
:::

The source $n$-copies $I$ in $[0,h_n)$ are disjoint, and so are their outputs, which have the same order. So $\gamma_n$ is strictly
increasing. Its domain can be divided into finitely many half-open intervals on each of which the source place and the target place are
constant. Hence the set of the pairs with a property as in the definition is a part of $\gamma_n$. If finitely many properties hold for
almost all pairs, then so does their conjunction.

:::{prf:lemma} Matching of a comparison
:label: lem-matching-of-a-comparison

Let a comparison with the ratio $c$ be given.

1. The unmatched lengths $ch_n-|\gamma_n|$ and $t(h_n)-|\gamma_n|$ are $o(h_n)$. So if a property holds for almost all pairs, then the part
   of $\gamma_n$ that consists of the pairs with this property is a matching of $[0,ch_n)$ and $[0,t(h_n))$ whose unmatched lengths are
   $o(h_n)$.
1. Let $n\leq m\leq n+3$, and let the source place of a matched pair of $\gamma_n$ belong to the source $m$-copy $I$. If
   $I\subseteq[0,h_n)$, then the target place of the pair belongs to the output $K(I)$.
1. For almost all pairs of $\gamma_n$ the source place belongs to a source $m$-copy that is contained in $[0,h_n)$, and the target place
   belongs to a target $m$-copy that is contained in $[0,t(h_n))$, for each $m\in\{n,n+1,n+2,n+3\}$.
:::

:::{prf:proof}
(1) Let $I_1,\dots,I_r$ be the source $n$-copies in $[0,h_n)$, and let $l_i=\min(cq_n,|K(I_i)|)$. At most two source $n$-copies meet
$[0,h_n)$ and are not contained in it. So by (C2) and (C1) all but $\delta_nh_n+2q_n\leq3\delta_nh_n$ integers in $[0,h_n)$ belong to
$I_1\cup\dots\cup I_r$. By (C4)

$$
ch_n-|\gamma_n|=c(h_n-rq_n)+\sum_{i=1}^r(cq_n-l_i)\leq3c\,\delta_nh_n+\delta_nh_n .
$$

By (C1) we have $t(h_n)-|\gamma_n|\leq ch_n-|\gamma_n|+\delta_nh_n$. The second statement is a consequence.

(2) Let $u\in\operatorname{dom}\gamma_n$, and let $I'=[a,a+q_n)$ be the source $n$-copy with $ca\leq u<ca+\min(cq_n,|K(I')|)$. Then $\lfloor
u/c\rfloor\in I'$, and the target place of the pair belongs to $K(I')$. If the source place belongs to an $m$-copy $I$, then $I'\subseteq I$
by {prf:ref}`lem-runs-of-a-point`(3), and so $K(I')\subseteq K(I)$, because $t$ does not decrease.

(3) At most $\delta_nh_n+2q_m\leq3\delta_nh_n$ integers in $[0,h_n)$ belong to no source $m$-copy in $[0,h_n)$. The pairs with these source
places have in $\operatorname{dom}\gamma_n$ at most the length $3c\,\delta_nh_n$. In the same way at most $3\delta_nh_n$ integers in
$[0,t(h_n))$ belong to no target $m$-copy in $[0,t(h_n))$, and $\gamma_n$ preserves lengths.
:::

(sec-decoding-classes)=
## Decoding classes

From here on the circular words come from the word system of a tree $\mathcal{T}$ of unbounded height, and the repetitions are rapid for its
parameters. So the words $c_m(v)$ of different classes have a positive distance, and this can be used for the part of the target name that
belongs to a source copy. This part runs through a periodic sequence of repeated words $c_m(v)^R$, but it begins and ends at arbitrary
places of the period, and its length is only approximately $cq_m$.

:::{prf:definition} Windows
:label: def-windows-of-periodic-words

Let a uniform construction sequence and a sequence of repetitions be given, let $c>0$, $m\geq0$, and $v\in W_m$. A *window* of $v$ for the
ratio $c$ is a factor $x$ of one of the words $(c_m(v)^R)^k$ with $k\geq1$ such that $\frac12cq_m\leq|x|\leq2cq_m$.
:::

:::{prf:lemma} Distance of windows
:label: lem-separation-of-periodic-windows

Let a word system of a tree of unbounded height be given, let $(\ell_n)$ be rapid for its parameters, and let $D_n$ be the scales. Let $c>0$
and $s\geq1$, let $\alpha_s>0$ be the number in {prf:ref}`prop-separation-of-circular-words`, and let

$$
\alpha_{s,c}=\frac{c\,\alpha_s}{16c+12}.
$$

Let $m_{s,c}$ be the least integer $m_0\geq r(s)$ such that $D_m\geq8(4c+3)/c$ for all $m\geq m_0$, which exists because $D_m\to\infty$ for
$m\to\infty$ ({prf:ref}`lem-scales-of-circular-words`(1)). Then

$$
\Delta(x,x')\geq\alpha_{s,c}\,q_m
$$

for all $m\geq m_{s,c}$, all $v,v'\in W_m$ with $[v]_s\neq[v']_s$, every window $x$ of $v$, and every window $x'$ of $v'$ for the ratio $c$.
:::

:::{prf:proof}
Let $m$, $x$, and $x'$ be as in the lemma, and let $q=q_m$. We cut $x$ at the places where one factor $c_m(v)^R$ ends and the next one
begins. This gives at most $|x|/q+2\leq2c+2$ words, each of which is a factor of $c_m(v)^R$. In the same way $x'$ is a concatenation of at
most $2c+2$ factors of $c_m(v')^R$. By {prf:ref}`prop-ordered-matchings-of-words`(4) there is a cutting of the two concatenations into at
most $4c+3$ cells $(x_i,x_i')$ with $m(x,x')=\sum_im(x_i,x_i')$ and $\Delta(x,x')=\sum_i\Delta(x_i,x_i')$, where $x_i$ is a factor of
$c_m(v)^R$ and $x_i'$ is a factor of $c_m(v')^R$.

If $m(x,x')<cq/8$, then $\Delta(x,x')=|x|+|x'|-2m(x,x')>cq-\frac14cq=\frac34cq\geq\alpha_{s,c}\,q$, because $\alpha_s\leq1$. Otherwise there
is a cell with

$$
m(x_i,x_i')\geq\frac{cq}{8(4c+3)}\geq\frac q{D_m} .
$$

The words $x_i$ and $x_i'$ have at least this length, and so $\bar f(x_i,x_i')>\alpha_s$ by {prf:ref}`prop-separation-of-circular-words`(2)
and (3). Hence

$$
\Delta(x,x')\geq\Delta(x_i,x_i')>\alpha_s\big(|x_i|+|x_i'|\big)\geq\frac{2\alpha_s\,cq}{8(4c+3)}=\alpha_{s,c}\,q .
$$
:::

The number $\alpha_{s,c}$ does not depend on the stage $m$. So for large $m$ a word that is close to a window determines the class of the
window. The decoder applies this to the predictions $\Phi_m(w,\xi)$ and removes the dependence on the name $\xi$ by a vote.

:::{prf:definition} Decoder
:label: def-decoder-of-a-comparison

Let a word system of a tree of unbounded height and rapid repetitions be given, and let a comparison with the ratio $c$ for a decoration be
given. Let $s\geq1$ and $m\geq m_{s,c}$, where $m_{s,c}$ is the number in {prf:ref}`lem-separation-of-periodic-windows`, and let $\dagger$
be an object that is not in $X_s^m$.

1. A word $x\in A^*$ *is decoded as* the class $X\in X_s^m$ if $\Delta(x,x')<\frac13\alpha_{s,c}\,q_m$ for some window $x'$ for the ratio
   $c$ of some $v\in W_m$ with $[v]_s=X$. There is at most one such class, because two windows with the distance less than
   $\frac23\alpha_{s,c}\,q_m$ from each other belong to the same class. If there is no such class, then $x$ is decoded as $\dagger$.
1. For $w\in W_m$ let $\operatorname{dec}_{m,s}(w)\in X_s^m\cup\{\dagger\}$ be the value that has the largest probability if $\Phi_m(w,\xi)$
   is decoded and $\xi\in\Xi^{q_m}$ has the distribution $\zeta_{q_m}$. If several values have the largest probability, then the first one
   in a fixed linear order of the finite set $X_s^m\cup\{\dagger\}$ is taken.
:::

The map $\operatorname{dec}_{m,s}$ depends on the maps $\Phi_m$, on the ratio, and on $m$ and $s$, but not on the horizons $h_n$ nor on the
points $y$, $y'$, and $z$. So it is the same map for all $n$ with $n\leq m\leq n+3$. This will be important in
[](#sec-stabilisation-and-branches).

:::{prf:lemma} Decoding of classes
:label: lem-decoding-classes-from-a-matching

Let a word system of a tree of unbounded height and rapid repetitions be given, and let a comparison for a decoration be given, with the
matchings $\gamma_n$. Let $s\geq1$ and $d\in\{0,1,2,3\}$, and let $m=n+d$. For almost all pairs of $\gamma_n$ the source place belongs to a
source $m$-copy that is contained in $[0,h_n)$, the target place belongs to a target $m$-copy that is contained in $[0,t(h_n))$, and the
types $w$ and $v$ of these copies satisfy

$$
\operatorname{dec}_{m,s}(w)=[v]_s .
$$ (eq-decoded-class)
:::

:::{prf:proof}
Let $n\geq m_{s,c}$, let $q=q_m$ and $l=\ell_m-1$, and let $\alpha=\alpha_{s,c}$. An $m$-run has the length $lq\leq q_{m+1}\leq q_{n+4}\leq
\delta_nh_n$. We write $h=h_n$ and $\delta=\delta_n$. Let $Q_1,\dots,Q_p$ be the source $m$-runs that are contained in $[0,h)$, and let
$Q_1',\dots,Q_{p'}'$ be the target $m$-runs that are contained in $[0,t(h))$. Since runs are disjoint, $p\leq h/(lq)$ and $p'\leq
t(h)/(lq)$. Every $m$-copy is contained in an $m$-run ({prf:ref}`lem-runs-of-a-point`(2)), and at most two source runs and two target runs
meet these intervals without being contained in them. So by (C2) at most $3\delta h$ integers in $[0,h)$ lie outside all $Q_k$, and at most
$3\delta h$ integers in $[0,t(h))$ lie outside all $Q_k'$.

*Good and bad copies.* We consider the source $m$-copies $I=[a,a+q)$ of type $w$ in the runs $Q_k$ that are not exceptional. Such a copy is
*bad* if at least one of the following holds:

- (i) $\Delta\big(\Phi_m(w,\beta_q(V^az)),\eta[K(I)]\big)\geq\frac13\alpha q$;
- (ii) $|K(I)|<\frac12cq$ or $|K(I)|>2cq$;
- (iii) there is a target run $Q_k'=[e,e')$ with $t(a)<e<t(a+q)$ or $t(a)<e'<t(a+q)$.

Otherwise it is *good*. By (C4) at most $3\delta h/(\alpha q)$ copies have the property (i), and at most $2\delta h/(cq)$ copies have the
property (ii). The outputs of different copies are disjoint, and so every end point $e$ or $e'$ occurs in (iii) for at most one copy. Hence
at most $2p'\leq2t(h)/(lq)$ copies have the property (iii). Since $t(h)\leq(c+\delta)h$, and since $\ell_m\to\infty$ for $n\to\infty$, the
number of the bad copies is at most $\omega_nh/q$ with numbers $\omega_n\to0$.

Let $I=[a,a+q)$ be a good copy of type $w$. Then $K(I)$ is not empty. If $t(a)\in Q_k'$ for some $k$, then $K(I)\subseteq Q_k'$, because the
end of $Q_k'$ is not in the interior of $K(I)$. Let $v$ be the type of $Q_k'$. The word $\eta[K(I)]$ is a factor of $(c_m(v)^R)^l$
({prf:ref}`lem-copies-and-names`(4)) and has a length between $\frac12cq$ and $2cq$. So it is a window of $v$, and $\Phi_m(w,\beta_q(V^az))$
is decoded as $[v]_s$, because (i) does not hold. If $t(a)$ belongs to no $Q_k'$, then $K(I)$ is disjoint from all these runs, because none
of them begins in the interior of $K(I)$.

*Groups.* Let $Q_k=[b,b+lq)$ be a source run that is not exceptional, and let $w$ be its type. The numbers $t(b+iq)$ with $0\leq i<l$ do not
decrease. For $1\leq k'\leq p'$ let $H_{k,k'}$ be the set of the $i\in[0,l)$ with $t(b+iq)\in Q_{k'}'$. This is an interval of integers. The
pairs $(k,k')$ with $H_{k,k'}\neq\emptyset$ can be ordered such that both entries do not decrease, and so there are at most $p+p'$ of them.
Let $v$ be the type of $Q_{k'}'$, and suppose that $H_{k,k'}\neq\emptyset$ and

$$
\operatorname{dec}_{m,s}(w)\neq[v]_s .
$$

Let $\Xi'$ be the set of the $\xi\in\Xi^q$ for which $\Phi_m(w,\xi)$ is decoded as $[v]_s$. Another value has at least the same probability,
and so $\zeta_q(\Xi')\leq\frac12$. Let $g$ be the number of the elements of $H_{k,k'}$ and $g'$ the number of those $i\in H_{k,k'}$ for
which the copy $[b+iq,b+(i+1)q)$ is bad. If this copy is good, then $\beta_q(V^{b+iq}z)\in\Xi'$, as we have seen. The run is not
exceptional, and so {eq}`eq-counts-of-names` gives

$$
g-g'\leq\big|\{i\in H_{k,k'}:\beta_q(V^{iq}V^bz)\in\Xi'\}\big|\leq\frac g2+l\operatorname{disc}_{q,l}(V^bz)\leq\frac g2+2^{-m}l .
$$

Hence $g\leq2g'+2^{1-m}l$. We add this up over all groups $H_{k,k'}$ with $\operatorname{dec}_{m,s}(w)\neq[v]_s$. They contain together at
most

$$
\frac{2\omega_nh}q+2^{1-m}l(p+p')\leq\frac{2\omega_nh+2^{1-m}(h+t(h))}q
$$

copies, and this number is $o(h_n)/q$.

*Conclusion.* The matched pairs whose source places belong to a given source $m$-copy have in $\operatorname{dom}\gamma_n$ at most the
length $cq$. So the following pairs have together the length $o(h_n)$: those whose source place lies outside all runs $Q_k$ or in an
exceptional run, by the first estimates and by (C3); those whose target place lies outside all runs $Q_{k'}'$; those whose source place
belongs to a bad copy; and those whose source place belongs to a copy with a number in a group $H_{k,k'}$ with
$\operatorname{dec}_{m,s}(w)\neq[v]_s$. Let $(u,\gamma_n(u))$ be another pair. Its source place belongs to a good copy $I=[a,a+q)$ of type
$w$, which is contained in $[0,h)$, and its target place belongs to $K(I)$ by {prf:ref}`lem-matching-of-a-comparison`(2) and to some run
$Q_{k'}'$. So $K(I)$ is not disjoint from all these runs. Therefore $t(a)$ belongs to one of them, and this run contains $K(I)$. It is
$Q_{k'}'$. Let $v$ be its type. The number of the copy $I$ belongs to a group $H_{k,k'}$, and so $\operatorname{dec}_{m,s}(w)=[v]_s$. The
target place belongs to one of the target $m$-copies of which $Q_{k'}'$ consists, and these have the type $v$ and are contained in
$[0,t(h))$.
:::

(sec-equality-of-indices-ratio-and-parity)=
## Equality of indices, ratio, and parity

Now the structure of the words comes into play. For $1\leq s\leq d_m$ the class $[w]_s$ of a word $w\in W_{m+1}$ is a concatenation of
$U_s^m$ Feldman patterns with the parameters $T_s^m$, $N_s^m$, and $M_s^m$ over the set $X_s^m$. We write

$$
P_s^m=T_s^m(N_s^m)^{2M_s^m+3}
$$

for the length of such a pattern. So $k_m=U_s^mP_s^m$. In the circular word $c_{m+1}(w)$ every letter of $w$ stands for a packet of the
length $\ell_mq_m$, and the letters of $w$ are run through once in every subsection.

:::{prf:definition} Slots of a subsection
:label: def-slots-of-a-subsection

Let a word system of a tree of unbounded height, a sequence of repetitions, and a comparison be given, and let $s\geq1$ and $m\geq r(s)$, so
that $s\leq d_m$. Let $\varpi_m=\ell_mq_m$ and $P=P_s^m=T_s^m(N_s^m)^{2M_s^m+3}$, so that $k_m=U_s^mP$.

1. Let $[b,b+q_{m+1})$ be a source $(m+1)$-copy of type $w$. A *source subsection* is one of the intervals $[b',b'+k_m\varpi_m)$ with
   $b'=b+i'k_m\varpi_m$ and $0\leq i'<q_m$. It consists of $k_m$ packets, whose letters are the letters of $w$ in their order. For $1\leq
   i\leq U_s^m$ its *slot* with the number $i$ (for the given $s$) is the interval $[b'+(i-1)P\varpi_m,\,b'+iP\varpi_m)$. The *index* of
   this slot is the index $j([w]_s,i)$ of the coded family $X_s^{m+1}$.
1. If $I$ is an $(m+1)$-copy of $y'$ and $I'$ is one of its packets, subsections, or slots, defined as in (1) for $y'$ in the place of $y$,
   then $\{-i:i\in I'\}$ is a *target packet*, a *target subsection*, or a *target slot*, with the same letter, number, and index.

The *$s$-letter* of a packet with the letter $w'\in W_m$ is the class $[w']_s\in X_s^m$.
:::

In a source slot with the number $i$ the $s$-letters of the successive packets form the pattern $F_j(T_s^m,N_s^m,M_s^m;\tau)$ with
$j=j([w]_s,i)$ and $\tau=\tau([w]_s,i)$. The time is reversed in the target. In a target subsection $[b',b'+k_m\varpi_m)$ of a copy of type
$v$ the letters of the successive packets are the letters of $v$ in the reversed order. So its slot with the number $i$ is the interval

$$
\big[\,b'+(U_s^m-i)P\varpi_m,\;b'+(U_s^m-i+1)P\varpi_m\big),
$$ (eq-target-slots)

and the $s$-letters of the successive packets in it form the Feldman pattern with the same parameters, the index $j([v]_s,i)$, and the tuple
$\tau^R$, where $\tau=\tau([v]_s,i)$ ({prf:ref}`prop-properties-of-feldman-patterns`(3)).

If a place belongs to an $m$-copy, then the type of this copy is the letter of the packet that contains the place, by
{prf:ref}`lem-runs-of-a-point`. So the equation {eq}`eq-decoded-class` says that the letter $w'$ of the packet of the source place
determines the $s$-letter of the packet of the target place. The next lemma says that already the $s$-letter $[w']_s$ determines it for
almost all pairs.

:::{prf:lemma} Letters at matched places
:label: lem-letters-at-matched-places

Let a word system of a tree of unbounded height and rapid repetitions be given, and let a comparison with the ratio $c$ for a decoration be
given, with the matchings $\gamma_n$. Let $s\geq1$, and let $m_{s,c}$ be the number in {prf:ref}`lem-separation-of-periodic-windows`. For
$m\geq m_{s,c}$ and $x\in X_s^m$ let $\kappa_{m,s}(x)\in X_s^m\cup\{\dagger\}$ be the value that the map $\operatorname{dec}_{m,s}$ takes
most often on the set of the $w'\in W_m$ with $[w']_s=x$, where the first value in the fixed linear order is taken if there are several. Let
$d\in\{0,1,2\}$ and $m=n+d$. For almost all pairs of $\gamma_n$ the source place belongs to an $m$-copy in a source $(m+1)$-copy that is
contained in $[0,h_n)$, the target place belongs to an $m$-copy in a target $(m+1)$-copy that is contained in $[0,t(h_n))$, and the
$s$-letters $x$ and $x'$ of their packets satisfy

$$
x'=\kappa_{m,s}(x).
$$ (eq-letters-at-matched-places)
:::

:::{prf:proof}
Let $n\geq m_{s,c}$, and let $h=h_n$, $H=H_m$, $T=T_s^m$, $N=N_s^m=H/a_s^m$, and $\varpi=\varpi_m$. By
{prf:ref}`lem-decoding-classes-from-a-matching` for the stages $m$ and $m+1$, almost all pairs of $\gamma_n$ have their places in copies as
in the lemma, and the letters $w'$ and $v'$ of the two packets satisfy $\operatorname{dec}_{m,s}(w')=[v']_s$. Let $\gamma$ be the part of
$\gamma_n$ that consists of these pairs. Its unmatched lengths $e$ and $e'$ in $[0,ch)$ and $[0,t(h))$ are $o(h_n)$ by
{prf:ref}`lem-matching-of-a-comparison`(1).

Let $w\in W_{m+1}$. By {prf:ref}`def-word-system-of-a-tree`(5) every run of $[w]_s$ is divided into intervals of $a_{s+1}^mT$ places, on
each of which all $w'\in W_m$ whose class is the letter $x$ of the run occur at the same number of places of $w$. In each subsection of a
source $(m+1)$-copy of type $w$ such an interval of places corresponds to an interval of packets, which we call a *block* with the letter
$x$. The blocks divide the source $(m+1)$-copies, and the length of a block is at most $HT\varpi$ by
{prf:ref}`prop-uniform-distribution-of-old-words`(4). In the same way the runs of the classes $[v]_s$ divide the target $(m+1)$-copies into
intervals, which we call *stretches* here. A run has at least $TN^2$ places ({prf:ref}`prop-properties-of-feldman-patterns`(1)), and so a
stretch has at least the length $TN^2\varpi$. The $s$-letter is constant on a stretch.

We consider the blocks in the source $(m+1)$-copies that are contained in $[0,h)$. If $B$ is a block, we say that $\gamma$ takes $B$ to a
stretch if there is a pair in $\gamma$ with the source place in $B$ and the target place in this stretch. We begin with the blocks that
$\gamma$ takes to at least two stretches. For such a block we consider the second one of these stretches from the left. It is different for
different blocks. Indeed, suppose that it is the same stretch $D$ for two blocks $B_1$ and $B_2$, where $B_1$ lies to the left of $B_2$.
Then there is a pair in $\gamma$ with the source place in $B_1$ and the target place in $D$, and there is a pair with the source place in
$B_2$ and the target place in a stretch to the left of $D$. This is impossible, because $\gamma$ is increasing. Hence there are at most
$t(h)/(TN^2\varpi)$ blocks of this kind, and the pairs with source places in them have in $\operatorname{dom}\gamma$ at most the length

$$
cHT\varpi\cdot\frac{t(h)}{TN^2\varpi}=\frac{cH}{N^2}\,t(h)\leq2^{-2e_m-6}c\,t(h)=o(h_n),
$$

by {prf:ref}`lem-size-of-word-system-parameters`(3), which applies because $a_s^m$ is a power of $2$ with $a_s^m\leq2^m$
({prf:ref}`prop-stages-of-a-tree`(3)).

Now let $B$ be a block with the letter $x$ that $\gamma$ takes to exactly one stretch, let $x'$ be the $s$-letter of this stretch, and
suppose that $x'\neq\kappa_{m,s}(x)$. The letters $w'$ of the packets of $B$ run through all $w'\in W_m$ with $[w']_s=x$, and each of them
occurs equally often. The value $x'$ is not the chosen most frequent value of $\operatorname{dec}_{m,s}$ on this set, and so at most half of
the packets in $B$ have a letter $w'$ with $\operatorname{dec}_{m,s}(w')=x'$. All pairs of $\gamma$ with the source place in $B$ have the
source place in one of these packets. So the set of the $u\in[0,ch)$ with $\lfloor u/c\rfloor\in B$, whose length is $c|B|$, contains
elements outside $\operatorname{dom}\gamma$ of at least the length $\frac12c|B|$. Therefore the total length $\sum c|B|$ over all blocks of
this kind is at most $2e=o(h_n)$.

All other pairs of $\gamma$ satisfy {eq}`eq-letters-at-matched-places`.
:::

A pattern with a small index changes its letter often, and one with a large index changes it rarely. If a matching follows a fixed rule for
the letters, then it can connect two patterns with different indices only on a small part of their length: while the slow pattern stays with
one letter, the fast pattern runs through its whole tuple many times.

:::{prf:lemma} Matched slots have equal indices
:label: lem-matched-cells-have-equal-indices

Let a word system of a tree of unbounded height and rapid repetitions be given, and let a comparison for a decoration be given, with the
matchings $\gamma_n$. Let $s\geq1$ and $d\in\{0,1,2\}$, and let $m=n+d$. For almost all pairs of $\gamma_n$ the source place belongs to a
slot, for the number $s$, of a source $(m+1)$-copy that is contained in $[0,h_n)$, the target place belongs to a slot of a target
$(m+1)$-copy that is contained in $[0,t(h_n))$, and the two slots have the same index.
:::

:::{prf:proof}
Let $n\geq m_{s,c}$, and let $h=h_n$, $T=T_s^m$, $N=N_s^m$, $M=M_s^m$, $P=TN^{2M+3}$, $\varpi=\varpi_m$, and $\kappa=\kappa_{m,s}$. We have
$N\geq2^{3e_m+3}$ by {prf:ref}`lem-size-of-word-system-parameters`(3), and so $N\to\infty$ for $n\to\infty$. Let $\gamma$ be the part of
$\gamma_n$ that consists of the pairs with the properties in {prf:ref}`lem-letters-at-matched-places`. Its unmatched lengths $e$ in $[0,ch)$
and $e'$ in $[0,t(h))$ are $o(h_n)$. Let $A_1,A_2,\dots$ be the slots of the source $(m+1)$-copies in $[0,h)$, multiplied by $c$, so that a
slot $[a,b)$ gives the interval $[ca,cb)$ of the length $cP\varpi$, and let $A_1',A_2',\dots$ be the slots of the target $(m+1)$-copies in
$[0,t(h))$, which have the length $P\varpi$. The numbers of these intervals are at most $h/(P\varpi)$ and $t(h)/(P\varpi)$. So by
{prf:ref}`lem-cells-of-a-matching-of-intervals`(2) the matching $\gamma$ has at most

$$
\frac{h+t(h)}{P\varpi}
$$ (eq-number-of-slot-cells)

cells for them. Let a cell be given, let $j$ and $j'$ be the indices of its source slot and of its target slot, and let $\tau$ and $\tau'$
be the tuples of the patterns that the $s$-letters form in the two slots. Let $z$ and $z'$ be the lengths of the source hull and of the
target hull of the cell. Suppose that $j\neq j'$.

*Counting letters.* In the source slot, multiplied by $c$, the $s$-letter is constant on successive intervals of the length
$r=cTN^{2j}\varpi$, which belong to the runs of the pattern and which we call the *runs of the slot*. The sequence of letters has the period
$Nr$, in which each entry of $\tau$ occurs in one interval of the length $r$. So every interval of the length $Nr$ in this slot contains a
given entry of $\tau$ on a set of the length $r$. An interval of the length $z_0$ in the slot can be divided into $\lfloor z_0/(Nr)\rfloor$
intervals of the length $Nr$ and a rest that is contained in one further interval of this length. Hence a set of $g$ entries of $\tau$
occupies in it at most the length

$$
\Big(\frac{z_0}{Nr}+1\Big)gr=\frac gN\,(z_0+Nr).
$$ (eq-length-of-letters)

The same holds for the target slot with $r'=TN^{2j'}\varpi$ in the place of $r$.

*First case: $j'<j$.* We cut the cell further, along the runs of the source slot. The *pieces* of the cell are those cells of $\gamma$ for
the runs of all source slots, multiplied by $c$, and for all target slots, that are parts of the given cell. Their hulls are contained in
those of the cell, and the target hulls of different pieces are disjoint ({prf:ref}`lem-cells-of-a-matching-of-intervals`(3)). There are at
most $z/r+2$ pieces. Let a piece have the source letter $x$ and a target hull of the length $z_1$. All its target places have the letter
$\kappa(x)$, and so by {eq}`eq-length-of-letters` with $g=1$ its matched length is at most $z_1/N+r'$. The sum over the pieces of the cell
is at most

$$
\frac{z'}N+r'\Big(\frac zr+2\Big)\leq\frac{z'}N+\frac z{cN^2}+\frac{2P\varpi}{N^5},
$$

because $r'/r=N^{2j'-2j}/c\leq1/(cN^2)$, and $r'\leq TN^{2M-2}\varpi=P\varpi/N^5$, as $j'\leq M-1$.

*Second case: $j<j'$.* Now we cut the cell along the runs of the target slot. So the pieces are here those cells of $\gamma$ for all source
slots, multiplied by $c$, and for the runs of all target slots, that are parts of the given cell. Let a piece belong to the target run with
the letter $x'$. Let $\pi(x')$ be the number of the entries $x$ of $\tau$ with $\kappa(x)=x'$, divided by $N$. The source letters of the
piece are among these entries. Let $\varrho$ be the matched length of the piece and $\delta$ the unmatched length in its source hull. The
matched length is at most the length $r'$ of the target run. So the source hull has the length $\varrho+\delta\leq r'+\delta$, and by
{eq}`eq-length-of-letters`

$$
\varrho\leq\pi(x')\,(r'+\delta+Nr)\leq\pi(x')\,(r'+Nr)+\delta .
$$

The pieces belong to different target runs. Let $k$ be the number of the runs from the first one to the last one of them. All these runs
except the first and the last are contained in the target hull of the cell, and so $k\leq z'/r'+2$. The letters of any $N$ successive runs
of the pattern are different, and so the numbers $\pi(x')$ of $N$ successive runs have at most the sum $1$. Hence the sum of $\pi(x')$ over
the pieces is at most $k/N+1\leq z'/(r'N)+2$. Moreover $Nr/r'=cN^{2j+1-2j'}\leq c/N$, and $r'\leq TN^{2M}\varpi=P\varpi/N^3$. So the matched
length of the cell is at most

$$
\Big(1+\frac cN\Big)\Big(\frac{z'}N+2r'\Big)+\sum\delta\leq\Big(1+\frac cN\Big)\Big(\frac{z'}N+\frac{2P\varpi}{N^3}\Big)+\sum\delta .
$$

*Conclusion.* The source hulls of all cells are disjoint and lie in $[0,ch)$, the target hulls are disjoint and lie in $[0,t(h))$, and the
sum of the numbers $\delta$ of all pieces in the second case is at most $e$ by {prf:ref}`lem-cells-of-a-matching-of-intervals`(3). With the
bound {eq}`eq-number-of-slot-cells` for the number of the cells, the total matched length of the cells with $j\neq j'$ is at most

$$
\Big(1+\frac cN\Big)\Big(\frac{t(h)}N+\frac{2(h+t(h))}{N^3}\Big)+\frac h{N^2}+\frac{2(h+t(h))}{N^5}+e .
$$

Since $N\to\infty$, $t(h_n)\leq(c+\delta_n)h_n$, and $e=o(h_n)$, this is $o(h_n)$.
:::

An index occurs in two classes of a coded family only if some element of the group takes one class to the other. If this element is odd,
then it reverses the order of the slots, and this cancels the reversal of the time in the target. The next lemma draws the consequences.

:::{prf:lemma} Ratio and parity
:label: lem-ratio-and-parity-of-a-comparison

Let a word system of a tree of unbounded height and rapid repetitions be given, and let a comparison with the ratio $c$ for a decoration be
given, with the matchings $\gamma_n$. Then $c=1$. Let $s\geq1$ and $d\in\{0,1,2\}$, and let $m=n+d$. Almost all pairs of $\gamma_n$ have the
following property.

- (O) The source place belongs to an $m$-copy of type $w'$ in a source $(m+1)$-copy of type $w$ that is contained in $[0,h_n)$. The target
  place belongs to an $m$-copy of type $v'$ in a target $(m+1)$-copy of type $v$ that is contained in $[0,t(h_n))$. There are an odd element
  $g\in G_s^m$ with $[v]_s=g[w]_s$ and a number $k\in\{1,\dots,U_s^m\}$ such that $[w']_s$ is an entry of the tuple $\tau([w]_s,k)$, and
  $[v']_s$ is the image under $g$ of an entry of this tuple.

The element $g$ in (O) is determined by $[w]_s$ and $[v]_s$.
:::

:::{prf:proof}
The action of $G_s^m$ on $X_s^{m+1}$ is free ({prf:ref}`def-word-system-of-a-tree`(2)), and so $g$ is determined by $[w]_s$ and $[v]_s$. Let
$n\geq m_{s,c}$, and let $h=h_n$, $U=U_s^m$, $P=P_s^m$, and $\varpi=\varpi_m$. By {prf:ref}`lem-matched-cells-have-equal-indices` and
{prf:ref}`lem-matching-of-a-comparison` almost all pairs of $\gamma_n$ have both places in $m$-copies in slots with the same index. Let
$\gamma$ be the part of $\gamma_n$ that consists of these pairs. Its unmatched lengths $e$ and $e'$ are $o(h_n)$. We consider the cells of
$\gamma$ for the source subsections in the $(m+1)$-copies in $[0,h)$, multiplied by $c$, and for the target subsections in the
$(m+1)$-copies in $[0,t(h))$. These intervals have the lengths $ck_m\varpi$ and $k_m\varpi$, and by
{prf:ref}`lem-cells-of-a-matching-of-intervals`(2) there are at most

$$
\frac{h+t(h)}{k_m\varpi}
$$ (eq-number-of-subsection-cells)

cells.

Let a cell be given, let $w$ and $v$ be the types of the copies to which its subsections belong, and let these subsections begin at $b$ and
at $b'$. Any pair of the cell lies in slots with the numbers $i$ and $i'$, say, and $j([w]_s,i)=j([v]_s,i')$. By
{prf:ref}`prop-common-index-determines-a-group-element`(3) there is exactly one $g\in G_s^m$ with $[v]_s=g\star[w]_s$, and $g\star[w]_s$ is
$g[w]_s$ by {prf:ref}`def-word-system-of-a-tree`(3). This $g$ is the same for all pairs of the cell, and for all of them $i'=i$ if $g$ is
even, and $i'=U+1-i$ if $g$ is odd. Moreover the entries of $\tau([v]_s,i')$ are the images under $g$ of the entries of $\tau([w]_s,i)$.

*Even elements.* Let $g$ be even. By {eq}`eq-target-slots` the target slot with the number $i$ is the slot number $U+1-i$ from the left in
the target subsection. If two pairs of the cell belong to the slots with the numbers $i_1<i_2$, then the first one has the smaller source
place and the larger target place. This is impossible, because $\gamma$ is increasing. So all pairs of the cell belong to one source slot,
and the matched length of the cell is at most $cP\varpi$. By {eq}`eq-number-of-subsection-cells` all these cells have together at most the
matched length

$$
cP\varpi\cdot\frac{h+t(h)}{k_m\varpi}=\frac{c\,(h+t(h))}{U_s^m}=o(h_n),
$$

because $U_s^m\geq100R_{m+1}^3H_m$ by {prf:ref}`def-word-system-of-a-tree`(4), and this tends to $\infty$.

*Odd elements and the ratio.* Let $g$ be odd. By {eq}`eq-target-slots` the target slot with the number $U+1-i$ is the slot number $i$ from
the left. So for each pair $(u,\gamma(u))$ of the cell the numbers $u/c-b$ and $\gamma(u)-b'$ belong to the same interval
$[(i-1)P\varpi,iP\varpi)$. Let $(u_1,\gamma(u_1))$ and $(u_2,\gamma(u_2))$ with $u_1<u_2$ be pairs of the cell. Then

$$
\Big|\big(\gamma(u_2)-\gamma(u_1)\big)-\frac{u_2-u_1}c\Big|\leq2P\varpi .
$$

Let $e_0$ be the sum of the unmatched lengths in the two hulls of the cell. By {prf:ref}`lem-cells-of-a-matching-of-intervals`(1) the
numbers $\gamma(u_2)-\gamma(u_1)$ and $u_2-u_1$ differ by at most $e_0$. Hence

$$
\Big|1-\frac1c\Big|\,(u_2-u_1)\leq2P\varpi+e_0 .
$$

Suppose that $c\neq1$. Then the source hull of the cell has at most the length $C(2P\varpi+e_0)$ with $C=|1-1/c|^{-1}$. By
{prf:ref}`lem-cells-of-a-matching-of-intervals`(3) and {eq}`eq-number-of-subsection-cells` the cells with odd elements have together at most
the matched length

$$
C\Big(\frac{2(h+t(h))}{U_s^m}+e+e'\Big)=o(h_n).
$$

The same is true for the cells with even elements. So $|\gamma|=o(h_n)$. But $|\gamma|=ch_n-e$, which is a contradiction for large $n$.
Therefore $c=1$.

*The property (O).* Almost all pairs of $\gamma_n$ belong to $\gamma$ and to a cell of $\gamma$ with an odd element $g$. For such a pair let
$w'$ and $v'$ be the types of the $m$-copies that contain the places. These are the letters of the packets of the places
({prf:ref}`lem-runs-of-a-point`). If $k$ is the number of the source slot, then $[w']_s$ is an entry of $\tau([w]_s,k)$, and $[v']_s$ is an
entry of $\tau([v]_s,U+1-k)$, that is, the image under $g$ of an entry of $\tau([w]_s,k)$.
:::

(sec-stabilisation-and-branches)=
## Stabilisation and branches

The odd element in {prf:ref}`lem-ratio-and-parity-of-a-comparison` belongs to one step from a stage $m$ to the next one and to one pair of
matched places. Since each matching $\gamma_n$ gives information on three successive steps, the elements of two successive steps can be
compared at the same pair. The decoder turns the statement on pairs into a statement on proportions of words, which do not depend on the
pair.

:::{prf:lemma} Stabilisation of the group elements
:label: lem-stable-decoded-group-elements

Let a word system of a tree $\mathcal{T}$ of unbounded height and rapid repetitions be given, and let a comparison with the ratio $c$ for a
decoration be given, with the matchings $\gamma_n$. Let $s\geq1$, and let $m_{s,c}$ be the number in
{prf:ref}`lem-separation-of-periodic-windows`. For $m\geq m_{s,c}$ and $g\in G_s^{m+1}$ let

$$
f_{m,s}(g)=\frac{\big|\{w\in W_{m+1}:\operatorname{dec}_{m+1,s}(w)=g[w]_s\}\big|}{|W_{m+1}|} .
$$

There is exactly one element $g_s\in G_s(\mathcal{T})$ with the following properties.

1. For all sufficiently large $m$ we have $g_s\in G_s^m$ and $f_{m,s}(g_s)>\frac9{10}$.
1. For almost all pairs of $\gamma_n$ the source place and the target place belong to a source and a target $(n+1)$-copy whose types $w$ and
   $v$ satisfy $[v]_s=g_s[w]_s$.

The element $g_s$ is odd.
:::

:::{prf:proof}
By {prf:ref}`lem-ratio-and-parity-of-a-comparison` the ratio is $1$. Let $n$ be large. A pair of $\gamma_n$ is *retained* if it has the
property of {prf:ref}`lem-decoding-classes-from-a-matching` for all four stages $m=n,\dots,n+3$ and the property (O) of
{prf:ref}`lem-ratio-and-parity-of-a-comparison` for the three numbers $m=n,n+1,n+2$. Almost all pairs are retained, and so
{prf:ref}`lem-matching-of-a-comparison`(1) shows that the set $\mathcal{R}_n\subseteq[0,h_n)$ of the numbers $u$ for which the pair
$(u,\gamma_n(u))$ is retained has the length $(1-\omega_n)h_n$ with $\omega_n\to0$. For a retained pair and $n\leq m\leq n+3$ let $w_m$ and
$v_m$ be the types of the source $m$-copy and of the target $m$-copy that contain the two places. For $n\leq m\leq n+2$ let $g^{(m)}\in
G_s^m$ be the odd element in (O). So

$$
\begin{aligned}
[v_{m+1}]_s&=g^{(m)}[w_{m+1}]_s&&(n\leq m\leq n+2),\\
\operatorname{dec}_{m,s}(w_m)&=[v_m]_s&&(n\leq m\leq n+3).
\end{aligned}
$$ (eq-retained-pairs)

*Two successive steps at one pair.* Let $m\in\{n,n+1\}$. We show that

$$
g^{(m)}=g^{(m+1)}
$$ (eq-equal-elements-at-a-pair)

for every retained pair. The property (O) for $m+1$ in the place of $m$ gives a tuple $\tau=\tau([w_{m+2}]_s,k)$ of elements of $X_s^{m+1}$
such that $[w_{m+1}]_s$ is an entry of $\tau$ and $[v_{m+1}]_s=g^{(m+1)}x$ for an entry $x$ of $\tau$. By {eq}`eq-retained-pairs` we have
$g^{(m)}[w_{m+1}]_s=g^{(m+1)}x$. Here $g^{(m)}\in G_s^m\subseteq G_s^{m+1}$, and both elements act on $X_s^{m+1}$ by the action of the group
$G_s^{m+1}$ ({prf:ref}`def-word-system-of-a-tree`(3)). So $[w_{m+1}]_s$ and $x$ belong to the same orbit of $G_s^{m+1}$. The set $X_s^{m+2}$
is a family that is coded by patterns for $G_s^{m+1}$ ({prf:ref}`def-word-system-of-a-tree`(4)), and so the entries of $\tau$ belong to
different orbits of $G_s^{m+1}$. Hence $x=[w_{m+1}]_s$, and {eq}`eq-equal-elements-at-a-pair` follows, because the action is free.

*From places to proportions of words.* Let $m\in\{n,n+1\}$, and let $I$ be a source $(m+2)$-copy in $[0,h_n)$ of type $w$ that contains the
source place of some retained pair. For each such pair $w_{m+2}=w$, and {eq}`eq-retained-pairs` gives
$\operatorname{dec}_{m+2,s}(w)=g^{(m+1)}[w]_s$. The action of $G_s^{m+2}$ on $X_s^{m+2}$ is free, and so $g^{(m+1)}$ is the same element
$g_I$ for all these pairs. By {eq}`eq-equal-elements-at-a-pair` it is also equal to $g^{(m)}$. So $g_I$ is an odd element of $G_s^m$, and

$$
\operatorname{dec}_{m+1,s}(w_{m+1})=[v_{m+1}]_s=g^{(m)}[w_{m+1}]_s=g_I[w_{m+1}]_s
$$ (eq-decoded-element-in-a-copy)

for all retained pairs with the source place in $I$. For a word $w'\in W_{m+1}$ the $(m+1)$-copies of type $w'$ in $I$ contain at most
$q_{m+2}/|W_{m+1}|$ integers, by {prf:ref}`prop-counting-locations`(3), because each of the $q_{m+1}$ locations $(w',t)$ belongs to at most
$q_{m+2}/(|W_{m+1}|q_{m+1})$ places of $I$. By {eq}`eq-decoded-element-in-a-copy` the source places in $I$ of the retained pairs belong to
copies of types $w'$ with $\operatorname{dec}_{m+1,s}(w')=g_I[w']_s$. So the set of the $u\in\mathcal{R}_n$ with $\lfloor u\rfloor\in I$ has
at most the length

$$
f_{m,s}(g_I)\,q_{m+2}=f_{m,s}(g_I)\,|I| .
$$ (eq-retained-length-in-a-copy)

The source places of all retained pairs lie in such copies $I$, which are disjoint subsets of $[0,h_n)$. The sum of
{eq}`eq-retained-length-in-a-copy` over them gives

$$
(1-\omega_n)h_n\leq h_n\max_If_{m,s}(g_I) .
$$

Let $n$ be so large that $\omega_n<\frac1{10}$. Then there is a copy $I$ with $f_{m,s}(g_I)\geq1-\omega_n>\frac9{10}$. Let $g_{m,s}=g_I$ for
such a copy. For different $g\in G_s^{m+1}$ the sets of the words $w'\in W_{m+1}$ with $\operatorname{dec}_{m+1,s}(w')=g[w']_s$ are
disjoint, because the action on $X_s^{m+1}$ is free. So $\sum_gf_{m,s}(g)\leq1$, and $f_{m,s}(g)\leq\omega_n<\frac1{10}$ for all $g\neq
g_{m,s}$. Hence $g_{m,s}$ is the only element $g\in G_s^{m+1}$ with $f_{m,s}(g)>\frac9{10}$. It is odd and belongs to $G_s^m$.

We apply {eq}`eq-retained-length-in-a-copy` once more, to the copies $I$ with $g_I\neq g_{m,s}$. The set of the $u\in\mathcal{R}_n$ whose
places belong to these copies has at most the length $\omega_nh_n$. So for all $u\in\mathcal{R}_n$ except a set of the length at most
$\omega_nh_n$

$$
g^{(m)}=g^{(m+1)}=g_{m,s}.
$$ (eq-elements-of-a-step)

*Successive stages.* The equation {eq}`eq-elements-of-a-step` holds for $m=n$ and for $m=n+1$ outside a set of the length at most
$\omega_nh_n$ in each case. If $\omega_n<\frac1{10}$, then there are $u\in\mathcal{R}_n$ for which it holds in both cases. For such a $u$

$$
g_{n,s}=g^{(n+1)}=g_{n+1,s}.
$$

The function $f_{m,s}$ depends only on $m$, $s$, and the map $\operatorname{dec}_{m+1,s}$, which is the same for all $n$. So the element
$g_{m,s}$ does not depend on the number $n\in\{m-1,m\}$ from which it was obtained. Hence $g_{m,s}=g_{m+1,s}$ for all large $m$. Let $g_s$
be the common value. It is odd, and it has the property (1). The property (2) follows from {eq}`eq-retained-pairs` and
{eq}`eq-elements-of-a-step` for $m=n$, because the sets of the exceptions have the lengths $\omega_nh_n+o(h_n)$. An element with the
property (1) is unique, because $f_{m,s}(g)>\frac9{10}$ holds for at most one $g\in G_s^{m+1}$.
:::

For the theorem we need the following simple facts on isomorphisms, which also allow one to replace the circular shift and the decoration by
isomorphic maps.

:::{prf:lemma} Inverses and products of isomorphic maps
:label: lem-inverses-and-products-of-isomorphic-maps

For $i=1,2$ let $R_i$ and $V_i$ be bijective maps of the probability spaces $(X_i,\mu_i)$ and $(Z_i,\zeta_i)$ such that $R_i$, $R_i^{-1}$,
$V_i$, and $V_i^{-1}$ are measurable and preserve the measures. Suppose that $R_1$ and $R_2$ are isomorphic modulo null sets, and that $V_1$
and $V_2$ are isomorphic modulo null sets.

1. The maps $R_1^{-1}$ and $R_2^{-1}$ are isomorphic modulo null sets.
1. The maps $R_1\times V_1$ and $R_2\times V_2$ are isomorphic modulo null sets, for the measures $\mu_1\otimes\zeta_1$ and
   $\mu_2\otimes\zeta_2$.
1. If $R_1$ and $R_2$ are ergodic, then they are Kakutani equivalent.
:::

:::{prf:proof}
By {prf:ref}`thm-isomorphism-by-almost-inverse-maps` there are measure-preserving maps $\theta\colon X_1\to X_2$ and $\theta'\colon X_2\to
X_1$ with $\theta'\theta(x)=x$ and $\theta(R_1x)=R_2\theta(x)$ for almost every $x\in X_1$, and $\theta\theta'(x)=x$ for almost every $x\in
X_2$. Let $\vartheta\colon Z_1\to Z_2$ and $\vartheta'\colon Z_2\to Z_1$ have the corresponding properties for $V_1$ and $V_2$.

(1) The map $R_1^{-1}$ preserves $\mu_1$. So $\theta(x)=\theta(R_1R_1^{-1}x)=R_2\theta(R_1^{-1}x)$ for almost every $x\in X_1$, and this
means $\theta(R_1^{-1}x)=R_2^{-1}\theta(x)$. The claim follows from {prf:ref}`thm-isomorphism-by-almost-inverse-maps`.

(2) The maps $\theta\times\vartheta$ and $\theta'\times\vartheta'$ are measure-preserving for the product measures
({prf:ref}`prop-rules-for-product-measures`(2)). They are inverse to each other almost everywhere, and $\theta\times\vartheta$ intertwines
$R_1\times V_1$ and $R_2\times V_2$ almost everywhere, because the preimage of a null set under a projection is a null set. Again
{prf:ref}`thm-isomorphism-by-almost-inverse-maps` gives the claim.

(3) The map that $R_i$ induces on the whole space $X_i$ is $R_i$, because all return times are $1$. So the condition of
{prf:ref}`def-kakutani-equivalence` holds with $A_1=X_1$ and $A_2=X_2$.
:::

:::{prf:theorem} A Kakutani equivalence gives a branch
:label: thm-branch-from-a-kakutani-equivalence

Let a word system of a tree $\mathcal{T}$ on $\mathbb{N}$ of unbounded height be given. Let $(\ell_n)$ be rapid for the parameters of the
word system and adapted to an admissible decoration $(Z,\zeta)$, $V$, $\beta$. Let $Y$, $S$, and $\lambda$, and the circular shift $\sigma$
with its measure $\nu$ belong to this word system and these repetitions. So the maps $S\times V$, $S^{-1}\times V$, $\sigma\times V$, and
$\sigma^{-1}\times V$ are ergodic for $\lambda\otimes\zeta$ and $\nu\otimes\zeta$, respectively
({prf:ref}`prop-products-with-decorations-are-ergodic`). If $S\times V$ and $S^{-1}\times V$ are Kakutani equivalent, or if $\sigma\times V$
and $\sigma^{-1}\times V$ are Kakutani equivalent, then $\mathcal{T}$ has an infinite branch.
:::

:::{prf:proof}
The maps $S^{\varepsilon}$ and $\sigma^\varepsilon$ with $\varepsilon\in\{1,-1\}$ are isomorphic modulo null sets
({prf:ref}`prop-cuts-of-circular-names`(2)). By {prf:ref}`lem-inverses-and-products-of-isomorphic-maps`(2) and (3) the maps
$S^\varepsilon\times V$ and $\sigma^\varepsilon\times V$ are Kakutani equivalent. Since Kakutani equivalence is transitive and symmetric
({prf:ref}`prop-kakutani-equivalence-is-an-equivalence-relation`), it suffices to consider a Kakutani equivalence of $S\times V$ and
$S^{-1}\times V$. Then {prf:ref}`lem-matching-from-an-isomorphism-of-induced-maps` gives a comparison, and
{prf:ref}`lem-stable-decoded-group-elements` gives an odd element $g_s\in G_s(\mathcal{T})$ for every $s\geq1$.

Let $s\geq1$. The property (2) of {prf:ref}`lem-stable-decoded-group-elements` holds for almost all pairs of $\gamma_n$, both for $s$ and
for $s+1$. Since $|\gamma_n|=h_n-o(h_n)$ by {prf:ref}`lem-matching-of-a-comparison` and {prf:ref}`lem-ratio-and-parity-of-a-comparison`, for
every large $n$ there is a pair for which both hold. Let $w,v\in W_{n+1}$ be the types of the $(n+1)$-copies that contain its two places.
Then

$$
[v]_s=g_s[w]_s\qquad\text{and}\qquad[v]_{s+1}=g_{s+1}[w]_{s+1},
$$

and we can take $n$ so large that $s+1\leq d_{n+1}$, $g_s\in G_s^{n+1}$, and $g_{s+1}\in G_{s+1}^{n+1}$. By
{prf:ref}`def-word-system-of-a-tree`(2) the class with the number $s$ that contains $g_{s+1}[w]_{s+1}$ is $\rho(g_{s+1})[w]_s$. Hence
$\rho(g_{s+1})[w]_s=[v]_s=g_s[w]_s$. Since $\rho(g_{s+1})\in G_s^{n+1}$, and since the action of this group on $X_s^{n+1}$ is free, we
obtain $\rho(g_{s+1})=g_s$. So the odd elements $g_s$ satisfy the condition in {prf:ref}`prop-coherent-odd-elements-and-branches`(2), and
$\mathcal{T}$ has an infinite branch.
:::

:::{prf:corollary} Branches and products with decorations
:label: cor-branches-and-products-with-decorations

Let a word system of a tree $\mathcal{T}$ on $\mathbb{N}$ of unbounded height be given, let $(\ell_n)$ be rapid for its parameters and
adapted to an admissible decoration $(Z,\zeta)$, $V$, $\beta$, and let $\sigma$ be the circular shift of this word system with the
repetitions $(\ell_n)$, with its measure $\nu$ ({prf:ref}`def-circular-shift`). Let $R$ and $V'$ be bijective maps of the probability spaces
$(X,\mu)$ and $(Z',\zeta')$ such that $R$, $R^{-1}$, $V'$, and $V'^{-1}$ are measurable and preserve the measures. Suppose that $R$ is
isomorphic modulo null sets to $\sigma$, and that $V'$ is isomorphic modulo null sets to $V$. Then the maps $R$, $R^{-1}$, $R\times V'$, and
$R^{-1}\times V'$ are ergodic for the measures $\mu$ and $\mu\otimes\zeta'$, respectively, and the following are equivalent:

- (a) the tree $\mathcal{T}$ has an infinite branch;
- (b) $R$ and $R^{-1}$ are isomorphic modulo null sets;
- (c) $R$ and $R^{-1}$ are Kakutani equivalent;
- (d) $R\times V'$ and $R^{-1}\times V'$ are isomorphic modulo null sets;
- (e) $R\times V'$ and $R^{-1}\times V'$ are Kakutani equivalent.

The equivalence of (a), (b), and (c) holds for all rapid sequences $(\ell_n)$, also if they are not adapted to a decoration.
:::

:::{prf:proof}
Let $\varepsilon\in\{1,-1\}$. By {prf:ref}`lem-inverses-and-products-of-isomorphic-maps` the map $R^\varepsilon$ is isomorphic modulo null
sets to $\sigma^\varepsilon$, and $R^\varepsilon\times V'$ is isomorphic modulo null sets to $\sigma^\varepsilon\times V$. The maps
$\sigma^\varepsilon$ and $\sigma^\varepsilon\times V$ are ergodic ({prf:ref}`thm-circular-shift-is-ergodic` and
{prf:ref}`prop-products-with-decorations-are-ergodic`), and so $R^\varepsilon$ and $R^\varepsilon\times V'$ are ergodic
({prf:ref}`prop-ergodicity-under-isomorphism`). Isomorphism modulo null sets and Kakutani equivalence are equivalence relations
({prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation` and
{prf:ref}`prop-kakutani-equivalence-is-an-equivalence-relation`), and isomorphic ergodic maps are Kakutani equivalent
({prf:ref}`lem-inverses-and-products-of-isomorphic-maps`(3)). So it suffices to prove the equivalence of the five statements for $R=\sigma$
and $V'=V$.

If (a) holds, then so does (b) by {prf:ref}`thm-branch-gives-isomorphism-with-the-inverse`. The statement (b) implies (d) by
{prf:ref}`lem-inverses-and-products-of-isomorphic-maps`(2), and (b) implies (c), and (d) implies (e) by
{prf:ref}`lem-inverses-and-products-of-isomorphic-maps`(3). {prf:ref}`thm-branch-from-a-kakutani-equivalence` says that (e) implies (a).

It remains to show that (c) implies (a) for every rapid sequence $(\ell_n)$. The space $\{z\}$ with one point and its identity map $V_0$
form an admissible decoration whose discrepancies are $0$ ({prf:ref}`prop-examples-of-admissible-decorations`(1)). So every sequence of
repetitions is adapted to it. The bijection $(x,z)\mapsto x$ is an isomorphism from $\sigma^\varepsilon\times V_0$ to $\sigma^\varepsilon$.
Hence (c) implies that $\sigma\times V_0$ and $\sigma^{-1}\times V_0$ are Kakutani equivalent, and
{prf:ref}`thm-branch-from-a-kakutani-equivalence` for this decoration gives (a).
:::

So for a tree without infinite branches the products of the circular shift and of its inverse with the same admissible decoration are not
Kakutani equivalent, if the repetitions are rapid and adapted to the decoration. This holds also for decorations with a positive entropy,
such as the shift of a fair coin, although the entropy of the circular shift itself is $0$
({prf:ref}`prop-circular-shift-has-entropy-zero`).

% history

The equivalence relation of {prf:ref}`def-kakutani-equivalence` is due to Kakutani, who introduced the transformations that are induced on
sets of positive measure and stated, without giving the proof, that the relation is transitive (Lemma 4 and the text after it, and Lemma 6,
p. 638 of {cite}`Kakutani1943`). Foreman, Rudolph, and Weiss attached to a tree an ergodic transformation that is isomorphic to its inverse
if and only if the tree has an infinite branch (Theorem 7, pp. 1538–1539 of {cite}`ForemanRudolphWeiss2011`), and concluded that the set of
the pairs of isomorphic ergodic transformations is a complete analytic set, and so not a Borel set (Corollary 8, p. 1539 of
{cite}`ForemanRudolphWeiss2011`).

Gerber and Kunde proved the corresponding result for Kakutani equivalence, also for diffeomorphisms of the disk, the annulus, and the torus
that preserve the area, and for real-analytic diffeomorphisms of the torus (Proposition 25 and Theorems 26 and 27, p. 19, of the arXiv
version of {cite}`GerberKunde2025`). For their words they first show that an equivalence of the transformation with its inverse is even,
which means that it comes from sets of the same measure (Definition 66, p. 55, and Proposition 69, p. 56, of the arXiv version of
{cite}`GerberKunde2025`). Then they approximate the equivalence by finite codes, for which they use a method of Ornstein, Rudolph, and Weiss
(pp. 56–57 of the arXiv version of {cite}`GerberKunde2025`), and find for each $s$ a unique element of odd parity of the group with the
number $s$. These elements form a coherent sequence, and so the tree has an infinite branch (Lemma 76, p. 65, and p. 67 of the arXiv version
of {cite}`GerberKunde2025`). The same steps are carried out for circular systems (Section 10.5, pp. 76–78 of the arXiv version of
{cite}`GerberKunde2025`). The locators for this paper refer to version 2 of arXiv:2109.06086.

The multiplication by a further transformation occurs in two later preprints of Gerber and Kunde. In the first one they show, for their
circular systems, that the products of the system and of its inverse with the Bernoulli shift of a fair coin are not Kakutani equivalent if
the tree has no infinite branch (Proposition 29, p. 33, of version 1 of arXiv:2307.13823 of {cite}`GerberKunde2023`). In the second one the
further transformation is a homeomorphism of a compact metric space that is uniquely ergodic and totally ergodic and has a finite generating
partition whose boundaries are null sets. The parameters of the circular systems are chosen after this homeomorphism (Proposition 17, p. 17,
of version 1 of arXiv:2509.09003 of {cite}`GerberKunde2025Mixing`).

The theorem of this page is from a preprint of Lupini of December 2026, which has not been refereed (Theorem 4.1, p. 13 of
{cite}`LupiniFiveTorus2026`). There the further transformation is the shift of a fair coin, a homeomorphism all of whose positive powers are
uniquely ergodic, or the identity of one point, and one argument is given for all of them. The words that a returning point of the first
system finds in the second one are predicted by functions of finite windows, and one matching of two long orbits is considered at four
successive stages of the construction (Section 4.1, pp. 14–16 of {cite}`LupiniFiveTorus2026`). That the two sets have the same measure is
not shown before but is read off from this matching (Section 4.3, p. 18 of {cite}`LupiniFiveTorus2026`).

This page follows that argument and differs from it in the following points. Decorations are defined by the ergodicity of their powers and
by a finite generating partition, and the choice of the repetitions is expressed by the discrepancy of the names, where the preprint divides
a run into finitely many parts and compares the distribution of the names in each part with the expected one. The ergodicity of the products
is proved by an estimate for an invariant set, where the preprint proves that averages converge. The data and the estimates that the
matching needs are collected in {prf:ref}`def-comparison-of-orbits`, and the rule for the letters, the equality of the indices, and the
statement on the ratio and the parity are separate lemmas.
