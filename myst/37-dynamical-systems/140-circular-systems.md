(sec-circular-systems)=
# Circular systems

A circular system is a measure-preserving shift whose sequences are composed of finite words, stage by stage: each word of the next stage
consists of long runs of repeated words of the stage before it, and two additional letters, the spacers, separate these runs. The numbers of
the spacers at the two ends of a run follow the order in which a rational rotation of the circle visits the arcs of an equal division.

For example, let $x$ and $y$ be letters, and let $\mathsf b$ and $\mathsf e$ be the spacers. The words $xy$ and $yx$ become $\mathsf
bxx\mathsf byy$ and $\mathsf byy\mathsf bxx$. At the next stage these two words of length $6$ take the place of the letters, and there are
six different ways to distribute the spacers. If $v$ and $w$ are the two words, then $vw$ becomes the concatenation of the words $\mathsf
b^{6-i}vv\mathsf e^i\,\mathsf b^{6-i}ww\mathsf e^i$ for $i=0,1,\dots,5$, a word of length $216$.

The words with which the construction begins can be chosen freely, and here they are the words that are attached to a tree on
[](#sec-words-with-group-actions-attached-to-a-tree). The numbers of the repetitions are a further datum. Each of them is chosen last in its
step, and it can be as large as one needs.

This page contains, as its main results, the lower bounds for the insertion-deletion distance of long factors of two different circular
words ({prf:ref}`prop-separation-of-circular-words`); the existence and the uniqueness of the invariant measure
({prf:ref}`thm-measure-of-a-circular-system`) and its ergodicity ({prf:ref}`thm-circular-shift-is-ergodic`); the fact that the division of a
sequence into words can be read off the sequence ({prf:ref}`prop-cuts-of-circular-names`); the entropy of the system, which is zero
({prf:ref}`prop-circular-shift-has-entropy-zero`); and the theorem that the circular shift of a tree with an infinite branch is isomorphic
to its inverse ({prf:ref}`thm-branch-gives-isomorphism-with-the-inverse`).

It also contains the definitions of uniform construction sequences and sequences of repetitions
({prf:ref}`def-uniform-construction-sequence`), of the circular operator ({prf:ref}`def-circular-operator`), of rapid repetitions and scales
({prf:ref}`def-rapid-repetitions`), of locations ({prf:ref}`def-locations-in-circular-words`), of the space of a circular system
({prf:ref}`def-space-of-a-circular-system`), and of the circular shift ({prf:ref}`def-circular-shift`); the first circular words
({prf:ref}`ex-first-circular-words`); the numbers of the spacers ({prf:ref}`prop-spacers-of-circular-words`); the choice of repetitions that
depend on a tree ({prf:ref}`prop-choice-of-repetitions`); an estimate of the scales ({prf:ref}`lem-scales-of-circular-words`); the
distribution of the locations ({prf:ref}`prop-counting-locations`); the properties of the copies and of the name of a point
({prf:ref}`lem-copies-and-names`); the frequencies of words ({prf:ref}`prop-frequencies-in-circular-words`); a criterion for maps into a
circular system ({prf:ref}`prop-maps-into-a-circular-system`); and the behaviour of the locations under a reflection
({prf:ref}`lem-reflected-locations`).

**Conventions.** Words over a set $X$, their length $|w|$, their concatenation, and the reversal $w^R$ are those of
{prf:ref}`def-formal-language`. The $i$-th letter of a word stands at its *place* $i$. A map $f\colon X\to Y$ is applied to a word over $X$
letter by letter. Factors and the normalised insertion-deletion distance $\bar f$ are those of {prf:ref}`def-insertion-deletion-distance`.
Trees and the space $\mathrm{Tr}_\infty$ of the trees on $\mathbb{N}=\{0,1,2,\dots\}$ of unbounded height are those of {prf:ref}`def-tree`
and {prf:ref}`def-space-of-trees`. For a tree of unbounded height the nodes $\sigma_n$, the numbers $d_n$ and $r(s)$, the groups $G_s^n$,
and the maps $\rho$ are those of {prf:ref}`def-groups-of-a-finite-tree`, and for a word system of the tree the sets $W_n$ and $X_s^n$, the
classes $[w]_s$, the actions of the groups $G_s^n$, and the numbers $k_n$ are those of {prf:ref}`def-word-system-of-a-tree`. The shift
$\sigma$ on a space $A^{\mathbb{Z}}$ of two-sided sequences, with $(\sigma x)_n=x_{n+1}$, has no index and must not be confused with a node
$\sigma_n$. The number of elements of a finite set $X$ is $|X|$. Finite sets have the discrete topology, products have the product topology,
and topological spaces have the $\sigma$-algebra of their Borel sets. Empty sums are $0$, and empty products are $1$.

(sec-circular-operator)=
## The circular operator

:::{prf:definition} Uniform construction sequence
:label: def-uniform-construction-sequence

A *uniform construction sequence* consists of finite nonempty sets $W_0,W_1,\dots$ and integers $k_0,k_1,\ldots\geq1$ such that for every
$n\geq0$ the elements of $W_{n+1}$ are words of length $k_n$ over $W_n$, and every element of $W_n$ stands at exactly $k_n/|W_n|$ places of
every element of $W_{n+1}$. For $0\leq m\leq n$ the *expansion* $w^{(m)}$ of $w\in W_n$ is the following word over $W_m$. If $n=m$, then
$w^{(m)}=w$, a word of one letter. If $n>m$ and $w=w_1\cdots w_k$ with $k=k_{n-1}$ and $w_a\in W_{n-1}$, then $w^{(m)}=w_1^{(m)}\cdots
w_k^{(m)}$. So the length of $w^{(m)}$ is $k_mk_{m+1}\cdots k_{n-1}$.

A *sequence of repetitions* is a sequence $(\ell_n)_{n\geq0}$ of integers $\ell_n\geq2$ with $\sum_{n\geq0}1/\ell_n<\infty$.
:::

The sets $W_n$ and the numbers $k_n$ of a word system of a tree form a uniform construction sequence by the properties (1), (3), and (5) in
{prf:ref}`def-word-system-of-a-tree`, and its expansions are those of {prf:ref}`def-expansion-of-words`. The definitions of this section
need only the uniformity, and the classes and the actions become important in [](#sec-separation-of-circular-words) and
[](#sec-branches-and-inverses-of-circular-shifts).

:::{prf:definition} Circular operator
:label: def-circular-operator

Let $(W_n)$ and $(k_n)$ form a uniform construction sequence, and let $(\ell_n)$ be a sequence of repetitions. Let $\mathsf b$ and $\mathsf
e$ be two different objects that are not in $W_0$. They are the *spacers*. Let $A=W_0\cup\{\mathsf b,\mathsf e\}$.

1. Let $q_0=1$ and $u_0=0$, and for $n\geq0$ let

   $$
     q_{n+1}=k_n\ell_nq_n^2,\qquad u_{n+1}=u_nk_n\ell_nq_n+1,\qquad L_n=k_n\ell_nq_n .
   $$ (eq-circular-recursion)
1. The integers $u_n$ and $q_n$ have no common prime divisor. This holds for $n=0$, and a prime divisor of $q_{n+1}=L_nq_n$ divides $L_n$
   and so does not divide $u_{n+1}=u_nL_n+1$. So for $0\leq i<q_n$ there is exactly one number $j_i^n\in\{0,1,\dots,q_n-1\}$ with

   $$
     u_n\,j_i^n\equiv i\pmod{q_n},
   $$ (eq-circular-residues)

   and $i\mapsto j_i^n$ is a permutation of $\{0,1,\dots,q_n-1\}$. If $n$ is fixed, we write $j_i$ for $j_i^n$.
1. The *circular words* $c_n(w)$ with $w\in W_n$ are the following words over $A$. For $w\in W_0$ let $c_0(w)=w$. For $w=w_1\cdots
   w_{k_n}\in W_{n+1}$ with $w_a\in W_n$ let

   $$
     c_{n+1}(w)=\prod_{i=0}^{q_n-1}\;\prod_{a=1}^{k_n}\;\mathsf b^{q_n-j_i}\,c_n(w_a)^{\ell_n-1}\,\mathsf e^{j_i},
   $$ (eq-circular-operator)

   where the products are concatenations in the order of increasing indices, so that $i$ increases after $a$ has run through all its values.
   The *circular operator* is the passage from the words $c_n(w_1),\dots,c_n(w_{k_n})$ to the word {eq}`eq-circular-operator`.
1. In {eq}`eq-circular-operator` the factor for $i$ and $a$ is the *packet* $(i,a)$, the factor $c_n(w_a)^{\ell_n-1}$ in it is its *run*,
   and the product of the packets $(i,1),\dots,(i,k_n)$ is *subsection* $i$ of $c_{n+1}(w)$. By induction the length of $c_n(w)$ is $q_n$.
   Indeed, a packet consists of $q_n$ spacers and $\ell_n-1$ words of length $q_n$, and so it has the length $\ell_nq_n$. A subsection has
   the length $L_n$, and $c_{n+1}(w)$ has the length $q_nL_n=q_{n+1}$.
:::

The numbers $j_i^n$ have the following meaning. The rotation $z\mapsto z+u_n/q_n$ of $\mathbb{R}/\mathbb{Z}$ permutes the arcs
$[i/q_n,(i+1)/q_n)$ with $0\leq i<q_n$, and $j_i^n$ is the least number of steps that take the arc with the index $0$ to the arc with the
index $i$.

:::{prf:example} The first circular words
:label: ex-first-circular-words

Let $W_0=\{x,y\}$, $W_1=\{xy,yx\}$, and $W_2=\{vw,wv\}$ with $v=xy$ and $w=yx$. So $k_0=k_1=2$, and every letter stands at exactly one place
of every word of the next set. Let $\ell_0=\ell_1=3$. Since $q_0=1$ and $j_0^0=0$, we obtain

$$
c_1(v)=\mathsf bxx\mathsf byy,\qquad c_1(w)=\mathsf byy\mathsf bxx,\qquad q_1=6,\qquad u_1=1 .
$$

So $j_i^1=i$ for $0\leq i<6$, and

$$
c_2(vw)=\prod_{i=0}^5\mathsf b^{6-i}\,c_1(v)\,c_1(v)\,\mathsf e^i\;\mathsf b^{6-i}\,c_1(w)\,c_1(w)\,\mathsf e^i .
$$

Each of the $12$ packets has $18$ letters, and $q_2=2\cdot3\cdot6^2=216$. The word begins with seven letters $\mathsf b$ and ends with five
letters $\mathsf e$. At the next stage $u_2=u_1k_1\ell_1q_1+1=37$, and the order of the residues is not the natural one any more. For
example, $j_1^2=181$, because $37\cdot181=31\cdot216+1$.
:::

:::{prf:proposition} Spacers of circular words
:label: prop-spacers-of-circular-words

Let a uniform construction sequence and a sequence of repetitions be given, and let the notation be that of
{prf:ref}`def-circular-operator`. Let $B_0=E_0=0$, and for $n\geq0$ let

$$
B_{n+1}=B_n+q_n,\qquad E_{n+1}=E_n+j_{q_n-1}^n .
$$ (eq-numbers-of-end-spacers)

1. For $n\geq0$ we have $q_{n+1}\geq2q_n$, the map $c_n$ is injective, $j_0^n=0$, and

   $$
     j_i^n+j_{q_n-1-i}^n\equiv j_{q_n-1}^n\pmod{q_n}\qquad(0\leq i<q_n).
   $$
1. For $n\geq0$ and $w\in W_n$ we have $c_n(w)=\mathsf b^{B_n}z\,\mathsf e^{E_n}$, where the word $z$ begins and ends with a letter of
   $W_0$. The set of the places of $c_n(w)$ at which there is a letter of $W_0$ is the same for all $w\in W_n$, and it has
   $\prod_{i<n}k_i(\ell_i-1)q_i$ elements.
1. We have $0\leq E_n<q_n$, $E_{n+1}<2q_n$, and $B_{n+1}=q_0+q_1+\dots+q_n<2q_n$ for $n\geq0$. Moreover $E_1=0$, and $E_{n+1}>E_n$ for
   $n\geq1$.
1. Let $n\geq2$ and $w\in W_n$. If no letter of $W_0$ stands between two places of $c_n(w)$ with letters of $W_0$, then there are fewer than
   $B_n$ letters $\mathsf b$ or fewer than $E_n$ letters $\mathsf e$ between these two places.
:::

:::{prf:proof}
(1) We have $q_{n+1}=k_n\ell_nq_n^2\geq2q_n$. The map $c_0$ is injective. If $c_n$ is injective, then so is $c_{n+1}$, because the first
word $c_n(w_a)$ in the run of the packet $(0,a)$ stands at places of $c_{n+1}(w)$ that do not depend on $w$, and it determines $w_a$. Since
$u_n\cdot0\equiv0$, we have $j_0=0$. Finally

$$
u_n(j_i+j_{q_n-1-i})\equiv i+(q_n-1-i)=q_n-1\equiv u_nj_{q_n-1}\pmod{q_n},
$$

and $u_n$ is invertible modulo $q_n$.

(2) This holds for $n=0$. Suppose that it holds for $n$, and let $w=w_1\cdots w_k\in W_{n+1}$ with $k=k_n$. By {eq}`eq-circular-operator`
and $j_0=0$ the word $c_{n+1}(w)$ begins with $\mathsf b^{q_n}c_n(w_1)$, and it ends with $c_n(w_k)\mathsf e^{j_{q_n-1}}$. So it has the
asserted form. The places of the runs do not depend on $w$. There are $k_nq_n$ packets, each run consists of $\ell_n-1$ words $c_n(w_a)$,
and the places of the letters of $W_0$ in $c_n(w_a)$ do not depend on $w_a$.

(3) By (1) we have $q_i\leq2^{i-n}q_n$ for $i\leq n$, and so $q_0+\dots+q_n<2q_n$. Since $E_0=0<1=q_0$, and since $E_n<q_n$ implies
$E_{n+1}=E_n+j_{q_n-1}<2q_n\leq q_{n+1}$, the inequalities for $E_n$ and $E_{n+1}$ hold for all $n$. We have $E_1=j_0^0=0$. If $n\geq1$,
then $q_n\geq2$, and so $u_n\cdot0$ is not congruent to $q_n-1$. Hence $j_{q_n-1}^n\neq0$ and $E_{n+1}>E_n$.

(4) A *gap* of a word over $A$ is a factor between two places with letters of $W_0$ such that all letters of this factor are spacers. We
show by induction on $n\geq0$ that a gap of $c_n(w)$ contains at most $B_n$ letters $\mathsf b$, and that it contains fewer than $E_n$
letters $\mathsf e$ if $n\geq2$ and it contains exactly $B_n$ letters $\mathsf b$. This proves (4). The word $c_0(w)$ has one letter and no
gap. Let the assertion hold for $n$, and let $w=w_1\cdots w_{k_n}\in W_{n+1}$. By {eq}`eq-circular-operator` and (2) every gap of
$c_{n+1}(w)$ is of one of the following three kinds.

- It is a gap of one of the factors $c_n(w_a)$. Then it contains at most $B_n$ letters $\mathsf b$, and $B_n<B_{n+1}$.
- It lies between two successive factors $c_n(w_a)$ of the same run. Then it is $\mathsf e^{E_n}\mathsf b^{B_n}$, and again $B_n<B_{n+1}$.
- It lies between the run of a packet $(i,a)$ and the run of the next packet $(i',a')$. Then it is $\mathsf e^{E_n+j_i}\mathsf
  b^{q_n-j_{i'}+B_n}$, and it contains at most $q_n+B_n=B_{n+1}$ letters $\mathsf b$. If it contains exactly $B_{n+1}$ of them, then
  $j_{i'}=0$, and so $i'=0$. The packet $(i,a)$ is an earlier one, and so $i=0$ and $j_i=0$. Then the gap contains exactly $E_n$ letters
  $\mathsf e$, and $E_n<E_{n+1}$ if $n\geq1$ by (3).

So the assertion holds for $n+1$.
:::

The numbers $B_n$ and $E_n$ belong to the notation of the whole page.

:::{prf:definition} Rapid repetitions and scales
:label: def-rapid-repetitions

Let $(p_n)$, $(b_n)$, $(R_n)$, and $(e_n)$ be parameters of word systems.

1. A sequence $(\ell_n)_{n\geq0}$ of integers $\ell_n\geq2$ is *rapid* for these parameters if

   $$
     \sqrt{\ell_n}\geq10^3\max\big(R_{n+2},\,\ell_{n-1},\,2^{n+1}\big)\qquad\text{for all }n\geq0,\text{ where }\ell_{-1}=1 .
   $$ (eq-rapid-repetitions)

   Then $1/\ell_j\leq10^{-6}4^{-j-1}$ for $j\geq0$, and so

   $$
     \sum_{j\geq n}\frac1{\ell_j}\leq10^{-6}\,4^{-n}\qquad(n\geq0).
   $$ (eq-tail-of-rapid-repetitions)

   In particular a rapid sequence is a sequence of repetitions.
1. Let a word system of a tree of unbounded height with these parameters be given, let $(\ell_n)$ be rapid for them, and let $q_n$ be the
   lengths of the circular words. The *scales* are the integers

   $$
     D_1=R_1,\qquad D_{n+1}=\left\lfloor\frac{q_n}{\sqrt{\ell_{n-1}}}\right\rfloor\quad(n\geq1).
   $$
:::

The bound for $\ell_n$ in {eq}`eq-rapid-repetitions` depends only on the parameters, which are fixed for all stages in advance, and on
$\ell_{n-1}$.

:::{prf:lemma} Size of the scales
:label: lem-scales-of-circular-words

Let a word system of a tree of unbounded height be given, let $(\ell_n)$ be rapid for its parameters, and let $D_n$ with $n\geq1$ be the
scales. Then the following holds for every $n\geq1$.

1. $D_n\geq R_n$. In particular $D_n$ is positive, and $D_n\to\infty$ for $n\to\infty$.
1. $q_{n+1}/D_{n+1}\geq L_n\sqrt{\ell_{n-1}}\geq2L_n$.
:::

:::{prf:proof}
(1) We have $D_1=R_1$. Let $n\geq1$. By {eq}`eq-circular-recursion` and {eq}`eq-rapid-repetitions`

$$
\frac{q_n}{\sqrt{\ell_{n-1}}}=k_{n-1}\sqrt{\ell_{n-1}}\,q_{n-1}^2\geq\sqrt{\ell_{n-1}}\geq10^3R_{n+1}.
$$

Since $R_{n+1}$ is an integer, $D_{n+1}\geq10^3R_{n+1}$. The numbers $R_n$ tend to $\infty$ by
{prf:ref}`lem-size-of-word-system-parameters`(2).

(2) By (1) we have $0<D_{n+1}\leq q_n/\sqrt{\ell_{n-1}}$. Since $q_{n+1}=L_nq_n$, it follows that $q_{n+1}/D_{n+1}\geq
L_n\sqrt{\ell_{n-1}}$, and $\sqrt{\ell_{n-1}}\geq2$ by {eq}`eq-rapid-repetitions`.
:::

The applications need further lower bounds for the repetitions, which depend on the words. So, if the word system varies with the tree, then
the repetitions have to vary with it. The following proposition says that this can be done in such a way that every finite part of the
construction is determined by finitely many nodes. The additional lower bounds in it are the numbers $\Phi_n$. Finitely many families of
such bounds can be replaced by their maximum.

:::{prf:proposition} Choice of the repetitions
:label: prop-choice-of-repetitions

Let parameters $(p_n)$, $(b_n)$, $(R_n)$, and $(e_n)$ of word systems be given, and let every tree $\mathcal{T}\in\mathrm{Tr}_\infty$ have
the word system that is assigned to it in {prf:ref}`thm-word-systems-of-trees-exist`. Let $\mathsf b$ and $\mathsf e$ be two fixed spacers.
For every $n\geq0$ let $\Phi_n$ be a function that assigns a real number $\Phi_n(\mathcal{T};\ell_0,\dots,\ell_{n-1})$ to every
$\mathcal{T}\in\mathrm{Tr}_\infty$ and all integers $\ell_0,\dots,\ell_{n-1}\geq2$. Suppose that

$$
\Phi_n(\mathcal{T};\ell_0,\dots,\ell_{n-1})=\Phi_n(\mathcal{T}';\ell_0,\dots,\ell_{n-1})
$$

for all $\ell_0,\dots,\ell_{n-1}\geq2$ whenever $\sigma_i(\mathcal{T})=\sigma_i(\mathcal{T}')$ for all $i\leq n+1$. Then one can assign to
every $\mathcal{T}\in\mathrm{Tr}_\infty$ a sequence $(\ell_n(\mathcal{T}))_{n\geq0}$ of integers such that the following holds.

1. For every $\mathcal{T}\in\mathrm{Tr}_\infty$ the sequence $(\ell_n(\mathcal{T}))$ is rapid for the parameters, and

   $$
     \ell_n(\mathcal{T})\geq\Phi_n\big(\mathcal{T};\ell_0(\mathcal{T}),\dots,\ell_{n-1}(\mathcal{T})\big)\qquad(n\geq0).
   $$
1. Let $n\geq0$, and let $\mathcal{T},\mathcal{T}'\in\mathrm{Tr}_\infty$ with $\sigma_i(\mathcal{T})=\sigma_i(\mathcal{T}')$ for all $i\leq
   n+1$. Then the numbers $\ell_i$ with $i\leq n$, the numbers $q_i$, $u_i$, $B_i$, and $E_i$ and the maps $c_i$ with $i\leq n+1$, and the
   scales $D_i$ with $1\leq i\leq n+1$ are the same for $\mathcal{T}$ and $\mathcal{T}'$.

In particular the objects in (2) are locally constant functions of $\mathcal{T}\in\mathrm{Tr}_\infty$ for every $n$.
:::

:::{prf:proof}
Let $\ell_n(\mathcal{T})$ be defined by recursion on $n$ as the least integer $\ell\geq2$ with

$$
\sqrt\ell\geq10^3\max\big(R_{n+2},\,\ell_{n-1}(\mathcal{T}),\,2^{n+1}\big),\qquad
\ell\geq\Phi_n\big(\mathcal{T};\ell_0(\mathcal{T}),\dots,\ell_{n-1}(\mathcal{T})\big),
$$

where $\ell_{-1}(\mathcal{T})=1$. Then (1) holds. Let $\mathcal{T}$ and $\mathcal{T}'$ be as in (2). By induction on $i$ the numbers
$\ell_i$ with $i\leq n$ are the same for both trees, because $\Phi_i$ depends on the tree only through $\sigma_0,\dots,\sigma_{i+1}$. By
{prf:ref}`thm-word-systems-of-trees-exist`, applied with $n+1$ in the place of $n$, the sets $W_i$ with $i\leq n+1$ and the numbers $k_i$
with $i\leq n$ are the same for both trees. By {eq}`eq-circular-recursion`, {eq}`eq-circular-residues`, {eq}`eq-circular-operator`, and
{eq}`eq-numbers-of-end-spacers` the numbers $q_i$, $u_i$, $B_i$, and $E_i$ and the maps $c_i$ with $i\leq n+1$ are determined by these sets
and numbers and by $\ell_0,\dots,\ell_n$, and so are the scales $D_i$ with $1\leq i\leq n+1$. The last assertion follows from
{prf:ref}`prop-stages-of-a-tree`(4).
:::

Hence the choices in the construction of the circular words of a tree $\mathcal{T}\in\mathrm{Tr}_\infty$ are made in the following order.

1. The parameters $p_n$, $b_n$, $R_n$, and $e_n$ are chosen for all $n$ before the tree is given. Therefore $R_{n+2}$ is known when $\ell_n$
   is chosen, although $R_{n+2}$ bounds words of a later stage. All objects that do not depend on the tree, such as a second
   measure-preserving map with which a circular system is to be multiplied, are also fixed at this point.
1. In the step from $n$ to $n+1$ the word system is continued first. By {prf:ref}`thm-word-systems-of-trees-exist` the number $k_n$, the set
   $W_{n+1}$, its classes, and the actions on them depend only on the nodes $\sigma_0,\dots,\sigma_{n+1}$. They do not depend on any of the
   repetitions.
1. Next come the objects that are made from $W_{n+1}$, $k_n$, and the numbers and words of the stage $n$, and so may depend on
   $\ell_0,\dots,\ell_{n-1}$. They must not depend on $\ell_n$. They determine the lower bounds $\Phi_n$.
1. The number $\ell_n$ is chosen last, above the bounds in {eq}`eq-rapid-repetitions` and above all the bounds $\Phi_n$.
1. Now $q_{n+1}$, $u_{n+1}$, and $c_{n+1}$ are given by {eq}`eq-circular-recursion` and {eq}`eq-circular-operator`.

(sec-separation-of-circular-words)=
## Separation

Two words of a word system that belong to different classes have only short common subsequences, compared with their length, and for two
different words of the same class there is still a positive lower bound for the distance. The circular operator repeats the words of the
stage before very often, so that a long factor of a packet contains many complete repetitions, and it adds few spacers. Therefore a lower
bound for the distance of the circular words of one stage and a lower bound for the distance of the words of the next stage give together a
lower bound for the circular words of the next stage, which is the product of the two bounds up to a small loss.

:::{prf:proposition} Separation of circular words
:label: prop-separation-of-circular-words

Let a word system of a tree of unbounded height with the parameters $(p_n)$, $(b_n)$, $(R_n)$, and $(e_n)$ be given, and let $(\ell_n)$ be
rapid for these parameters. Let $c_n(w)$ be the circular words, $q_n$ their lengths, and $D_n$ the scales. Let $\alpha_1=1/2$, and let
$\alpha_s=b_{r(s)-1}/2$ for $s\geq2$, where $r(s)$ is the least $n$ with $d_n\geq s$. So $\alpha_s>0$ for all $s\geq1$.

1. Let $n\geq1$, and let $v,w\in W_n$ with $v\neq w$. Then $\bar f(x,y)>b_n$ for every factor $x$ of $c_n(v)$ and every factor $y$ of
   $c_n(w)$ with $|x|\geq q_n/D_n$ and $|y|\geq q_n/D_n$.
1. Let $s\geq1$ and $n\geq r(s)$, and let $v,w\in W_n$ with $[v]_s\neq[w]_s$. Then $\bar f(x,y)>\alpha_s$ for every factor $x$ of $c_n(v)$
   and every factor $y$ of $c_n(w)$ with $|x|\geq q_n/D_n$ and $|y|\geq q_n/D_n$.
1. The assertions (1) and (2) hold also for the reversed words $c_n(v)^R$ and $c_n(w)^R$ in the place of $c_n(v)$ and $c_n(w)$.
:::

:::{prf:proof}
By {prf:ref}`prop-stages-of-a-tree`(1) we have $r(s)\geq1$ and $d_1=1$, and so $r(1)=1$ and $r(s)\geq2$ for $s\geq2$. So $\alpha_s$ is
defined and positive. By {prf:ref}`lem-size-of-word-system-parameters`(2) and {eq}`eq-parameters-of-word-systems` we have
$R_n\geq3\cdot10^5p_n$, $R_n\geq10^5/b_n$, and $R_{n+1}\geq10R_n$ for $n\geq1$. By {prf:ref}`prop-uniform-distribution-of-old-words`(1) we
have $k_n\geq100R_{n+1}^3H_n$ for $n\geq0$. We use these inequalities and {eq}`eq-rapid-repetitions` without further mention.

*The first stage.* Let $v,w\in W_1$ with $v\neq w$, and let $x$ and $y$ be factors of $c_1(v)$ and $c_1(w)$ of length at least
$q_1/D_1=k_0\ell_0/R_1$. For $v=v_1\cdots v_{k_0}$ the word $c_1(v)$ is the concatenation of the packets $\mathsf bv_a^{\ell_0-1}$ of length
$\ell_0$. Let $\hat x$ be the concatenation of the packets of $c_1(v)$ that have a place in common with $x$, and let $\hat y$ be the
corresponding word for $c_1(w)$ and $y$. Then $x$ and $y$ arise from $\hat x$ and $\hat y$ by the deletion of fewer than $4\ell_0$ letters,
and {prf:ref}`lem-distance-after-deleting-letters`(3) yields

$$
\bar f(x,y)\geq\bar f(\hat x,\hat y)-\frac{4\ell_0}{2k_0\ell_0/R_1}=\bar f(\hat x,\hat y)-\frac{2R_1}{k_0}.
$$

We delete the letters $\mathsf b$ from $\hat x$ and $\hat y$. They are the $\ell_0$-th part of all letters. By
{prf:ref}`lem-distance-after-deleting-letters`(2) this costs at most $2/\ell_0$. What remains are the words that arise from a factor $x_0$
of $v$ and a factor $y_0$ of $w$ when every letter is repeated $\ell_0-1$ times. By {prf:ref}`prop-distance-of-repeated-letters`(3) their
distance is $\bar f(x_0,y_0)$. So

$$
\bar f(x,y)\geq\bar f(x_0,y_0)-\frac{2R_1}{k_0}-\frac2{\ell_0}\geq\bar f(x_0,y_0)-\frac1{50p_1},
$$

because $2R_1/k_0\leq1/(50R_1^2)$ and $2/\ell_0\leq2\cdot10^{-6}/R_2^2$ are smaller than $1/(100p_1)$. The lengths of $x_0$ and $y_0$ are at
least $k_0/R_1$. Therefore {prf:ref}`lem-separation-of-prewords` with $n=0$ applies to them. Its item (3) gives

$$
\bar f(x,y)>\frac{0.95}{p_1}-\frac{0.02}{p_1}>\frac1{3p_1}=b_1 ,
$$ (eq-first-circular-separation)

and if $[v]_1\neq[w]_1$, then its item (2) gives

$$
\bar f(x,y)>0.98-\frac{0.02}{p_1}>0.97 .
$$ (eq-first-circular-separation-of-classes)

*The step from $n$ to $n+1$.* Let $n\geq1$, let $\eta\colon W_n\to\Lambda$ be a map to a set $\Lambda$, let $v,w\in W_{n+1}$, and let
$h,h'\in[0,1]$ be real numbers with the following two properties.

- (i) If $z,z'\in W_n$ with $\eta(z)\neq\eta(z')$, then $\bar f(x,y)\geq h$ for all factors $x$ of $c_n(z)$ and $y$ of $c_n(z')$ of length
  at least $q_n/D_n$.
- (ii) We have $\bar f(\eta(x),\eta(y))\geq h'$ for all factors $x$ of $v$ and $y$ of $w$ of length at least $k_n/R_{n+1}$.

We claim that

$$
\bar f(x,y)\geq hh'\Big(1-\frac5{R_n}\Big)-\frac{10^{-3}}{R_{n+1}}
$$ (eq-circular-separation-step)

for all factors $x$ of $c_{n+1}(v)$ and $y$ of $c_{n+1}(w)$ of length at least $q_{n+1}/D_{n+1}$, provided that the right-hand side is not
negative. Let

$$
\begin{aligned}
h_1&=h\Big(1-\frac4{D_n}\Big)-\frac2{\sqrt{\ell_n}},\\
h_2&=h_1\Big(h'-\frac2{\sqrt{\ell_n}}\Big)-\frac{2R_{n+1}}{k_n},\\
\delta&=\frac4{\sqrt{\ell_n}}+\frac{2R_{n+1}}{k_n}.
\end{aligned}
$$

Since $\sqrt{\ell_n}\geq10^4R_{n+1}$ and $k_n\geq100R_{n+1}^3$, we have $\delta\leq10^{-3}/R_{n+1}$. By
{prf:ref}`lem-scales-of-circular-words`(1) we have $D_n\geq R_n$, and so $1\geq1-4/D_n\geq1-4/R_n>0$. Hence $h_1\leq1$, and

$$
h_1\geq h\Big(1-\frac4{R_n}\Big)-\delta,\qquad h_2\geq hh'\Big(1-\frac4{R_n}\Big)-\delta .
$$

The right-hand sides are at least as large as the right-hand side of {eq}`eq-circular-separation-step`. So $h_1,h_2\in[0,1]$, if the latter
is not negative. We treat packets, subsections, and words one after the other.

First, let $z,z'\in W_n$ with $\eta(z)\neq\eta(z')$, let $0\leq i,i'<q_n$, and let $x$ and $y$ be factors of the words $\mathsf
b^{q_n-j_i}c_n(z)^{\ell_n-1}\mathsf e^{j_i}$ and $\mathsf b^{q_n-j_{i'}}c_n(z')^{\ell_n-1}\mathsf e^{j_{i'}}$ of length at least
$\sqrt{\ell_n}\,q_n$. We delete the letters of $x$ and $y$ that belong to the powers of $\mathsf b$ and $\mathsf e$ in front of the run and
behind it. These are at most $2q_n$ letters, and by {prf:ref}`lem-distance-after-deleting-letters`(2) this costs at most
$4q_n/(2\sqrt{\ell_n}\,q_n)=2/\sqrt{\ell_n}$. The remaining words are factors of $c_n(z)^{\ell_n-1}$ and $c_n(z')^{\ell_n-1}$ of length at
least $(\sqrt{\ell_n}-1)q_n\geq2q_n$. By (i) and {prf:ref}`lem-distance-of-expanded-words`(2), for blocks of length $q_n$ and with $D=D_n$,
their distance is at least $h(1-4/D_n)$. So $\bar f(x,y)\geq h_1$.

Secondly, let $x$ be a factor of a subsection of $c_{n+1}(v)$, and let $y$ be a factor of a subsection of $c_{n+1}(w)$, both of length at
least $L_n/R_{n+1}$. The indices of the subsections may be different. Let $\hat x$ and $\hat y$ be the concatenations of the packets of
these subsections that have a place in common with $x$ and $y$. Fewer than $4\ell_nq_n$ letters are added, and
$|x|+|y|\geq2k_n\ell_nq_n/R_{n+1}$. So $\bar f(x,y)\geq\bar f(\hat x,\hat y)-2R_{n+1}/k_n$ by
{prf:ref}`lem-distance-after-deleting-letters`(3). The packets in $\hat x$ and $\hat y$ belong to the letters of a factor $x_0$ of $v$ and
of a factor $y_0$ of $w$, and the lengths of $x_0$ and $y_0$ are at least $k_n/R_{n+1}$. By the bound for packets and
{prf:ref}`lem-distance-of-expanded-words`(1), for blocks of length $L=\ell_nq_n$, with $D=\sqrt{\ell_n}$, and for the words $\eta(x_0)$ and
$\eta(y_0)$, we have

$$
\bar f(\hat x,\hat y)\geq h_1\Big(\bar f\big(\eta(x_0),\eta(y_0)\big)-\frac2{\sqrt{\ell_n}}\Big)\geq h_1\Big(h'-\frac2{\sqrt{\ell_n}}\Big),
$$

where the last inequality is (ii). So $\bar f(x,y)\geq h_2$.

Thirdly, let $x$ and $y$ be factors of $c_{n+1}(v)$ and $c_{n+1}(w)$ of length at least $q_{n+1}/D_{n+1}$. By
{prf:ref}`lem-scales-of-circular-words`(2) their lengths are at least $2L_n$. By the bound for subsections and
{prf:ref}`lem-distance-of-expanded-words`(2), for the subsections as blocks of length $L_n$ and with $D=R_{n+1}$, we obtain

$$
\begin{aligned}
\bar f(x,y)&\geq h_2\Big(1-\frac4{R_{n+1}}\Big)\geq hh'\Big(1-\frac4{R_n}\Big)\Big(1-\frac4{R_{n+1}}\Big)-\delta\\
&\geq hh'\Big(1-\frac5{R_n}\Big)-\frac{10^{-3}}{R_{n+1}},
\end{aligned}
$$

because $4/R_{n+1}\leq1/R_n$. This proves {eq}`eq-circular-separation-step`.

*Proof of (1).* For $n=1$ this is {eq}`eq-first-circular-separation`. Suppose that (1) holds for some $n\geq1$, and let $v,w\in W_{n+1}$
with $v\neq w$. Let $\eta$ be the identity of $W_n$, let $h=b_n$, and let $h'=0.95/p_{n+1}$. Then (i) is the assertion (1) for $n$, and (ii)
is {prf:ref}`lem-separation-of-prewords`(3). We have $b_n/p_{n+1}=5b_{n+1}$, $5/R_n\leq10^{-4}$, and $10^{-3}/R_{n+1}\leq10^{-8}b_{n+1}$. So
the right-hand side of {eq}`eq-circular-separation-step` is at least

$$
0.95\cdot5b_{n+1}(1-10^{-4})-10^{-8}b_{n+1}>4b_{n+1}>b_{n+1}.
$$

*Proof of (2).* If $h'=1-1/R_n$, then the right-hand side of {eq}`eq-circular-separation-step` is at least $h-6/R_n-10^{-3}/R_{n+1}\geq
h-7/R_n$, because $h\leq1$ and $R_{n+1}\geq R_n$. So it is not negative if $h\geq7/R_n$. Moreover, $R_{j+1}\geq10R_j$ implies

$$
\sum_{j\geq n}\frac7{R_j}\leq\frac{70}{9R_n}<\frac8{R_n}\leq8\cdot10^{-5}b_n\qquad(n\geq1).
$$ (eq-sum-of-separation-losses)

Let $s=1$. We show that $\bar f(x,y)\geq0.97-\sum_{1\leq j<n}7/R_j$ for $n\geq1$, $[v]_1\neq[w]_1$, and factors $x$ and $y$ as in (2). For
$n=1$ this is {eq}`eq-first-circular-separation-of-classes`. For the step from $n$ to $n+1$ let $\eta(z)=[z]_1$, and let $h$ be the bound
for $n$. Then (ii) holds with $h'=1-1/R_n$ by {prf:ref}`lem-separation-of-prewords`(1), since $1\leq d_n$. By
{eq}`eq-sum-of-separation-losses` the bound is larger than $1/2=\alpha_1$ for every $n$, and in particular $h\geq7/R_n$ in every step.

Let $s\geq2$, and let $r=r(s)$. So $r\geq2$, $d_{r-1}=s-1$, and $d_n\geq s$ for $n\geq r$. We show that

$$
\bar f(x,y)\geq b_{r-1}-\sum_{r-1\leq j<n}\frac7{R_j}
$$ (eq-circular-separation-of-classes)

for $n\geq r$, $[v]_s\neq[w]_s$, and factors $x$ and $y$ as in (2). Let $n=r$. We take the step from $r-1$ to $r$ with the identity of
$W_{r-1}$ as $\eta$, with $h=b_{r-1}$, and with $h'=1-1/R_{r-1}$. Then (i) is the assertion (1) for $r-1$. The property (ii) is
{prf:ref}`lem-separation-of-prewords`(2) for $r-1\geq1$, since $s\leq d_r$. So {eq}`eq-circular-separation-of-classes` holds for $n=r$. For
the step from $n\geq r$ to $n+1$ let $\eta(z)=[z]_s$, and let $h$ be the bound for $n$. Then (ii) holds with $h'=1-1/R_n$ by
{prf:ref}`lem-separation-of-prewords`(1), since $s\leq d_n$. By {eq}`eq-sum-of-separation-losses` the right-hand side of
{eq}`eq-circular-separation-of-classes` is larger than $b_{r-1}(1-8\cdot10^{-5})>\alpha_s$. In particular $h\geq7/R_n$ in every step,
because $7/R_n\leq7/R_{r-1}\leq7\cdot10^{-5}b_{r-1}$ for $n\geq r-1$.

*Proof of (3).* A factor of $c_n(v)^R$ is the reversal of a factor of $c_n(v)$ of the same length, and the distance $\bar f$ does not change
if both words are reversed ({prf:ref}`prop-ordered-matchings-of-words`(2)).
:::

(sec-locations-and-the-circular-shift)=
## Locations and the circular shift

A point of a circular system is a two-sided sequence that is covered, except for a small set of places, by circular words of every stage. It
is convenient to describe such a point first by the position of its origin in the words of all stages. The invariant measure then has a
simple description: the position in a word of a stage has a uniform distribution.

:::{prf:definition} Locations
:label: def-locations-in-circular-words

Let a uniform construction sequence and a sequence of repetitions be given, and let the notation be that of
{prf:ref}`def-circular-operator`.

1. For $n\geq0$ let $\Lambda_n=W_n\times\{0,1,\dots,q_n-1\}$. The element $(w,t)\in\Lambda_n$ is a *location* of stage $n$, namely the place
   $t+1$ of the word $c_n(w)$, which has $t$ letters before it. The *letter at the location* $(w,t)$ is the letter of $c_n(w)$ at this
   place. Let $\Lambda_n^*=\Lambda_n\cup\{*\}$, where $*$ is an object that belongs to none of the sets $\Lambda_n$.
1. Every $t\in\{0,1,\dots,q_{n+1}-1\}$ can be written in exactly one way as

   $$
     t=iL_n+(a-1)\ell_nq_n+\tau,\qquad0\leq i<q_n,\quad1\leq a\leq k_n,\quad0\leq\tau<\ell_nq_n .
   $$ (eq-coordinates-of-a-location)

   So the place $t+1$ of $c_{n+1}(w)$ lies in the packet $(i,a)$, and $\tau$ letters of the packet stand before it. We call $(i,a,\tau)$ the
   *coordinates* of $t$.
1. Let $\pi_n\colon\Lambda_{n+1}^*\to\Lambda_n^*$ be the following map. Let $\pi_n(*)=*$. Let $(w,t)\in\Lambda_{n+1}$ with $w=w_1\cdots
   w_{k_n}$, and let $(i,a,\tau)$ be the coordinates of $t$. If the place belongs to the run of the packet, that is, if
   $q_n-j_i\leq\tau<\ell_nq_n-j_i$, then

   $$
     \pi_n(w,t)=(w_a,t'),\qquad t'\in\{0,1,\dots,q_n-1\},\quad t'\equiv\tau+j_i\pmod{q_n}.
   $$ (eq-location-of-the-lower-stage)

   Otherwise $\pi_n(w,t)=*$. For $0\leq m\leq n$ let $\pi_{n,m}=\pi_m\circ\pi_{m+1}\circ\dots\circ\pi_{n-1}\colon\Lambda_n^*\to\Lambda_m^*$,
   where $\pi_{n,n}$ is the identity.
:::

The run of the packet $(i,a)$ begins after $q_n-j_i$ letters of the packet, and it is the concatenation of $\ell_n-1$ words $c_n(w_a)$ of
length $q_n$. Hence $t'$ in {eq}`eq-location-of-the-lower-stage` is the number of the letters that stand before the given place in the word
$c_n(w_a)$ to which it belongs.

:::{prf:proposition} Distribution of the locations
:label: prop-counting-locations

Let a uniform construction sequence and a sequence of repetitions be given. Let $0\leq m\leq n$ and $K=k_mk_{m+1}\cdots k_{n-1}$.

1. Let $(w,t)\in\Lambda_n$. If $\pi_{n,m}(w,t)=(v,\delta)\in\Lambda_m$, then the letters at the locations $(w,t)$ and $(v,\delta)$ are
   equal, and for every integer $d$ with $0\leq\delta+d<q_m$ we have $0\leq t+d<q_n$ and $\pi_{n,m}(w,t+d)=(v,\delta+d)$. If
   $\pi_{n,0}(w,t)=*$, then the letter at the location $(w,t)$ is a spacer.
1. There are a set $I\subseteq\{0,1,\dots,q_n-1\}$ and maps $\kappa\colon I\to\{1,\dots,K\}$ and $\delta\colon I\to\{0,1,\dots,q_m-1\}$ such
   that the following holds for all $(w,t)\in\Lambda_n$. If $t\notin I$, then $\pi_{n,m}(w,t)=*$. If $t\in I$, then
   $\pi_{n,m}(w,t)=(v,\delta(t))$, where $v$ is the letter of the expansion $w^{(m)}$ at the place $\kappa(t)$. Every pair in
   $\{1,\dots,K\}\times\{0,1,\dots,q_m-1\}$ is equal to $(\kappa(t),\delta(t))$ for exactly $\prod_{m\leq j<n}(\ell_j-1)q_j$ numbers $t\in
   I$.
1. The set $I$ has $q_n\prod_{m\leq j<n}(1-1/\ell_j)$ elements. If $m<n$, then for every $w\in W_n$ and every $x\in\Lambda_m$ there are
   exactly

   $$
     \frac{q_n}{|W_m|\,q_m}\prod_{m\leq j<n}\Big(1-\frac1{\ell_j}\Big)
   $$

   numbers $t\in\{0,1,\dots,q_n-1\}$ with $\pi_{n,m}(w,t)=x$.
:::

:::{prf:proof}
(1) Let first $n=m+1$, and let $(i,a,\tau)$ be the coordinates of $t$. The run of the packet $(i,a)$ begins after $q_m-j_i$ letters of the
packet, and it is a concatenation of words $c_m(v)$ of length $q_m$. The place $t+1$ belongs to one of these words, and $\delta$ letters of
this word stand before it. So the letters are equal. The place $t+1+d$ belongs to the same word, and $\delta+d$ letters of the word stand
before this place. This is the assertion on $d$. For $n=m$ there is nothing to prove. Let $n\geq m+2$, and suppose that the two assertions
hold for the pair $(n,m+1)$. Let $\pi_{n,m+1}(w,t)=(v',\delta')$, so that $\pi_m(v',\delta')=(v,\delta)$. The letters at $(w,t)$, at
$(v',\delta')$, and at $(v,\delta)$ are equal. By the first case $0\leq\delta'+d<q_{m+1}$ and $\pi_m(v',\delta'+d)=(v,\delta+d)$. By the
assumption $0\leq t+d<q_n$ and $\pi_{n,m+1}(w,t+d)=(v',\delta'+d)$. We apply $\pi_m$.

Let $\pi_{n,0}(w,t)=*$, and let $m$ be the greatest number with $\pi_{n,m}(w,t)=*$. Then $m<n$ and $\pi_{n,m+1}(w,t)=(v',\delta')$ with
$\pi_m(v',\delta')=*$. So the place $\delta'+1$ of $c_{m+1}(v')$ lies outside of the runs of the packets, and the letter at $(v',\delta')$
is a spacer. It is equal to the letter at $(w,t)$.

(2) For $n=m$ we take the set $\{0,1,\dots,q_m-1\}$ as $I$, and the maps $\kappa(t)=1$ and $\delta(t)=t$. Suppose that $I$, $\kappa$, and
$\delta$ are given for the pair $(n,m)$. For the pair $(n+1,m)$ let $I^+$ be the set of the numbers $t\in\{0,1,\dots,q_{n+1}-1\}$ with
coordinates $(i,a,\tau)$ such that $q_n-j_i\leq\tau<\ell_nq_n-j_i$ and such that the number $t'$ in {eq}`eq-location-of-the-lower-stage`
belongs to $I$. For $t\in I^+$ let

$$
\kappa^+(t)=(a-1)k_mk_{m+1}\cdots k_{n-1}+\kappa(t'),\qquad\delta^+(t)=\delta(t').
$$

Since $w^{(m)}=w_1^{(m)}\cdots w_{k_n}^{(m)}$ for $w=w_1\cdots w_{k_n}\in W_{n+1}$, the letter of $w^{(m)}$ at the place $\kappa^+(t)$ is
the letter of $w_a^{(m)}$ at the place $\kappa(t')$. So $I^+$, $\kappa^+$, and $\delta^+$ have the first two properties. For given $a$ and
$t'$ there are exactly $q_n(\ell_n-1)$ numbers $t$, because $i$ takes $q_n$ values, and for each of them $\tau$ runs through an interval of
$(\ell_n-1)q_n$ integers and is determined modulo $q_n$. This gives the number of the $t\in I^+$ for a given pair
$(\kappa^+(t),\delta^+(t))$.

(3) By (2) we have $|I|=Kq_m\prod_{m\leq j<n}(\ell_j-1)q_j$. By {eq}`eq-circular-recursion` we have $q_n=q_m\prod_{m\leq
j<n}k_j\ell_jq_j=Kq_m\prod_{m\leq j<n}\ell_jq_j$. The first assertion follows. Let $m<n$. Every $v\in W_m$ stands at exactly $K/|W_m|$
places of $w^{(m)}$. For $n=m+1$ this is part of {prf:ref}`def-uniform-construction-sequence`, and it passes from $n$ to $n+1$ because
$w^{(m)}$ is the concatenation of $k_n$ expansions of words in $W_n$. By (2) every $x\in\Lambda_m$ is equal to $\pi_{n,m}(w,t)$ for exactly

$$
\frac K{|W_m|}\prod_{m\leq j<n}(\ell_j-1)q_j=\frac{|I|}{|W_m|\,q_m}
$$

numbers $t$.
:::

:::{prf:definition} Space of a circular system
:label: def-space-of-a-circular-system

Let a uniform construction sequence and a sequence of repetitions be given.

1. Let $Y$ be the set of all sequences $y=(y_n)_{n\geq0}$ with $y_n\in\Lambda_n^*$ and $\pi_n(y_{n+1})=y_n$ for all $n\geq0$ that have the
   following property. For all large $n$ we have $y_n=(w_n,t_n)\neq*$, and the numbers $t_n$ and $q_n-t_n$ tend to $\infty$ for
   $n\to\infty$. We write $w_n(y)$ and $t_n(y)$ for $w_n$ and $t_n$. If $y_n\neq*$, then $y_{n'}\neq*$ for all $n'\geq n$. The set $Y$ has
   the topology of a subspace of the product of the finite sets $\Lambda_n^*$.
1. Let $y\in Y$ and $d\in\mathbb{Z}$. For all large $n$ we have $y_n\neq*$ and $0\leq t_n(y)+d<q_n$, and then $\pi_n$ takes
   $(w_{n+1}(y),t_{n+1}(y)+d)$ to $(w_n(y),t_n(y)+d)$ by {prf:ref}`prop-counting-locations`(1). So there is exactly one point $S^dy\in Y$
   with

   $$
     (S^dy)_n=(w_n(y),\,t_n(y)+d)\qquad\text{for all large }n .
   $$

   By the same proposition we have, for every $n\geq0$ and not only for large $n$,

   $$
     (S^dy)_n=(w,t+d)\qquad\text{if }y_n=(w,t)\neq*\text{ and }0\leq t+d<q_n .
   $$ (eq-shift-of-a-location)

   Let $S=S^1$. Since $S^d(S^{d'}y)=S^{d+d'}y$, the map $S\colon Y\to Y$ is bijective, and $S^d$ is its power with the exponent $d$.
1. The *name* of $y\in Y$ is the two-sided sequence $\varphi(y)\in A^{\mathbb{Z}}$ with $A=W_0\cup\{\mathsf b,\mathsf e\}$ whose term
   $\varphi(y)_i$ is the letter at the location $(w_n(y),t_n(y)+i)$, for any $n$ with $y_n\neq*$ and $0\leq t_n(y)+i<q_n$. This letter does
   not depend on $n$, because $\pi_n(w_{n+1}(y),t_{n+1}(y)+i)=(w_n(y),t_n(y)+i)$ for all these $n$, and because of
   {prf:ref}`prop-counting-locations`(1).
1. Let $y\in Y$, $n\geq0$, and $w\in W_n$. An interval $\{a,a+1,\dots,a+q_n-1\}$ of integers is an *$n$-copy* of $y$ of type $w$ if
   $(S^ay)_n=(w,0)$.
:::

The following lemma collects the basic properties of the space $Y$ and of the names of its points.

:::{prf:lemma} Copies and names
:label: lem-copies-and-names

Let a uniform construction sequence and a sequence of repetitions be given, and let $Y$, $S$, $\varphi$, and the $n$-copies be as in
{prf:ref}`def-space-of-a-circular-system`. For $n\geq0$ and $x\in\Lambda_n^*$ let $C_n(x)=\{y\in Y:y_n=x\}$.

1. The countably many sets $C_n(x)$ with $n\geq0$ and $x\in\Lambda_n^*$ form a base of the topology of $Y$. Together with the empty set they
   form a $\pi$-system that generates the Borel sets of $Y$.
1. The maps $\varphi$ and $S^d$ with $d\in\mathbb{Z}$ are continuous, and $\varphi(Sy)=\sigma(\varphi(y))$ for $y\in Y$.
1. Let $y\in Y$, $i\in\mathbb{Z}$, and $n\geq0$. The integer $i$ belongs to an $n$-copy of $y$ if and only if $(S^iy)_n\neq*$. Two different
   $n$-copies of $y$ are disjoint.
1. Let $y\in Y$. The letters of $\varphi(y)$ on an $n$-copy of $y$ of type $w$ form the word $c_n(w)$. For $i\in\mathbb{Z}$ the letter
   $\varphi(y)_i$ belongs to $W_0$ if and only if $(S^iy)_0\neq*$, and then $(S^iy)_0=(\varphi(y)_i,0)$.
:::

:::{prf:proof}
(1) If $m\leq n$, then $y_m=\pi_{n,m}(y_n)$ for $y\in Y$, and so $C_n(x)\cap C_m(x')$ is $C_n(x)$ or empty. This gives the $\pi$-system. The
sets $C_n(x)$ are open. By the definition of the product topology every open subset of $Y$ is a union of sets that are given by conditions
on the terms $y_0,\dots,y_n$ for some $n$. These terms are determined by $y_n$, and so such a set is a union of sets $C_n(x)$. Since there
are only countably many sets $C_n(x)$, they generate the Borel sets.

(2) Let $y\in Y$ and $i,d\in\mathbb{Z}$. For every large $n$ the set of the $z\in Y$ with $z_n=y_n$ is a neighbourhood of $y$ on which
$\varphi(z)_i$ and $(S^dz)_m$ for $m\leq n$ are constant. So the maps are continuous. For large $n$ both $\varphi(Sy)_i$ and
$\varphi(y)_{i+1}$ are the letter at the location $(w_n(y),t_n(y)+1+i)$.

(3) If $(S^iy)_n=(w,t)$, then $(S^{i-t}y)_n=(w,0)$ by {eq}`eq-shift-of-a-location`. So $i$ belongs to the $n$-copy
$\{i-t,\dots,i-t+q_n-1\}$. Conversely, let $\{a,\dots,a+q_n-1\}$ be an $n$-copy of type $w$, and let $0\leq t<q_n$. Then
$(S^{a+t}y)_n=(w,t)$ by {eq}`eq-shift-of-a-location`. So $(S^{a+t}y)_n\neq*$, and $a$ is determined by the integer $i=a+t$ and by $y$. This
proves both assertions.

(4) Let $i\in\mathbb{Z}$. For large $N$ we have $(S^iy)_N=(w_N(y),t_N(y)+i)$, and $\varphi(y)_i$ is the letter at this location. If
$(S^iy)_n=(w,t)$, then the image of this location under $\pi_{N,n}$ is $(w,t)$, and so $\varphi(y)_i$ is the letter at $(w,t)$ by
{prf:ref}`prop-counting-locations`(1). For $i=a+t$, where $a$ is the least element of an $n$-copy of type $w$ and $0\leq t<q_n$, this is the
first assertion. For $n=0$ we obtain that $(S^iy)_0=(v,0)$ implies $\varphi(y)_i=v\in W_0$. If $(S^iy)_0=*$, then $\varphi(y)_i$ is a spacer
by {prf:ref}`prop-counting-locations`(1).
:::

:::{prf:theorem} The invariant measure
:label: thm-measure-of-a-circular-system

Let a uniform construction sequence and a sequence $(\ell_n)$ of repetitions be given, let $Y$ and $S$ be as in
{prf:ref}`def-space-of-a-circular-system`, and let $\rho_n=\prod_{j\geq n}(1-1/\ell_j)$ for $n\geq0$. Then $0<\rho_n<1$ and
$1-\rho_n\leq\sum_{j\geq n}1/\ell_j$. There is exactly one probability measure $\lambda$ on the Borel sets of $Y$ with

$$
\lambda(\{y\in Y:y_n=(w,t)\})=\frac{\rho_n}{|W_n|\,q_n}\qquad(n\geq0,\ (w,t)\in\Lambda_n).
$$ (eq-measure-of-a-location)

It satisfies $\lambda(\{y\in Y:y_n=*\})=1-\rho_n$. The map $S\colon Y\to Y$ preserves $\lambda$, and $\lambda(\{y\})=0$ for every $y\in Y$.
:::

:::{prf:proof}
For finitely many numbers $\varepsilon_j\in[0,1]$ we have $1-\prod_j(1-\varepsilon_j)\leq\sum_j\varepsilon_j$ by induction on their number,
and so $1-\rho_n\leq\sum_{j\geq n}1/\ell_j$. For a large number $N$ the sum with $n=N$ is at most $1/2$, and so $\rho_N\geq1/2$. Since
$\ell_j\geq2$, it follows that $\rho_n\geq2^{-(N-n)}\rho_N>0$ for $n\leq N$. Moreover $\rho_n\leq1-1/\ell_n<1$.

*Existence.* Let $\mu_n$ be the probability measure on $\Lambda_n^*$ with $\mu_n(\{x\})=\rho_n/(|W_n|q_n)$ for $x\in\Lambda_n$ and
$\mu_n(\{*\})=1-\rho_n$. By {prf:ref}`prop-counting-locations`(3) for the pair $(n+1,n)$, every $x\in\Lambda_n$ has exactly
$|W_{n+1}|q_{n+1}(1-1/\ell_n)/(|W_n|q_n)$ preimages under $\pi_n$. Hence

$$
\mu_{n+1}(\pi_n^{-1}(\{x\}))=\frac{|W_{n+1}|\,q_{n+1}}{|W_n|\,q_n}\Big(1-\frac1{\ell_n}\Big)\frac{\rho_{n+1}}{|W_{n+1}|\,q_{n+1}}=\mu_n(\{x\}),
$$

and so the image of $\mu_{n+1}$ under $\pi_n$ is $\mu_n$. Let $\mu^{(n)}$ be the image of $\mu_n$ under the map
$x\mapsto(\pi_{n,0}(x),\pi_{n,1}(x),\dots,\pi_{n,n}(x))$ from $\Lambda_n^*$ to $\Lambda_0^*\times\cdots\times\Lambda_n^*$. The image of
$\mu^{(n+1)}$ under the projection to $\Lambda_0^*\times\cdots\times\Lambda_n^*$ is $\mu^{(n)}$. By {prf:ref}`cor-kolmogorov-sequences`
there is a probability measure $\hat\lambda$ on the product $P$ of all the sets $\Lambda_n^*$ whose images under the projections to
$\Lambda_0^*\times\cdots\times\Lambda_n^*$ are the measures $\mu^{(n)}$.

We show that $\hat\lambda(Y)=1$. The set $Y$ is a Borel subset of $P$, because it is described by countably many conditions on single
coordinates and pairs of coordinates. We have $\hat\lambda(\{y:\pi_n(y_{n+1})=y_n\text{ for all }n\})=1$. So the sets $\{y:y_n=*\}$ decrease
with $n$ up to null sets, and their measures $1-\rho_n$ tend to $0$. Hence $y_n\neq*$ for all large $n$ and almost every $y$. For $r\geq1$
the set of the $y$ with $y_n=(w,t)$ for some $w\in W_n$ and some $t$ with $t<r$ or $q_n-t\leq r$ has at most the measure
$2r|W_n|\rho_n/(|W_n|q_n)\leq2r/q_n$. By {prf:ref}`prop-spacers-of-circular-words`(1) we have $q_n\geq2^n$, and so the sum of these measures
over $n$ is finite. By {prf:ref}`thm-borel-cantelli` almost every $y$ belongs to only finitely many of these sets. This holds for every $r$,
and so $t_n(y)\to\infty$ and $q_n-t_n(y)\to\infty$ for almost every $y$. Let $\lambda$ be the restriction of $\hat\lambda$ to the Borel
subsets of $Y$. It satisfies {eq}`eq-measure-of-a-location` and $\lambda(\{y_n=*\})=1-\rho_n$.

*Uniqueness.* Let $C_n(x)=\{y\in Y:y_n=x\}$ for $n\geq0$ and $x\in\Lambda_n^*$. A probability measure with {eq}`eq-measure-of-a-location`
has the values $\rho_n/(|W_n|q_n)$ on $C_n(x)$ with $x\neq*$, and therefore the value $1-\rho_n$ on $C_n(*)$. By
{prf:ref}`lem-copies-and-names`(1) and {prf:ref}`thm-uniqueness-of-measures` there is only one such measure.

*Invariance.* By {prf:ref}`lem-copies-and-names`(1) and (2) and {prf:ref}`prop-measure-preserving-on-generators` it suffices to show that
$\lambda(S^{-1}(C_n(x)))=\lambda(C_n(x))$ for all $n\geq0$ and $x\in\Lambda_n^*$. Since the sets $C_n(x)$ with $x\in\Lambda_n^*$ form a
finite partition of $Y$, we can assume that $x\in\Lambda_n$. Let $N>n$, and let $F$ be the set of the $(w,t)\in\Lambda_N$ with
$\pi_{N,n}(w,t)=x$. Then $C_n(x)$ is the union of the sets $C_N(w,t)$ with $(w,t)\in F$, because $y_n\neq*$ implies $y_N\neq*$. If
$y_N=(w,t)$ with $t<q_N-1$, then $(Sy)_N=(w,t+1)$, and so $Sy\in C_n(x)$ if and only if $(w,t+1)\in F$. The $y$ with $y_N=*$ or
$t_N(y)=q_N-1$ form a set of measure at most $1-\rho_N+1/q_N$. Hence $\lambda(S^{-1}(C_n(x)))$ differs from $\rho_N/(|W_N|q_N)$ times the
number of the $(w,t+1)\in F$ with $t\geq0$ by at most $1-\rho_N+1/q_N$. This number differs from $|F|$ by at most $|W_N|$, and
$\lambda(C_n(x))=|F|\rho_N/(|W_N|q_N)$. So

$$
\big|\lambda(S^{-1}(C_n(x)))-\lambda(C_n(x))\big|\leq1-\rho_N+\frac2{q_N}.
$$

The right-hand side tends to $0$ for $N\to\infty$.

*Points.* Let $y\in Y$. For all large $n$ we have $y_n\neq*$, and so $\lambda(\{y\})\leq\rho_n/(|W_n|q_n)\leq1/q_n$. This tends to $0$.
:::

:::{prf:definition} Circular shift
:label: def-circular-shift

Let a uniform construction sequence $(W_n)$, $(k_n)$ and a sequence $(\ell_n)$ of repetitions be given, and let $\mathsf b$ and $\mathsf e$
be the spacers. Let $Y$, $S$, and $\varphi$ be as in {prf:ref}`def-space-of-a-circular-system`, and let $\lambda$ be the measure of
{prf:ref}`thm-measure-of-a-circular-system`. The image $\nu=\varphi_*\lambda$ is a probability measure on the Borel sets of $A^{\mathbb{Z}}$
with $A=W_0\cup\{\mathsf b,\mathsf e\}$, and the shift $\sigma\colon A^{\mathbb{Z}}\to A^{\mathbb{Z}}$ preserves it, because $\varphi$ is
continuous and $\varphi\circ S=\sigma\circ\varphi$ ({prf:ref}`lem-copies-and-names`(2)). The map $\sigma$ with the measure $\nu$ is the
*circular shift*, or the *circular system*, of the construction sequence with the repetitions $(\ell_n)$. If the construction sequence comes
from a word system of a tree $\mathcal{T}$ of unbounded height, then it is the circular shift of this word system with the repetitions
$(\ell_n)$.
:::

So a circular shift depends on two data, the words and the repetitions. If the word systems and the repetitions are assigned to the trees as
in {prf:ref}`prop-choice-of-repetitions`, then every tree $\mathcal{T}\in\mathrm{Tr}_\infty$ has a circular shift, and all these shifts have
the same alphabet $A$.

:::{prf:proposition} Frequencies of words
:label: prop-frequencies-in-circular-words

Let $\nu$ be the measure of the circular shift of a uniform construction sequence with the repetitions $(\ell_n)$. Let $p$ be a word of
length $r\geq1$ over $A$, and let $[p]$ be the set of the $x\in A^{\mathbb{Z}}$ with $x_0x_1\cdots x_{r-1}=p$. Let $0\leq n<N$ and $w\in
W_N$, and let $M$ be the number of the factors of $c_N(w)$ that are equal to $p$, counted by the places at which they begin. Then

$$
\Big|\frac M{q_N}-\nu([p])\Big|\leq2\Big(\sum_{j\geq n}\frac1{\ell_j}+\frac r{q_n}\Big).
$$

In particular $M/q_N$ tends to $\nu([p])$ for $N\to\infty$, uniformly in $w\in W_N$, and so the measure $\nu$ is determined by the circular
words.
:::

:::{prf:proof}
Let $F$ be the set of the $(v,\delta)\in\Lambda_n$ with $\delta\leq q_n-r$ such that $p$ is the factor of $c_n(v)$ of length $r$ that has
$\delta$ letters before it. Let $f=|F|/(|W_n|q_n)$. So $0\leq f\leq1$. Let $P=\prod_{n\leq j<N}(1-1/\ell_j)$, so that $\rho_n=P\rho_N$ in
the notation of {prf:ref}`thm-measure-of-a-circular-system`.

The set of the $y\in Y$ with $y_n=*$, or with $y_n=(v,\delta)$ and $\delta>q_n-r$, has at most the measure $1-\rho_n+r/q_n$. Let $y$ be any
other point of $Y$, and let $y_n=(v,\delta)$. Then $0,1,\dots,r-1$ belong to the $n$-copy of $y$ of type $v$ whose least element is
$-\delta$. By {prf:ref}`lem-copies-and-names`(4) the word $\varphi(y)_0\cdots\varphi(y)_{r-1}$ is the factor of $c_n(v)$ of length $r$ that
has $\delta$ letters before it. So $\varphi(y)\in[p]$ if and only if $y_n\in F$. Since $\lambda(\{y_n\in F\})=\rho_nf$, it follows that
$|\nu([p])-\rho_nf|\leq1-\rho_n+r/q_n$.

Let $t\in\{0,1,\dots,q_N-1\}$ with $\pi_{N,n}(w,t)=(v,\delta)$ and $\delta\leq q_n-r$. By {prf:ref}`prop-counting-locations`(1) the letters
of $c_N(w)$ that have $t,t+1,\dots,t+r-1$ letters before them are the letters of $c_n(v)$ that have $\delta,\dots,\delta+r-1$ letters before
them. So $p$ is the factor of $c_N(w)$ of length $r$ with $t$ letters before it if and only if $(v,\delta)\in F$. By
{prf:ref}`prop-counting-locations`(3) there are $q_N(1-P)$ numbers $t$ with $\pi_{N,n}(w,t)=*$, at most $q_Nr/q_n$ numbers $t$ for which
$\pi_{N,n}(w,t)=(v,\delta)$ with $\delta>q_n-r$, and $q_NPf$ numbers $t$ with $\pi_{N,n}(w,t)\in F$. So $|M/q_N-Pf|\leq1-P+r/q_n$.

Finally $|Pf-\rho_nf|=Pf(1-\rho_N)\leq P-\rho_n$. The sum of the three bounds is $2(1-\rho_n)+2r/q_n$, and $1-\rho_n\leq\sum_{j\geq
n}1/\ell_j$ by {prf:ref}`thm-measure-of-a-circular-system`.

The bound can be made arbitrarily small by the choice of $n$, because $q_n\to\infty$ by {prf:ref}`prop-spacers-of-circular-words`(1). So
$M/q_N\to\nu([p])$, uniformly in $w$. For $h\geq0$ and a word $p$ of length $2h+1$ the set $\sigma^h([p])$ consists of the $x\in
A^{\mathbb{Z}}$ with $x_{-h}\cdots x_h=p$, and $\nu(\sigma^h([p]))=\nu([p])$, because $\sigma$ is bijective and preserves $\nu$. These sets
and the empty set form a $\pi$-system. Every cylinder is a finite union of such sets, and there are only countably many cylinders. So these
sets generate the Borel sets of $A^{\mathbb{Z}}$ by {prf:ref}`prop-cylinders-form-a-base`. By {prf:ref}`thm-uniqueness-of-measures` the
measure $\nu$ is determined by the numbers $\nu([p])$.
:::

The next proposition says that the $n$-copies can be recovered from the name if $n\geq2$, although the name is a sequence without marks. The
reason is the following. Let two places with letters of $W_0$ be given such that no letter of $W_0$ stands between them. If the places
belong to different $n$-copies, then there are at least $B_n$ letters $\mathsf b$ and at least $E_n$ letters $\mathsf e$ between them, and
this does not happen if they belong to the same $n$-copy.

:::{prf:proposition} Cuts of the names
:label: prop-cuts-of-circular-names

Let the circular shift of a uniform construction sequence with a sequence of repetitions be given, with $Y$, $S$, $\varphi$, $\lambda$, and
$\nu$ as in {prf:ref}`def-circular-shift`.

1. Let $y\in Y$ and $x=\varphi(y)$, let $n\geq2$, $w\in W_n$, and $a\in\mathbb{Z}$. Then

   $$
     x_ax_{a+1}\cdots x_{a+q_n-1}=c_n(w)
   $$

   if and only if $\{a,a+1,\dots,a+q_n-1\}$ is an $n$-copy of $y$ of type $w$.
1. The map $\varphi\colon Y\to A^{\mathbb{Z}}$ is injective, $\varphi(Y)$ is a Borel set with $\nu(\varphi(Y))=1$ and
   $\sigma(\varphi(Y))=\varphi(Y)$, and $\varphi$ is an isomorphism modulo null sets from $S$ to $\sigma$ and from $S^{-1}$ to
   $\sigma^{-1}$, for the measures $\lambda$ and $\nu$.
1. We have $\nu(\{x\})=0$ for every $x\in A^{\mathbb{Z}}$.
:::

:::{prf:proof}
(1) If the interval is an $n$-copy of type $w$, then the letters on it form the word $c_n(w)$ by {prf:ref}`lem-copies-and-names`(4).
Conversely, let $x_a\cdots x_{a+q_n-1}=c_n(w)$. Let $p_1<p_2<\dots<p_o$ be the integers $p$ in the interval with $x_p\in W_0$. By
{prf:ref}`prop-spacers-of-circular-words`(2) we have $o\geq1$ and $p_1=a+B_n$. If $x_p\in W_0$, then $(S^py)_0\neq*$ by
{prf:ref}`lem-copies-and-names`(4), and so $(S^py)_n\neq*$. Hence each $p_k$ belongs to exactly one $n$-copy $J_k$ of $y$ by
{prf:ref}`lem-copies-and-names`(3).

We show that $J_k=J_{k+1}$ for $1\leq k<o$. Suppose that this is false. Then $J_k$ and $J_{k+1}$ are disjoint intervals, and all elements of
$J_k$ are smaller than all elements of $J_{k+1}$. No letter of $W_0$ stands between $p_k$ and $p_{k+1}$. So $p_k$ is the last place in $J_k$
with a letter of $W_0$, and $p_{k+1}$ is the first one in $J_{k+1}$. By {prf:ref}`prop-spacers-of-circular-words`(2) there are $E_n$ letters
$\mathsf e$ in $J_k$ after $p_k$, and there are $B_n$ letters $\mathsf b$ in $J_{k+1}$ before $p_{k+1}$. So at least $B_n$ letters $\mathsf
b$ and at least $E_n$ letters $\mathsf e$ stand between $p_k$ and $p_{k+1}$. Since $p_k$ and $p_{k+1}$ belong to a factor $c_n(w)$ of $x$
and $n\geq2$, this contradicts {prf:ref}`prop-spacers-of-circular-words`(4).

So all $p_k$ belong to one $n$-copy $J$, of type $v$, say. By {prf:ref}`prop-spacers-of-circular-words`(2) the number of the letters of
$W_0$ is the same in $c_n(v)$ and in $c_n(w)$. Hence $p_1,\dots,p_o$ are all places in $J$ with letters of $W_0$, and the least element of
$J$ is $p_1-B_n=a$. So $J$ is the given interval. It follows that $c_n(v)=c_n(w)$, and $v=w$ because $c_n$ is injective.

(2) Let $y\in Y$, $n\geq2$, and $(w,t)\in\Lambda_n$. By {eq}`eq-shift-of-a-location` we have $y_n=(w,t)$ if and only if $(S^{-t}y)_n=(w,0)$.
By (1) this is the case if and only if the letters $\varphi(y)_i$ with $-t\leq i<q_n-t$ form the word $c_n(w)$. So $\varphi(y)$ determines
$y_n$ for all $n\geq2$, and then $y_1=\pi_1(y_2)$ and $y_0=\pi_0(y_1)$. Hence $\varphi$ is injective. As a Borel subset of a compact
metrizable space, $Y$ is a standard Borel space ({prf:ref}`cor-borel-subspace-standard`), and so is $A^{\mathbb{Z}}$. Since $\varphi$ is
continuous, {prf:ref}`thm-lusin-souslin` shows that the set $\varphi(Y)$ is a Borel set, and $\varphi$ is a Borel isomorphism from $Y$ to
$\varphi(Y)$. We have $\nu(\varphi(Y))=\lambda(Y)=1$ and $\sigma(\varphi(Y))=\varphi(S(Y))=\varphi(Y)$, and $\varphi\circ
S=\sigma\circ\varphi$ implies $\varphi\circ S^{-1}=\sigma^{-1}\circ\varphi$.

(3) The set $\varphi^{-1}(\{x\})$ has at most one element, and $\lambda$ is zero on it.
:::

:::{prf:theorem} Ergodicity
:label: thm-circular-shift-is-ergodic

Let $Y$, $S$, $\lambda$, and $\nu$ belong to the circular shift of a uniform construction sequence with a sequence of repetitions, as in
{prf:ref}`def-circular-shift`. Then $S$ and $S^{-1}$ are ergodic for $\lambda$, and the shift $\sigma$ on $A^{\mathbb{Z}}$ and its inverse
$\sigma^{-1}$ are ergodic for $\nu$.
:::

:::{prf:proof}
Let $Z\subseteq Y$ be a Borel set with $S^{-1}(Z)=Z$. By {prf:ref}`thm-ergodicity-and-invariant-sets`(2) it suffices to show that
$\lambda(Z)\in\{0,1\}$. For $n\geq0$ and $x\in\Lambda_n^*$ let $C_n(x)=\{y\in Y:y_n=x\}$.

First we show that for every $n$ the number $\lambda(Z\cap C_n(x))$ is the same for all $x\in\Lambda_n$. For $(w,t)\in\Lambda_n$ we have
$S^t(C_n(w,0))=C_n(w,t)$ by {eq}`eq-shift-of-a-location`, and $S^t(Z)=Z$. Since $S$ is bijective and preserves $\lambda$, we obtain
$\lambda(Z\cap C_n(w,t))=\lambda(Z\cap C_n(w,0))$. Let $v\in W_n$. The set $C_n(v,0)$ is the disjoint union of the sets $C_{n+1}(w,t)$ with
$\pi_n(w,t)=(v,0)$. By {prf:ref}`prop-counting-locations`(3) for the pair $(n+1,n)$ the number $g$ of these $t$ is the same for every $w\in
W_{n+1}$ and every $v\in W_n$. So

$$
\lambda(Z\cap C_n(v,0))=\sum_{w\in W_{n+1}}g\,\lambda(Z\cap C_{n+1}(w,0)),
$$

and the right-hand side does not depend on $v$.

Let $Y_n=\{y\in Y:y_n\neq*\}$. It is the disjoint union of the $|W_n|q_n$ sets $C_n(x)$ with $x\in\Lambda_n$, which have the same measure
$\rho_n/(|W_n|q_n)$. So for $x\in\Lambda_n$

$$
\lambda(Z\cap C_n(x))=\frac{\lambda(Z\cap Y_n)}{\lambda(Y_n)}\,\lambda(C_n(x)).
$$

Let $m\leq n$ and $x'\in\Lambda_m$. The set $C_m(x')$ is a disjoint union of sets $C_n(x)$ with $x\in\Lambda_n$, and so $\lambda(Z\cap
C_m(x'))=\lambda(C_m(x'))\lambda(Z\cap Y_n)/\lambda(Y_n)$. We have $\lambda(Y_n)=\rho_n\to1$ for $n\to\infty$. Therefore $\lambda(Z\cap
C_m(x'))=\lambda(Z)\lambda(C_m(x'))$. This holds also for $x'=*$, because the sets $C_m(x')$ with $x'\in\Lambda_m^*$ form a finite partition
of $Y$. By {prf:ref}`lem-copies-and-names`(1) the empty set and the sets $C_m(x')$ form a $\pi$-system that generates the Borel sets of $Y$.
The Borel sets $C$ with $\lambda(Z\cap C)=\lambda(Z)\lambda(C)$ form a Dynkin system. By {prf:ref}`thm-pi-lambda` all Borel sets belong to
it. For $C=Z$ we obtain $\lambda(Z)=\lambda(Z)^2$.

So $S$ is ergodic, and $S^{-1}$ is ergodic by {prf:ref}`prop-rules-for-ergodic-maps`(2). Since $\varphi$ is measure-preserving with
$\varphi\circ S=\sigma\circ\varphi$ and $\varphi\circ S^{-1}=\sigma^{-1}\circ\varphi$, the shift and its inverse are ergodic for $\nu$ by
{prf:ref}`prop-factors-of-ergodic-maps`(1).
:::

A circular system can be recognised by its locations. If a probability space is divided at infinitely many stages into parts that correspond
to the locations of the stage and have the same measure, and if these divisions fit together up to small errors, then the space can be
mapped to the circular system.

:::{prf:proposition} Maps into a circular system
:label: prop-maps-into-a-circular-system

Let a uniform construction sequence and a sequence of repetitions be given, with $Y$, $S$, $\lambda$, $\varphi$, and $\nu$ as in
{prf:ref}`def-circular-shift`. Let $(Z,\mathcal{Z},\mu)$ be a probability space, let $0\leq N_0<N_1<N_2<\cdots$ be integers, and for every
$i\geq0$ let $z_i\colon Z\to\Lambda_{N_i}^*$ be a measurable map. Suppose that the following holds.

- (a) For every $i\geq0$ the number $\mu(\{p\in Z:z_i(p)=x\})$ is the same for all $x\in\Lambda_{N_i}$, and $\mu(\{p\in Z:z_i(p)=*\})\to0$
  for $i\to\infty$.
- (b) The sum over $i\geq0$ of the numbers $\mu(\{p\in Z:\pi_{N_{i+1},N_i}(z_{i+1}(p))\neq z_i(p)\})$ is finite.

Then the following holds.

1. There is a measure-preserving map $\psi\colon Z\to Y$ such that for almost every $p\in Z$ we have $\psi(p)_{N_i}=z_i(p)$ for all large
   $i$. Any two such maps are equal almost everywhere.
1. Let $\varepsilon\in\{1,-1\}$, and let $R\colon Z\to Z$ be nonsingular for $\mu$. Suppose that for almost every $p\in Z$ there are
   infinitely many $i$ such that $z_i(p)=(w,t)\neq*$ and $z_i(R(p))=(w,t+\varepsilon)$ for some $w$ and $t$. Then
   $\psi(R(p))=S^\varepsilon(\psi(p))$ for almost every $p\in Z$.
1. In the situation of (2) let $\varepsilon=1$, let $R$ preserve $\mu$, and let $Z$ be a standard Borel space with the $\sigma$-algebra
   $\mathcal{Z}$. Suppose that there is a conull set $Z_0\in\mathcal{Z}$ such that for any two different points $p,p'\in Z_0$ there are
   infinitely many $i$ with $z_i(p)\neq z_i(p')$. Then $R$ is isomorphic modulo null sets to $S$, for the measures $\mu$ and $\lambda$, and
   to the circular shift $\sigma$, for the measures $\mu$ and $\nu$.
:::

:::{prf:proof}
(1) By (b) and {prf:ref}`thm-borel-cantelli` for almost every $p$ there is an index $I$ such that $\pi_{N_{i+1},N_i}(z_{i+1}(p))=z_i(p)$ for
all $i\geq I$. Let $I(p)$ be the least such index. If $z_i(p)\neq*$ for some $i\geq I(p)$, then $z_{i'}(p)\neq*$ for all $i'\geq i$. So if
$z_i(p)=*$ for infinitely many $i$, then $z_i(p)=*$ for all $i\geq I(p)$. The set of these $p$ is a null set, because $\mu(\{I(p)\leq
i,\,z_i(p)=*\})\to0$ for $i\to\infty$ by (a). Hence $z_i(p)\neq*$ for almost every $p$ and all large $i$. For $r\geq1$ the set of the $p$
with $z_i(p)=(w,t)$ and $t<r$ or $q_{N_i}-t\leq r$ has at most the measure $2r/q_{N_i}$ by (a), and $q_{N_i}\geq2^{N_i}\geq2^i$ by
{prf:ref}`prop-spacers-of-circular-words`(1). By {prf:ref}`thm-borel-cantelli` for almost every $p$ the numbers $t$ and $q_{N_i}-t$ with
$z_i(p)=(w,t)$ tend to $\infty$ for $i\to\infty$. For all $p$ with these properties let $\psi(p)$ be the sequence with
$\psi(p)_m=\pi_{N_i,m}(z_i(p))$ for $m\geq0$ and all $i\geq I(p)$ with $N_i\geq m$. This does not depend on $i$, and
$\pi_m(\psi(p)_{m+1})=\psi(p)_m$.

We show that $\psi(p)\in Y$. We have $\psi(p)_{N_i}=z_i(p)$ for $i\geq I(p)$. So $\psi(p)_m\neq*$ for all large $m$. Let
$\psi(p)_m=(w_m,t_m)$ for these $m$. If $m\leq n$ and $\psi(p)_m\neq*$, then $t_m\leq t_n$ and $q_m-t_m\leq q_n-t_n$ by
{prf:ref}`prop-counting-locations`(1), applied with $d=-t_m$ and with $d=q_m-1-t_m$. So $t_m$ and $q_m-t_m$ do not decrease with $m$, and
since they tend to $\infty$ along the numbers $N_i$, they tend to $\infty$. The remaining $p$ form a null set in $\mathcal{Z}$, and for all
of them let $\psi(p)$ be the same element of $Y$. For $m\geq0$ and $x\in\Lambda_m^*$ the set of the $p$ with $\psi(p)_m=x$ belongs to
$\mathcal{Z}$, because outside of the null set the condition says that $\pi_{N_i,m}(z_i(p))=x$ for all large $i$. So $\psi$ is measurable by
{prf:ref}`lem-copies-and-names`(1).

Let $m\geq0$ and $x\in\Lambda_m$, and let $i$ be so large that $N_i>m$. Let $\gamma_i=\mu(\{z_i\neq*\})$. By (a) and
{prf:ref}`prop-counting-locations`(3)

$$
\mu(\{\pi_{N_i,m}(z_i)=x\})=\frac{\gamma_i}{|W_{N_i}|\,q_{N_i}}\cdot|W_{N_i}|\cdot\frac{q_{N_i}}{|W_m|\,q_m}\prod_{m\leq j<N_i}\Big(1-\frac1{\ell_j}\Big).
$$

For $i\to\infty$ this tends to $\rho_m/(|W_m|q_m)$. The number $\mu(\{\psi(p)_m=x\})$ differs from it by at most $\mu(\{I(p)>i\})$, which
tends to $0$. So $\mu(\{\psi(p)_m=x\})=\rho_m/(|W_m|q_m)$. By the uniqueness in {prf:ref}`thm-measure-of-a-circular-system` the image of
$\mu$ under $\psi$ is $\lambda$. If $\psi'$ is another map as in (1), then for almost every $p$ the points $\psi(p)$ and $\psi'(p)$ have the
same terms with the indices $N_i$ for all large $i$, and so they are equal.

(2) Since $R$ is nonsingular, for almost every $p$ we have $\psi(p)_{N_i}=z_i(p)$ and $\psi(R(p))_{N_i}=z_i(R(p))$ for all large $i$. So for
almost every $p$ there are infinitely many $i$ with $\psi(p)_{N_i}=(w,t)\neq*$ and $\psi(R(p))_{N_i}=(w,t+\varepsilon)$. Since
$(w,t+\varepsilon)$ is a location, $S^\varepsilon(\psi(p))$ has the same term with the index $N_i$ by {eq}`eq-shift-of-a-location`. Two
points of $Y$ that have the same terms with infinitely many indices are equal.

(3) After the removal of a null set from $Z_0$ we can assume that $\psi(p)_{N_i}=z_i(p)$ for all $p\in Z_0$ and all large $i$. Then $\psi$
is injective on $Z_0$. By {prf:ref}`cor-borel-subspace-standard` and {prf:ref}`thm-lusin-souslin` the set $\psi(Z_0)$ is a Borel set, and
$\psi$ is a Borel isomorphism from $Z_0$ to $\psi(Z_0)$. Since $\psi$ is measure-preserving,
$\lambda(\psi(Z_0))=\mu(\psi^{-1}(\psi(Z_0)))\geq\mu(Z_0)=1$. Let $\psi'\colon Y\to Z$ be the inverse map on $\psi(Z_0)$, and let it be
constant on the complement. Then $\psi'(\psi(p))=p$ for almost every $p\in Z$ and $\psi(\psi'(y))=y$ for almost every $y\in Y$. For
$B\in\mathcal{Z}$ we have $\lambda(\psi'^{-1}(B))=\mu(\{p:\psi'(\psi(p))\in B\})=\mu(B)$, and so $\psi'$ is measure-preserving. By (2) and
{prf:ref}`thm-isomorphism-by-almost-inverse-maps` the maps $R$ and $S$ are isomorphic modulo null sets. The second assertion follows from
{prf:ref}`prop-cuts-of-circular-names`(2) and {prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`.
:::

:::{prf:proposition} Entropy
:label: prop-circular-shift-has-entropy-zero

Let $S$, $\lambda$, and $\nu$ belong to the circular shift of a uniform construction sequence with a sequence of repetitions, as in
{prf:ref}`def-circular-shift`. Then $h_\lambda(S)=0$ and $h_\nu(\sigma)=0$.
:::

:::{prf:proof}
For $n\geq0$ let $\xi_n$ be the partition of $Y$ into the sets $\{y\in Y:y_n=x\}$ with $x\in\Lambda_n^*$. Since $y_n=\pi_n(y_{n+1})$, the
partition $\xi_{n+1}$ refines $\xi_n$. All these sets together generate the Borel sets of $Y$ by {prf:ref}`lem-copies-and-names`(1). By
{prf:ref}`cor-entropy-along-increasing-partitions` we have $h_\lambda(S)=\lim_{n\to\infty}h_\lambda(S,\xi_n)$. By
{prf:ref}`thm-entropy-and-the-future` we have $h_\lambda(S,\xi_n)\leq H_\lambda(\xi_n\mid S^{-1}\xi_n)$, and here $S^{-1}\xi_n$ is the
partition by the values of $(Sy)_n$.

Let $n\geq1$, let $U$ be the set of the $y\in Y$ with $y_n=(v,q_n-1)$ for some $v\in W_n$, and let $\eta=\{U,Y\setminus U\}$. So
$\lambda(U)=\rho_n/q_n\leq1/q_n$. On $Y\setminus U$ the value of $(Sy)_n$ determines $y_n$ by {eq}`eq-shift-of-a-location`. If
$(Sy)_n=(w,t)$ with $t\geq1$, then $y_n=(w,t-1)$. If $(Sy)_n=(w,0)$ or $(Sy)_n=*$, then $y_n=*$, because $y_n=(v,t)$ with $t<q_n-1$ would
imply $(Sy)_n=(v,t+1)$. On $U$ there are at most $|W_n|$ values of $y_n$. So {prf:ref}`thm-conditional-entropy-given-a-partition` and
{prf:ref}`thm-largest-entropy-of-a-partition` yield $H_\lambda(\xi_n\mid S^{-1}\xi_n\vee\eta)\leq\lambda(U)\log|W_n|$. By
{prf:ref}`cor-entropy-of-refinements` and {prf:ref}`thm-chain-rule-for-entropy` and {prf:ref}`thm-conditional-entropy-decreases`

$$
\begin{aligned}
H_\lambda(\xi_n\mid S^{-1}\xi_n)&\leq H_\lambda(\eta\vee\xi_n\mid S^{-1}\xi_n)\\
&=H_\lambda(\eta\mid S^{-1}\xi_n)+H_\lambda(\xi_n\mid S^{-1}\xi_n\vee\eta)\\
&\leq H_\lambda(\eta)+\frac{\log|W_n|}{q_n}.
\end{aligned}
$$

Since $\lambda(U)\to0$, {prf:ref}`lem-entropy-function`(1) shows that $H_\lambda(\eta)\to0$ for $n\to\infty$. Since the elements of
$W_{n+1}$ are words of length $k_n$ over $W_n$, we have $|W_{n+1}|\leq|W_n|^{k_n}$, and so

$$
\frac{\log|W_{n+1}|}{q_{n+1}}\leq\frac{k_n\log|W_n|}{k_n\ell_nq_n^2}\leq\frac12\cdot\frac{\log|W_n|}{q_n}.
$$

Hence $\log|W_n|/q_n\to0$ and $h_\lambda(S)=0$. By {prf:ref}`prop-cuts-of-circular-names`(2) and
{prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant` the entropy of $\sigma$ for $\nu$ is $0$ as well.
:::

(sec-branches-and-inverses-of-circular-shifts)=
## Branches and inverses of circular shifts

If the sequence $\varphi(y)$ is read backwards, then the $n$-copies become reversed words. An odd element $g$ of a group of the tree acts on
the classes of the words of a word system, which are words over the classes of the stage before, and it reverses the order of their letters.
So it can compensate the reversal, if the $n$-copy of type $w$ is replaced by one of type $v$ with $[v]_s=g[w]_s$. The spacers do not fit
exactly, because $c_n(w)$ begins with $B_n$ spacers, while the reversed word $c_n(v)^R$ begins with $E_n$ spacers. The following lemma shows
that a shift by the number $E_n$ corrects this at all stages simultaneously.

:::{prf:lemma} Reflection of locations
:label: lem-reflected-locations

Let a word system of a tree of unbounded height and a sequence $(\ell_n)$ of repetitions be given. For $n\geq0$ let
$\theta_n\colon\{0,1,\dots,q_n-1\}\to\{0,1,\dots,q_n-1\}$ be the map with

$$
\theta_n(t)\equiv-1-t-E_n\pmod{q_n}.
$$

Then $\theta_n(\theta_n(t))=t$, and $\theta_n(t+1)=\theta_n(t)-1$ if $t+1<q_n$ and $\theta_n(t)\geq1$.

Let $s\geq1$, let $n\geq r(s)$, and let $g\in G_s^n$ be odd. Let $v,w\in W_{n+1}$ with $[v]_s=g[w]_s$, where $v=v_1\cdots v_{k_n}$ and
$w=w_1\cdots w_{k_n}$ with $v_a,w_a\in W_n$. Let $t\in\{0,1,\dots,q_{n+1}-1\}$ have the coordinates $(i,a,\tau)$, and suppose that

$$
q_n\leq\tau<\ell_nq_n-3q_n .
$$ (eq-inner-locations)

Let $a'=k_n+1-a$. Then there is a number $t'\in\{0,1,\dots,q_n-1\}$ with

$$
\pi_n(w,t)=(w_a,t'),\qquad\pi_n(v,\theta_{n+1}(t))=(v_{a'},\theta_n(t')),\qquad[v_{a'}]_s=g[w_a]_s .
$$

At most $4q_{n+1}/\ell_n$ numbers $t\in\{0,1,\dots,q_{n+1}-1\}$ do not satisfy {eq}`eq-inner-locations`.
:::

:::{prf:proof}
The first assertions follow from the definition of $\theta_n$. Since $n\geq r(s)$, we have $s\leq d_n$ by
{prf:ref}`prop-stages-of-a-tree`(1), and $g$ acts on $X_s^{n+1}$ by $gx=g\star x$. Since $g$ is odd, the word $[v]_s=g\star[w]_s$ has the
letter $g[w_{k_n+1-c}]_s$ at the place $c$. For $c=a'$ this is $[v_{a'}]_s=g[w_a]_s$.

By {eq}`eq-inner-locations` we have $q_n-j_i\leq\tau<\ell_nq_n-j_i$. So $\pi_n(w,t)=(w_a,t')$ with $t'\equiv\tau+j_i$ modulo $q_n$. By
{prf:ref}`prop-spacers-of-circular-words`(3) we have $E_{n+1}<2q_n$, and so $\tau+E_{n+1}<\ell_nq_n$. Hence $t+E_{n+1}$ has the coordinates
$(i,a,\tau+E_{n+1})$, and $\theta_{n+1}(t)=q_{n+1}-1-t-E_{n+1}$. From $q_{n+1}-1=(q_n-1)L_n+(k_n-1)\ell_nq_n+(\ell_nq_n-1)$ we see that
$\theta_{n+1}(t)$ has the coordinates

$$
(q_n-1-i,\;a',\;\tau'),\qquad\tau'=\ell_nq_n-1-\tau-E_{n+1}.
$$

By {eq}`eq-inner-locations` we have $\tau'\leq\ell_nq_n-1-q_n$, and $\tau'\geq\ell_nq_n-1-(\ell_nq_n-3q_n-1)-(2q_n-1)=q_n+1$. Let
$j'=j_{q_n-1-i}$. Then $q_n-j'\leq\tau'<\ell_nq_n-j'$, because $0\leq j'<q_n$. So $\pi_n(v,\theta_{n+1}(t))=(v_{a'},t'')$ with
$t''\equiv\tau'+j'$ modulo $q_n$. By {prf:ref}`prop-spacers-of-circular-words`(1) and {eq}`eq-numbers-of-end-spacers` we have $j'\equiv
j_{q_n-1}-j_i$ and $E_{n+1}=E_n+j_{q_n-1}$. Therefore

$$
t''\equiv-1-\tau-E_n-j_{q_n-1}+j_{q_n-1}-j_i\equiv-1-t'-E_n\pmod{q_n},
$$

that is, $t''=\theta_n(t')$.

For given $i$ and $a$ at most $4q_n$ of the numbers $\tau\in\{0,1,\dots,\ell_nq_n-1\}$ do not satisfy {eq}`eq-inner-locations`. This holds
also if $\ell_n<4$. There are $q_nk_n$ pairs $(i,a)$, and $4q_n^2k_n=4q_{n+1}/\ell_n$.
:::

:::{prf:theorem} A branch gives an isomorphism with the inverse
:label: thm-branch-gives-isomorphism-with-the-inverse

Let a word system of a tree $\mathcal{T}$ on $\mathbb{N}$ of unbounded height be given, let $(\ell_n)$ be a sequence of repetitions, and let
$Y$, $S$, $\lambda$, and $\nu$ belong to the circular shift $\sigma$ of the word system with these repetitions, as in
{prf:ref}`def-circular-shift`. Suppose that $\mathcal{T}$ has an infinite branch. Then there is a measure-preserving map $\Theta\colon Y\to
Y$ with

$$
\Theta(\Theta(y))=y\qquad\text{and}\qquad\Theta(S(y))=S^{-1}(\Theta(y))
$$

for almost every $y\in Y$. In particular $S$ is isomorphic modulo null sets to $S^{-1}$ for the measure $\lambda$, and the circular shift
$\sigma$ is isomorphic modulo null sets to its inverse $\sigma^{-1}$ for the measure $\nu$.
:::

:::{prf:proof}
Let $x$ be an infinite branch of $\mathcal{T}$, and let $g_s=x|s$ for $s\geq1$. By {prf:ref}`prop-coherent-odd-elements-and-branches`(1) the
$g_s\in G_s(\mathcal{T})$ are odd, and $\rho(g_{s+1})=g_s$. For $i\geq1$ let $M_i$ be the least $n$ with $x|i\in\mathcal{T}_n$, and let
$N_i=r(i)-1$. The numbers $M_i$ increase strictly with $i$, because every initial segment of a node comes before it in the enumeration. By
{prf:ref}`prop-stages-of-a-tree`(1) we have $d_{r(i)}=i$, and so $N_1<N_2<\cdots$. In particular $r(i)\geq i$. Since $\mathcal{T}_{M_i}$ has
a node of length $i$, we have $M_i\geq r(i)>N_i$. Finally $g_i\in G_i^{M_i}\subseteq G_i^n$ for $n\geq M_i$.

*Reflections at the stages $M_i$.* Let $i\geq1$ and $M=M_i$. The element $g_i$ acts on $X_i^M$ without fixed points, because the action is
free and $g_i\neq0$, and $g_i(g_ic)=c$ for $c\in X_i^M$. By {prf:ref}`prop-uniform-distribution-of-old-words`(1) all classes in $X_i^M$ have
the same number of elements. We choose for every pair $\{c,g_ic\}$ a bijection between the classes $c$ and $g_ic$. These bijections and
their inverses form a map $\beta_i\colon W_M\to W_M$ with

$$
\beta_i(\beta_i(w))=w,\qquad[\beta_i(w)]_i=g_i[w]_i\qquad(w\in W_M).
$$

Let $\Theta_i\colon\Lambda_M^*\to\Lambda_M^*$ be the map with $\Theta_i(*)=*$ and $\Theta_i(w,t)=(\beta_i(w),\theta_M(t))$, where $\theta_M$
is the map of {prf:ref}`lem-reflected-locations`. Then $\Theta_i\circ\Theta_i$ is the identity. For $y\in Y$ let

$$
z_i(y)=\pi_{M_i,N_i}\big(\Theta_i(y_{M_i})\big)\in\Lambda_{N_i}^* .
$$

Since $\Theta_i$ is a bijection that fixes $*$, {prf:ref}`thm-measure-of-a-circular-system` shows that $\Theta_i(y_{M_i})$ has the same
distribution as $y_{M_i}$. So $z_i(y)$ has the same distribution as $\pi_{M_i,N_i}(y_{M_i})=y_{N_i}$. Hence the maps $z_i$ satisfy the
condition (a) of {prf:ref}`prop-maps-into-a-circular-system` for the probability space $(Y,\lambda)$ and the numbers $N_i$ with $i\geq1$.

*Descent.* Let $1\leq i<i'$. We compare $\Theta_{i'}(y_{M_{i'}})$ with $y$ at the stage $M_i$. For $M_i\leq n<M_{i'}$ let $U_n$ be the set
of the $y\in Y$ with $y_{n+1}=(w,t)\neq*$ such that $t$ does not satisfy {eq}`eq-inner-locations`. {prf:ref}`lem-reflected-locations` and
{eq}`eq-measure-of-a-location` give $\lambda(U_n)\leq4/\ell_n$. We claim that for every $y\in Y$ outside the sets $U_n$ with $M_i\leq
n<M_{i'}$ and with $y_{M_{i'}}\neq*$

$$
y_{M_i}=(w,t)\neq*,\quad\pi_{M_{i'},M_i}\big(\Theta_{i'}(y_{M_{i'}})\big)=(v,\theta_{M_i}(t))\quad\text{with }[v]_i=g_i[w]_i .
$$ (eq-descent-of-reflections)

We show by descending induction that for $M_i\leq n\leq M_{i'}$ the corresponding assertion holds with $n$ in the place of $M_i$ in the
three indices $y_n$, $\pi_{M_{i'},n}$, and $\theta_n$, and with $[v]_i=g_i[w]_i$ for a word $v\in W_n$. For $n=M_{i'}$ we have $y_n=(w,t)$
and $v=\beta_{i'}(w)$ with $[v]_{i'}=g_{i'}[w]_{i'}$. By {prf:ref}`def-word-system-of-a-tree`(2) and $\rho(g_{s+1})=g_s$ it follows that
$[v]_s=g_s[w]_s$ for $s=i',i'-1,\dots,i$. If the assertion holds for $n+1$ with $M_i\leq n<M_{i'}$, then {prf:ref}`lem-reflected-locations`
with $s=i$ and $g=g_i$ applies, because $n\geq M_i\geq r(i)$, $g_i\in G_i^n$, and $y\notin U_n$. It gives the assertion for $n$.

*Agreement.* Let $i\geq1$, let $(v,t),(v',t)\in\Lambda_{M_i}$ with $[v]_i=[v']_i$, and let $K=k_{N_i}k_{N_i+1}\cdots k_{M_i-1}$. By
{prf:ref}`prop-counting-locations`(2), for the pair $(M_i,N_i)$, either both $\pi_{M_i,N_i}(v,t)$ and $\pi_{M_i,N_i}(v',t)$ are $*$, or they
consist of the letters of the expansions $v^{(N_i)}$ and $v'^{(N_i)}$ at the same place $\kappa(t)$ and of the same number $\delta(t)$. By
{prf:ref}`prop-agreement-of-equivalent-words` with $s=i$ there is a set of $K/p_{r(i)}$ places in $\{1,\dots,K\}$, which does not depend on
$v$ and $v'$, such that the letters are equal if $\kappa(t)$ does not belong to it. Let $V_i\subseteq\{0,1,\dots,q_{M_i}-1\}$ be the set of
the $t$ for which $\kappa(t)$ is defined and belongs to this set. Since $\kappa$ takes every value equally often, $V_i$ has at most
$q_{M_i}/p_{r(i)}$ elements. So

$$
\pi_{M_i,N_i}(v,t)=\pi_{M_i,N_i}(v',t)\qquad\text{if }[v]_i=[v']_i\text{ and }t\notin V_i .
$$ (eq-agreement-of-locations)

*Definition of $\Theta$.* We verify the condition (b) of {prf:ref}`prop-maps-into-a-circular-system`. Let $i\geq1$ and $i'=i+1$. If
$y_{M_{i+1}}=*$, then $y_{M_i}=*$, and both $\pi_{N_{i+1},N_i}(z_{i+1}(y))$ and $z_i(y)$ are $*$. If $y_{M_{i+1}}\neq*$ and $y$ does not
belong to the sets $U_n$ with $M_i\leq n<M_{i+1}$, then {eq}`eq-descent-of-reflections` holds. Since $N_i<N_{i+1}<M_{i+1}$ and
$N_i<M_i<M_{i+1}$, we have

$$
\begin{aligned}
\pi_{N_{i+1},N_i}(z_{i+1}(y))&=\pi_{M_{i+1},N_i}\big(\Theta_{i+1}(y_{M_{i+1}})\big)=\pi_{M_i,N_i}(v,\theta_{M_i}(t)),\\
z_i(y)&=\pi_{M_i,N_i}(\beta_i(w),\theta_{M_i}(t)),
\end{aligned}
$$

and $[v]_i=g_i[w]_i=[\beta_i(w)]_i$. By {eq}`eq-agreement-of-locations` the two locations are equal if $\theta_{M_i}(t)\notin V_i$. Since
$\theta_{M_i}$ is a bijection, the set of the $y$ with $y_{M_i}=(w,t)$ and $\theta_{M_i}(t)\in V_i$ has at most the measure $1/p_{r(i)}$. So

$$
\lambda(\{y:\pi_{N_{i+1},N_i}(z_{i+1}(y))\neq z_i(y)\})\leq\sum_{M_i\leq n<M_{i+1}}\frac4{\ell_n}+\frac1{p_{r(i)}} .
$$

The sum of the right-hand sides over $i\geq1$ is finite, because the intervals $[M_i,M_{i+1})$ are disjoint, $r(i)\geq i$, and
$p_n>2^{n+4}$. By {prf:ref}`prop-maps-into-a-circular-system`(1) there is a measure-preserving map $\Theta\colon Y\to Y$ such that for
almost every $y$ we have $\Theta(y)_{N_i}=z_i(y)$ for all large $i$.

*Equivariance.* For almost every $y\in Y$ the following holds for all large $i$. We have $z_i(y)=\Theta(y)_{N_i}=(v,\delta)$ with
$\delta\geq1$, because $\Theta(y)\in Y$, and $y_{M_i}=(w,t)$ with $t+1<q_{M_i}$, because $y\in Y$. Then $(Sy)_{M_i}=(w,t+1)$.
{prf:ref}`prop-counting-locations`(1) for the location $(\beta_i(w),\theta_{M_i}(t))$, whose image is $(v,\delta)$, and for $d=-1$ shows
that $\theta_{M_i}(t)\geq1$ and that the image of $(\beta_i(w),\theta_{M_i}(t)-1)$ under $\pi_{M_i,N_i}$ is $(v,\delta-1)$. Since
$\theta_{M_i}(t+1)=\theta_{M_i}(t)-1$ by {prf:ref}`lem-reflected-locations`, this means that $z_i(Sy)=(v,\delta-1)$. By
{prf:ref}`prop-maps-into-a-circular-system`(2), with $R=S$ and $\varepsilon=-1$, we have $\Theta(S(y))=S^{-1}(\Theta(y))$ for almost every
$y$.

*The square of $\Theta$.* Let $i\geq1$, and let $\varepsilon_i=5\sum_{n\geq M_i}1/\ell_n$. We claim that the set of the $y\in Y$ with

$$
y_{M_i}=(w,t)\neq*,\qquad\Theta(y)_{M_i}=(v,\theta_{M_i}(t))\quad\text{with }[v]_i=g_i[w]_i
$$ (eq-reflection-in-the-limit)

has at least the measure $1-\varepsilon_i$. Let $i'>i$ with $N_{i'}\geq M_i$. If $\Theta(y)_{N_{i'}}=z_{i'}(y)$, then
$\Theta(y)_{M_i}=\pi_{N_{i'},M_i}(z_{i'}(y))=\pi_{M_{i'},M_i}(\Theta_{i'}(y_{M_{i'}}))$. If moreover $y_{M_{i'}}\neq*$ and $y$ does not
belong to the sets $U_n$ with $M_i\leq n<M_{i'}$, then {eq}`eq-reflection-in-the-limit` follows from {eq}`eq-descent-of-reflections`. Let
$\gamma_{i'}$ be the measure of the set of the $y$ with $\Theta(y)_{N_{i'}}=z_{i'}(y)$. So the measure in question is at least

$$
\gamma_{i'}-\sum_{n\geq M_{i'}}\frac1{\ell_n}-\sum_{M_i\leq n<M_{i'}}\frac4{\ell_n}\geq\gamma_{i'}-\varepsilon_i .
$$

We have $\gamma_{i'}\to1$ for $i'\to\infty$. This proves the claim.

Let $y$ satisfy {eq}`eq-reflection-in-the-limit`. Since $\theta_{M_i}(\theta_{M_i}(t))=t$, we have

$$
z_i(\Theta(y))=\pi_{M_i,N_i}(\beta_i(v),t),\qquad[\beta_i(v)]_i=g_i[v]_i=g_i(g_i[w]_i)=[w]_i .
$$

By {eq}`eq-agreement-of-locations` it follows that $z_i(\Theta(y))=\pi_{M_i,N_i}(w,t)=y_{N_i}$ if $t\notin V_i$. Hence

$$
\lambda(\{y:z_i(\Theta(y))=y_{N_i}\})\geq1-\varepsilon_i-\frac1{p_{r(i)}} .
$$

Since $\Theta$ is measure-preserving, the set of the $y$ with $\Theta(\Theta(y))_{N_i}=z_i(\Theta(y))$ has the measure $\gamma_i$, which
tends to $1$ for $i\to\infty$. So the measure of $A_i=\{y:\Theta(\Theta(y))_{N_i}=y_{N_i}\}$ tends to $1$. Since
$y_{N_i}=\pi_{N_{i+1},N_i}(y_{N_{i+1}})$ for all points of $Y$, we have $A_{i+1}\subseteq A_i$. Hence $\lambda(A_i)=1$ for every $i\geq1$.
For almost every $y$ the points $\Theta(\Theta(y))$ and $y$ have the same terms with all indices $N_i$, and so they are equal.

*Conclusion.* By {prf:ref}`thm-isomorphism-by-almost-inverse-maps`, with $\Theta$ for both maps, $S$ and $S^{-1}$ are isomorphic modulo null
sets. By {prf:ref}`prop-cuts-of-circular-names`(2) the map $S$ is isomorphic modulo null sets to $\sigma$, and $S^{-1}$ to $\sigma^{-1}$.
The last assertion follows from {prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`.
:::

% history

Circular systems were introduced by Foreman and Weiss as symbolic models of the smooth diffeomorphisms that are obtained by the method of
approximation by conjugation of Anosov and Katok (p. 6 and Section 3.2, p. 33 of the arXiv version of {cite}`ForemanWeiss2019`). The
circular operator {eq}`eq-circular-operator` and the recursion {eq}`eq-circular-recursion`, with the condition that the sum of the numbers
$1/\ell_n$ is finite, are given in this form in their paper (Section 3.2, pp. 33–36 of the arXiv version of {cite}`ForemanWeiss2019`). It
also contains the unique readability of the circular words, the statement that a circular system has zero topological entropy, and the
statement that a strongly uniform circular system has a unique invariant measure without atoms (Lemma 45, p. 34, Remark 52, p. 37, and
Section 3.6, p. 42 of the arXiv version of {cite}`ForemanWeiss2019`). The locators for this paper refer to version 1 of arXiv:1703.07093.

The main theorem of the same paper says that the circular operator induces an isomorphism between two categories, that of the systems that
are based on a fixed odometer and that of the circular systems with given numbers $k_n$ and $\ell_n$. The morphisms are certain joinings,
which preserve or reverse the underlying odometer or rotation, and isomorphisms go to isomorphisms (Theorem 1, p. 7 of the arXiv version of
{cite}`ForemanWeiss2019`). Foreman and Weiss used this theorem, together with the words of Foreman, Rudolph, and Weiss
{cite:p}`ForemanRudolphWeiss2011`, to prove that the set of the pairs of isomorphic ergodic diffeomorphisms of the torus that preserve the
area is a complete analytic set, and so not a Borel set (Corollary 4, p. 5 of the arXiv version of {cite}`ForemanWeiss2022`). There a tree
has an infinite branch if and only if the diffeomorphism that is attached to it is isomorphic to its inverse (Theorem 2, p. 5 of the arXiv
version of {cite}`ForemanWeiss2022`). The locators for this paper refer to version 2 of arXiv:1705.04414.

Banerjee and Kunde proved that uniform circular systems are isomorphic to real-analytic diffeomorphisms of the torus that preserve the area,
if the numbers $k_n$, the numbers $\ell_n$, and the numbers of the words tend to infinity, the numbers $\ell_n$ grow sufficiently fast, and
the numbers of the words satisfy a divisibility condition (Theorem G, p. 36 of version 2 of arXiv:1705.05079 of {cite}`BanerjeeKunde2022`).
Gerber and Kunde applied the circular operator to words for which long factors of words of different classes have a large insertion-deletion
distance, and they showed that the separation passes to the circular words (Section 10.4 and Proposition 91, pp. 71–75 of the arXiv version
of {cite}`GerberKunde2025`). For this they used the scales $D_n$ of {prf:ref}`def-rapid-repetitions` ((10.3), p. 72 of the arXiv version of
{cite}`GerberKunde2025`). The locators for their paper refer to version 2 of arXiv:2109.06086.

The growth condition {eq}`eq-rapid-repetitions`, the bounds in {prf:ref}`prop-separation-of-circular-words`, the characterisation of the
cuts, the entropy estimate, and the isomorphism of {prf:ref}`thm-branch-gives-isomorphism-with-the-inverse` are from a preprint of Lupini of
December 2026, which has not been refereed (Section 3, pp. 9–13 of {cite}`LupiniFiveTorus2026`). The number $\alpha_1$ is $1/4$ there. The
preprint presents the isomorphism as a direct version, for these words, of a part of the theorem of Foreman and Weiss on the two categories
(Section 3.2, p. 12 of {cite}`LupiniFiveTorus2026`). It obtains the invariant measure as a limit of distributions of marked words, and the
isomorphism from a limit of joinings. On this page the measure is defined by the locations, and the isomorphism is the pointwise limit of
the reflections $\Theta_i$, which yields an isomorphism whose square is the identity. The preprint bounds the entropy by a count of names,
and this page by the conditional entropy of the locations.
