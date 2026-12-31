(sec-projectivity-constants-countable-sums)=
# Projectivity constants of countable sums of Banach lattices

The projectivity constant of a countable sum of Banach lattices measures how much the norm of a lattice homomorphism on the sum must be
allowed to grow when it is lifted along a quotient map.

For example, let $X$ be the space of all sequences $x=(x_1,x_2,\dots)$ in $\ell^1$ with $\sum_i\|x_i\|_1<\infty$, with the coordinatewise
order. Consider the numbers $\lambda\geq1$ for which every lattice homomorphism $T$ of $X$ into a quotient $E/J$ of a Banach lattice $E$ by
a closed ideal lifts to a lattice homomorphism $S\colon X\to E$ with $\|S\|\leq\lambda\|T\|$. For the norm $\|x\|=\sum_i\|x_i\|_1$ they are
the numbers $\lambda>1$. For the norm $\frac12\sum_i\|x_i\|_1+\frac12\sup_i\|x_i\|_1$ they are the numbers $\lambda\geq2$, and for the norm
$\max\{\frac12\sum_i\|x_i\|_1,\sup_i\|x_i\|_1\}$ they are the numbers $\lambda>2$. So the infimum of these numbers, which is the
projectivity constant of $X$, does not determine them. For finite sums of separable $1^+$-projective Banach lattices the infimum never has
the lifting property.

This page contains, as its main results, the exact set of the admissible factors of a countable absolute sum of separable $1^+$-projective
Banach lattices for an arbitrary absolute norm ({prf:ref}`thm-countable-sums-constant`); its description by locally finite covers of a part
of the index set if every summand either has no order unit or has the positive dual constant $1$ ({prf:ref}`thm-cover-criterion`), with the
resulting formula for the projectivity constant ({prf:ref}`cor-cover-constant`); the characterisation of the semiprojective countable sums
({prf:ref}`cor-countable-sums-semiprojective`); infinite sums of spaces $\ell^1(I)$ ({prf:ref}`thm-infinite-sums-ell-one`); the Banach
lattices that are the completion of $c_{00}(\mathbb{N})$ for a norm that is invariant under permutations
({prf:ref}`thm-symmetric-atomic-norms`); and the theorem that the completion of $c_{00}(I)$ for an absolute norm, where $I$ is countable, is
$\infty$-projective if and only if it is lattice isomorphic to an $\ell^1$-sum of finite-dimensional Banach lattices
({prf:ref}`thm-atomic-norms-windows`).

It also contains the chronological constant, on which the first result rests ({prf:ref}`def-chronological-constant`), with its rules
({prf:ref}`prop-chronological-constant`) and its form for weights $0$ and $1$ ({prf:ref}`prop-chronological-covers`); the lower estimate for
the norms of linear sections ({prf:ref}`lem-chronological-necessity`); an example in which the constant is an admissible factor although the
margins cannot be chosen separately for each summand ({prf:ref}`ex-position-margins`); a criterion for arbitrary separable summands
({prf:ref}`thm-block-sections`); the reduction of arbitrary sums to countable ones ({prf:ref}`prop-countable-restrictions`); norms with the
same projectivity constant and different sets of admissible factors ({prf:ref}`ex-endpoint-behaviour`); the comparison of locally finite
covers with partitions into intervals ({prf:ref}`prop-window-covers` and {prf:ref}`cor-mixed-partition-norms`); a criterion with weighted
intervals and its dual form ({prf:ref}`prop-weighted-windows`); and a $1^+$-projective Banach lattice that is not isometrically lattice
isomorphic to an $\ell^1$-sum of finite-dimensional Banach lattices ({prf:ref}`ex-overlap-norm`).

**Conventions.** The conventions of [](#sec-absolute-sums-banach-lattices) and [](#sec-projectivity-constants-finite-sums) are used. In
particular vector spaces are real, $\mathbb{N}=\{1,2,\dots\}$, countable sets may be finite, and suprema of empty sets of nonnegative
numbers are $0$. For an absolute norm $\rho$ on $c_{00}(\Gamma)$ ({prf:ref}`def-absolute-norm`) and Banach lattices $X_i$, $i\in\Gamma$, the
absolute sum $X=\bigl(\bigoplus_{i\in\Gamma}X_i\bigr)_\rho$ ({prf:ref}`def-absolute-sum`) is a completion of the space of the families with
finite support, with the norm $\rho((\|x_i\|)_i)$ ({prf:ref}`prop-absolute-sum-rules`(1)). By {prf:ref}`prop-absolute-sum-rules`(6) it is no
restriction to assume that $\rho$ is normalised. If $\rho$ is normalised, the canonical maps $\iota_i\colon X_i\to X$ are isometric lattice
homomorphisms, and the coordinate maps $\pi_i\colon X\to X_i$ are contractive lattice homomorphisms ({prf:ref}`prop-absolute-sum-rules`(3)).
For $A\subseteq\Gamma$ the band projection of $X$ onto the sum over $A$ is $P_A$, and $\rho_A$ is the restriction of $\rho$ to $c_{00}(A)$.
The norm dual to $\rho$ is $\rho^*$, and $\gamma(A)$ is the positive dual constant of a Banach lattice $A\neq\{0\}$
({prf:ref}`def-positive-dual-constant`). The free generators of $\mathrm{FBL}(\mathbb{N})$ are $d_1,d_2,\dots$
({prf:ref}`prop-free-lattice-set`). Lattice quotient maps, lifts, and admissible factors are those of {prf:ref}`def-lattice-quotient-map`
and {prf:ref}`def-projective-banach-lattice`. A *section* of a lattice quotient map $q\colon E\to F$ is a linear map $S\colon F\to E$ with
$qS=\mathrm{id}_F$.

(sec-chronological-constants)=
## Chronological constants

The ordered constant of a finite sum ({prf:ref}`def-ordered-constant`) is computed with lists of the summands, in which each summand is
compared with all later ones. If there are infinitely many summands, each of them is treated infinitely often, and at every step it can only
be compared with finitely many others, which have to be chosen in advance.

:::{prf:definition} Chronological constant
:label: def-chronological-constant

Let $K$ be a nonempty countable set, $\rho$ a normalised absolute norm on $c_{00}(K)$, and $\gamma=(\gamma_i)_{i\in K}$ a family of numbers
in $[0,1]$. Fix a sequence $i(1),i(2),\dots$ in $K$ in which every element of $K$ occurs infinitely often. Let
$\mathcal{C}=(C_n)_{n\in\mathbb{N}}$ be a sequence of finite subsets of $K$ with $C_1\subseteq C_2\subseteq\cdots$ and $i(n)\in C_n$ for all
$n$.

A *selection* consists of a finite nonempty set $H\subseteq K$ and of numbers $n_i\in\mathbb{N}$ with $i(n_i)=i$ for $i\in H$, the
*positions* of the selection. For a selection, an element $z\in c_{00}(K)$ with $z\geq0$ and $\operatorname{supp}z\subseteq H$, and $i\in H$
let

$$
 r_i(z)=z_ie_i+\sum_{\substack{j\in H\cap C_{n_i}\\ n_j>n_i}}\gamma_jz_je_j\in c_{00}(K).
$$ (eq-chronological-row)

We call $r_i(z)$ the *row* of $i$. It depends also on $\gamma$, on $\mathcal{C}$, and on the selection. Let $D(\mathcal{C})\in[1,\infty]$ be
the supremum of the numbers $\rho^*(z)$ over all selections and all such $z$ with $\rho^*(r_i(z))\leq1$ for every $i\in H$. It is at least
$1$, because $H=\{i\}$ and $z=e_i$ are allowed. The *chronological constant* of $\rho$ and $\gamma$ is

$$
 D_{\mathrm{seq}}(\rho,\gamma)=\inf_{\mathcal{C}}D(\mathcal{C})\in[1,\infty].
$$

Let $\Lambda(\rho,\gamma)$ be the set of all real numbers $\lambda\geq1$ for which there are a sequence $\mathcal{C}$ of this kind and
numbers $\theta_n\in(0,1]$, $n\in\mathbb{N}$, such that, for all selections and all $z\in c_{00}(K)$ with $z\geq0$ and
$\operatorname{supp}z\subseteq H$,

$$
 \rho^*(r_i(z))\leq1+\theta_{n_i}\ \text{ for all }i\in H\quad\Longrightarrow\quad\rho^*(z)\leq\lambda .
$$ (eq-chronological-margins)

The numbers $\theta_n$ are called *margins*. These names are not established terms. They are used on this page and on the pages that cite
this definition.
:::

The number $n$ is a step in a construction. At the step $n$ the summand with the index $i(n)$ is treated, and $C_n$ is the finite set of the
summands with which it is compared. The next proposition shows that the choice of the sequence $i(n)$ does not matter.

:::{prf:proposition} Rules for the chronological constant
:label: prop-chronological-constant

Let $K$, $\rho$, and $\gamma$ be as in {prf:ref}`def-chronological-constant`.

1. The number $D_{\mathrm{seq}}(\rho,\gamma)$ and the set $\Lambda(\rho,\gamma)$ do not depend on the sequence $i(1),i(2),\dots$.
1. Every real number $\lambda>D_{\mathrm{seq}}(\rho,\gamma)$ belongs to $\Lambda(\rho,\gamma)$, and every $\lambda\in\Lambda(\rho,\gamma)$
   satisfies $\lambda\geq D_{\mathrm{seq}}(\rho,\gamma)$ and $\lambda>1$.
1. For every finite nonempty set $F\subseteq K$

   $$
    \begin{aligned}
    D_{\mathrm{ord}}(\rho_F,\gamma|_F)&\leq D_{\mathrm{seq}}(\rho,\gamma)\\
    &\leq\sup\Bigl\{\rho^*\Bigl(\sum_{i\in F'}e_i\Bigr):F'\subseteq K\text{ finite and nonempty}\Bigr\},
    \end{aligned}
   $$

   where the ordered constant is formed with any enumeration of $F$. It does not depend on the enumeration, because
   {prf:ref}`def-ordered-constant` uses all permutations.
1. If $K$ is finite, then $D_{\mathrm{seq}}(\rho,\gamma)=D_{\mathrm{ord}}(\rho,\gamma)$, and this number does not belong to
   $\Lambda(\rho,\gamma)$.
1. If $\gamma'\in[0,1]^K$ and $\gamma_i\leq\gamma'_i$ for all $i\in K$, then $\Lambda(\rho,\gamma)\subseteq\Lambda(\rho,\gamma')$ and
   $D_{\mathrm{seq}}(\rho,\gamma')\leq D_{\mathrm{seq}}(\rho,\gamma)$.
:::

:::{prf:proof}
The norm $\rho^*$ is a normalised absolute norm ({prf:ref}`prop-absolute-norm-rules`(4)). So it is monotone in the moduli of the
coordinates, and $|z_i|\leq\rho^*(z)$ for all $i$ and $z$ ({prf:ref}`prop-absolute-norm-rules`(1) and (2)).

(1) Let $i'(1),i'(2),\dots$ be another sequence in which every element of $K$ occurs infinitely often. There are $n(1)<n(2)<\cdots$ with
$i(n(k))=i'(k)$ for all $k$. Let $\mathcal{C}=(C_n)$ be a sequence of sets for the first sequence, and put $C'_k=C_{n(k)}$. This is a
sequence of sets for the second one. If $H$ and $(k_i)_{i\in H}$ form a selection for the second sequence, then $H$ and $(n(k_i))_{i\in H}$
form a selection for the first one, and the rows of every $z$ are the same, since $n(k_j)>n(k_i)$ if and only if $k_j>k_i$. So
$D(\mathcal{C}')\leq D(\mathcal{C})$. If $\mathcal{C}$ and $(\theta_n)$ satisfy {eq}`eq-chronological-margins` for $\lambda$, then so do
$\mathcal{C}'$ and $(\theta_{n(k)})_k$. The two sequences can be exchanged, and this proves (1).

(2) Let $\lambda>D_{\mathrm{seq}}(\rho,\gamma)$. Choose $\mathcal{C}$ with $D(\mathcal{C})<\lambda$ and then $\theta\in(0,1]$ with
$(1+\theta)D(\mathcal{C})\leq\lambda$. Let $\theta_n=\theta$ for all $n$. If all rows of $z$ have $\rho^*$-norm at most $1+\theta$, then all
rows of $(1+\theta)^{-1}z$ have $\rho^*$-norm at most $1$, and $\rho^*(z)\leq(1+\theta)D(\mathcal{C})\leq\lambda$. So
$\lambda\in\Lambda(\rho,\gamma)$. Conversely let $\lambda\in\Lambda(\rho,\gamma)$, with $\mathcal{C}$ and $(\theta_n)$. Then
{eq}`eq-chronological-margins` shows that $D(\mathcal{C})\leq\lambda$. For $H=\{i(1)\}$ with the position $1$ and $z=(1+\theta_1)e_{i(1)}$
the only row is $z$, and {eq}`eq-chronological-margins` gives $\lambda\geq1+\theta_1>1$.

(3) Let $F$ have the elements $h_1,\dots,h_m$, let $\pi$ be a permutation of $\{1,\dots,m\}$, and let $z\in K_\pi(\rho_F,\gamma|_F)$,
continued by $0$ to $K$. Let $\mathcal{C}$ be any sequence as in the definition. Since every element of $K$ occurs infinitely often, there
are positions with $n_{h_{\pi(1)}}<\dots<n_{h_{\pi(m)}}$. The row of $h_{\pi(k)}$ is at most equal to the vector in the $k$-th condition of
{eq}`eq-ordered-constraints`, because its sum runs only through elements of $C_{n_{h_{\pi(k)}}}$. Since $(\rho_F)^*=(\rho^*)_F$
({prf:ref}`prop-absolute-norm-rules`(4)), all rows have $\rho^*$-norm at most $1$, and $\rho^*(z)\leq D(\mathcal{C})$. This proves the first
inequality. If $\rho^*(r_i(z))\leq1$ for all $i\in H$, then $z_i\leq1$ for all $i\in H$, and $\rho^*(z)\leq\rho^*(\sum_{i\in H}e_i)$. This
proves the second one.

(4) Let $C_n=K$ for all $n$. Let $H$, $(n_i)$, and $z$ be such that $\rho^*(r_i(z))\leq1$ for all $i\in H$. Enumerate $K$ in such a way that
the elements of $H$ come first, in the order of their positions. For this order $z$ satisfies the conditions {eq}`eq-ordered-constraints`:
the vectors for the elements of $H$ are the rows, and the other vectors are $0$. So $\rho^*(z)\leq D_{\mathrm{ord}}(\rho,\gamma)$, and
$D_{\mathrm{seq}}(\rho,\gamma)\leq D(\mathcal{C})\leq D_{\mathrm{ord}}(\rho,\gamma)$. The other inequality is contained in (3) for $F=K$.

Let $\lambda\in\Lambda(\rho,\gamma)$, with $\mathcal{C}$ and $(\theta_n)$. There is $z$ in some set $K_\pi(\rho,\gamma)$ with
$\rho^*(z)=D_{\mathrm{ord}}(\rho,\gamma)$. Choose positions as in the proof of (3), with $H=K$, and let $\theta>0$ be the minimum of
$\theta_{n_i}$ for $i\in K$. The rows of $(1+\theta)z$ have $\rho^*$-norm at most $1+\theta$, so
$\lambda\geq(1+\theta)D_{\mathrm{ord}}(\rho,\gamma)>D_{\mathrm{ord}}(\rho,\gamma)$.

(5) For the same $\mathcal{C}$, selection, and $z$ the rows formed with $\gamma$ are at most equal to the rows formed with $\gamma'$. So a
sequence $\mathcal{C}$ and margins that satisfy {eq}`eq-chronological-margins` for $\gamma$ also satisfy it for $\gamma'$. This gives the
inclusion, and the inequality follows from it by (2).
:::

(sec-countable-sums-factors)=
## The admissible factors of a countable sum

Let $X=\bigl(\bigoplus_{i\in K}X_i\bigr)_\rho$ for a nonempty countable set $K$, a normalised absolute norm $\rho$ on $c_{00}(K)$, and
separable Banach lattices $X_i\neq\{0\}$. Then $X$ is separable, and the families of finite support are dense in $X$
({prf:ref}`prop-absolute-sum-rules`(1) and (5)). So the open unit ball of $X$ contains a dense sequence of families of finite support. By
{prf:ref}`prop-free-quotient-section` the corresponding lattice homomorphism $q\colon\mathrm{FBL}(\mathbb{N})\to X$ is a lattice quotient
map, and the admissible factors of $X$ are the numbers $\lambda\geq1$ for which $q$ has a section of norm at most $\lambda$ that is a
lattice homomorphism. The next lemma concerns all bounded sections of $q$.

:::{prf:lemma} Norms of linear sections
:label: lem-chronological-necessity

Let $K$ be a nonempty countable set, $\rho$ a normalised absolute norm on $c_{00}(K)$, $(X_i)_{i\in K}$ a family of separable Banach
lattices different from $\{0\}$, $X=\bigl(\bigoplus_{i\in K}X_i\bigr)_\rho$, and $\gamma_i=\gamma(X_i)$. Let $a_1,a_2,\dots$ be a dense
sequence in the open unit ball of $X$ such that every $a_l$ has finite support, and let $q\colon\mathrm{FBL}(\mathbb{N})\to X$ be the
lattice homomorphism with $qd_l=a_l$ for $l\in\mathbb{N}$. Let $1\leq\lambda<\infty$, and let $R\colon X\to\mathrm{FBL}(\mathbb{N})$ be a
bounded linear map with $qR=\mathrm{id}_X$ and $\|R\|\leq\lambda$. Fix a sequence $i(1),i(2),\dots$ in $K$ in which every element of $K$
occurs infinitely often. There are finite sets $C_1\subseteq C_2\subseteq\cdots$ in $K$ with $i(n)\in C_n$ and numbers $\theta_n\in(0,1]$
and $p_n>0$ with the following property. For every selection $(H,(n_i)_{i\in H})$, all $z\in c_{00}(K)$ with $z\geq0$,
$\operatorname{supp}z\subseteq H$, and $\rho^*(r_i(z))\leq1+\theta_{n_i}$ for $i\in H$, and all $t\in c_{00}(K)$ with $t\geq0$ and
$\operatorname{supp}t\subseteq H$

$$
 \sum_{i\in H}z_it_i+\tfrac34\max_{i\in H}p_{n_i}t_i\leq\lambda\rho(t).
$$ (eq-chronological-necessity)
:::

:::{prf:proof}
Let $F=\mathrm{FBL}(\mathbb{N})$, realised as in {prf:ref}`prop-free-lattice-set` as a space of continuous functions on
$\Delta_{\mathbb{N}}=[-1,1]^{\mathbb{N}}$. Let $s_l=1-\|a_l\|$, so $0<s_l\leq1$, and let $P_N=P_{\{1,\dots,N\}}$ be the contractive lattice
homomorphisms of {prf:ref}`prop-free-lattice-truncations`. So $P_Nd_l$ is $d_l$ for $l\leq N$ and $0$ for $l>N$, and $P_Nf\to f$ for $f\in
F$.

*A strictly positive functional.* The points of $\Delta_{\mathbb{N}}$ with finite support that are different from $0$ and have rational
coordinates form a countable dense set. Enumerate it as $u_1,u_2,\dots$, let $c_k=\min\{s_l:u_k(l)\neq0\}\in(0,1]$, and put

$$
 h(f)=\sum_{k=1}^\infty2^{-k-3}c_kf(u_k)\qquad(f\in F).
$$

Since $|f(u_k)|\leq\|f\|$, this is a positive linear functional on $F$. If $f\geq0$ and $f\neq0$, then the continuous function $f$ is
positive at some $u_k$, and $h(f)>0$. Moreover

$$
 h(|d_l|)=\sum_{k:u_k(l)\neq0}2^{-k-3}c_k|u_k(l)|\leq\tfrac18s_l\qquad(l\in\mathbb{N}).
$$ (eq-chronological-strict-functional)

*The choice of the sets and of the numbers.* Put $N_0=0$. Let $n\geq1$, suppose that $N_{n-1}$ has been chosen, and let $i=i(n)$. By
{prf:ref}`cor-positive-bishop-phelps`(2), applied to $X_i$ and to the elements $|a_l(i)|$ with $l\leq N_{n-1}$, there are $g_n\in X_i^*$ and
$b_n\in X_i$ with $g_n\geq0$, $b_n\geq0$, $\|g_n\|=\|b_n\|=g_n(b_n)=1$, and

$$
 g_n(|a_l(i)|)\leq\gamma_i\|a_l(i)\|+2^{-n-3}s_l\qquad(1\leq l\leq N_{n-1}).
$$ (eq-chronological-earlier-rows)

For $n=1$ the last condition is empty. Since $qR\iota_ib_n=\iota_ib_n\neq0$, the number $p_n=h(|R\iota_ib_n|)$ is positive. The functionals
$g_n\pi_iqP_N$ on $F$ are positive, and for $N\to\infty$

$$
 g_n\bigl(\pi_iqP_NR\iota_ib_n\bigr)\to g_n(\pi_iqR\iota_ib_n)=g_n(b_n)=1 .
$$

So there is $N_n>N_{n-1}$ such that the positive functional $\Phi_n=g_n\pi_iqP_{N_n}$ satisfies

$$
 \Phi_n(R\iota_ib_n)>1-2^{-n-3}p_n .
$$ (eq-chronological-near-norming)

Finally let

$$
 C_n=\{i(1),\dots,i(n)\}\cup\bigcup_{l\leq N_n}\operatorname{supp}a_l,\qquad
 \theta_n=\tfrac14\min_{l\leq N_n}s_l .
$$

The sets $C_n$ are finite and increase, $i(n)\in C_n$, and $\theta_n\in(0,1]$. Since $q$, $\pi_i$, and $P_{N_n}$ are lattice homomorphisms
({prf:ref}`prop-lattice-homomorphisms`),

$$
 \Phi_n(|d_l|)=g_n(|a_l(i(n))|)\ \text{ for }l\leq N_n,\qquad\Phi_n(|d_l|)=0\ \text{ for }l>N_n .
$$ (eq-chronological-generator-values)

*The functional of a selection.* Let $H$, $(n_i)$, and $z$ be as in the statement. The $i$-th coordinate of $r_i(z)$ is $z_i$. So
$z_i\leq\rho^*(r_i(z))\leq2$ by {prf:ref}`prop-absolute-norm-rules`(2) and (4). We show that the positive functional

$$
 \Phi=h+\sum_{i\in H}z_i\Phi_{n_i}
$$

has norm at most $1$. By {prf:ref}`cor-free-positive-functionals` it is enough that $\Phi(|d_l|)\leq1$ for all $l$. If $N_{n_i}<l$ for all
$i\in H$, then $\Phi(|d_l|)=h(|d_l|)\leq\frac18$. Otherwise let $i$ be the element of $H$ with the smallest position among those with
$N_{n_i}\geq l$. For $j\in H$ with $n_j<n_i$ we have $N_{n_j}<l$ and $\Phi_{n_j}(|d_l|)=0$. For $j\in H$ with $n_j>n_i$ we have $l\leq
N_{n_i}\leq N_{n_j-1}$, and {eq}`eq-chronological-earlier-rows` gives

$$
 \Phi_{n_j}(|d_l|)=g_{n_j}(|a_l(j)|)\leq\gamma_j\|a_l(j)\|+2^{-n_j-3}s_l .
$$

Here $a_l(j)=0$ if $j\notin C_{n_i}$, because $\operatorname{supp}a_l\subseteq C_{n_i}$. Also $\Phi_{n_i}(|d_l|)\leq\|a_l(i)\|$. The
positions of different elements of $H$ are different, and $z_j\leq2$. Together with {eq}`eq-chronological-strict-functional` and Hölder's
inequality ({prf:ref}`prop-absolute-norm-rules`(4)) we get

$$
 \begin{aligned}
 \Phi(|d_l|)&\leq\tfrac18s_l+z_i\|a_l(i)\|+\sum_{\substack{j\in H\cap C_{n_i}\\ n_j>n_i}}\gamma_jz_j\|a_l(j)\|
   +2\sum_{n=1}^\infty2^{-n-3}s_l\\
 &\leq\tfrac18s_l+\rho^*(r_i(z))\,\rho\bigl((\|a_l(k)\|)_{k\in K}\bigr)+\tfrac14s_l\\
 &\leq(1+\theta_{n_i})(1-s_l)+\tfrac38s_l\leq1-s_l+\tfrac14s_l+\tfrac38s_l\leq1,
 \end{aligned}
$$

since $\theta_{n_i}\leq\frac14s_l$.

*Averages over signs.* Let $t\in c_{00}(K)$ with $t\geq0$ and $\operatorname{supp}t\subseteq H$. For $\sigma\in\{-1,1\}^H$ let
$x_\sigma=\sum_{i\in H}\sigma_it_i\iota_ib_{n_i}$. Then $\|x_\sigma\|=\rho(t)$. We write $\mathbb{E}$ for the arithmetic mean over the
$2^{|H|}$ elements $\sigma$. Let $i\in H$. If $\sigma$ and $\sigma'$ differ exactly in the sign of $i$, then $Rx_\sigma=u+v$ and
$Rx_{\sigma'}=u-v$ with $v=\pm t_iR\iota_ib_{n_i}$, and $|u+v|+|u-v|\geq2|v|$. So $\mathbb{E}|Rx_\sigma|\geq t_i|R\iota_ib_{n_i}|$. With
{eq}`eq-chronological-near-norming` this gives

$$
 \mathbb{E}\,\Phi_{n_i}(|Rx_\sigma|)\geq t_i\Phi_{n_i}(R\iota_ib_{n_i})\geq t_i-2^{-n_i-3}p_{n_i}t_i,\qquad
 \mathbb{E}\,h(|Rx_\sigma|)\geq p_{n_i}t_i .
$$

Let $M=\max_{i\in H}p_{n_i}t_i$. Since $\|\Phi\|\leq1$ and $z_i\leq2$,

$$
 \lambda\rho(t)\geq\mathbb{E}\|Rx_\sigma\|\geq\mathbb{E}\,\Phi(|Rx_\sigma|)
 \geq M+\sum_{i\in H}z_it_i-2\sum_{n=1}^\infty2^{-n-3}M=\sum_{i\in H}z_it_i+\tfrac34M .
$$

This is {eq}`eq-chronological-necessity`.
:::

:::{prf:theorem} Countable sums
:label: thm-countable-sums-constant

Let $K$ be a nonempty countable set, $\rho$ a normalised absolute norm on $c_{00}(K)$, $(X_i)_{i\in K}$ a family of separable Banach
lattices different from $\{0\}$, and $X=\bigl(\bigoplus_{i\in K}X_i\bigr)_\rho$. Let $\gamma=(\gamma(X_i))_{i\in K}$, let $a_1,a_2,\dots$ be
a dense sequence in the open unit ball of $X$ such that every $a_l$ has finite support, and let $q\colon\mathrm{FBL}(\mathbb{N})\to X$ be
the lattice homomorphism with $qd_l=a_l$ for $l\in\mathbb{N}$.

1. If $1\leq\lambda<\infty$ and if there is a bounded linear map $R\colon X\to\mathrm{FBL}(\mathbb{N})$ with $qR=\mathrm{id}_X$ and
   $\|R\|\leq\lambda$, then $\lambda\in\Lambda(\rho,\gamma)$. In particular every admissible factor of $X$ for separable Banach lattices
   belongs to $\Lambda(\rho,\gamma)$, and it is at least equal to $D_{\mathrm{seq}}(\rho,\gamma)$.
1. If all $X_i$ are $1^+$-projective, then for $1\leq\lambda<\infty$ the following are equivalent.

   1. $\lambda$ is an admissible factor of $X$.
   1. $\lambda$ is an admissible factor of $X$ for separable Banach lattices.
   1. There is a bounded linear map $R\colon X\to\mathrm{FBL}(\mathbb{N})$ with $qR=\mathrm{id}_X$ and $\|R\|\leq\lambda$.
   1. $\lambda\in\Lambda(\rho,\gamma)$.

   In particular the infimum of the admissible factors of $X$ is $D_{\mathrm{seq}}(\rho,\gamma)$, where the infimum of the empty set is
   $\infty$.
:::

:::{prf:proof}
Write $F=\mathrm{FBL}(\mathbb{N})$ and $\gamma_i=\gamma(X_i)$. By {prf:ref}`prop-free-quotient-section`(1) $q$ is a lattice quotient map.
Fix a sequence $i(1),i(2),\dots$ in $K$ in which every element of $K$ occurs infinitely often.

(1) Let $\mathcal{C}=(C_n)$ and $(\theta_n)$ be as in {prf:ref}`lem-chronological-necessity`. For a selection and an element $z$ with
$\rho^*(r_i(z))\leq1+\theta_{n_i}$ for all $i\in H$ there is, by {prf:ref}`prop-absolute-norm-rules`(4), an element $t\in c_{00}(K)$ with
$\rho(t)\leq1$, $\sum_iz_it_i=\rho^*(z)$, $\operatorname{supp}t\subseteq\operatorname{supp}z$, and $z_it_i\geq0$ for all $i$. Since
$z\geq0$, it follows that $t\geq0$. So {eq}`eq-chronological-necessity` gives $\rho^*(z)\leq\lambda$. This is
{eq}`eq-chronological-margins`, and $\lambda\in\Lambda(\rho,\gamma)$. If $\lambda$ is an admissible factor of $X$ for separable Banach
lattices, then $\mathrm{id}_X$ has a lift along $q$ of norm at most $\lambda$, because $F$ is separable
({prf:ref}`prop-free-lattice-truncations`(5)). The last assertion of (1) follows from {prf:ref}`prop-chronological-constant`(2).

(2) It is clear that (a) implies (b). By the proof of (1), (b) implies (c), and (c) implies (d). Let $\lambda\in\Lambda(\rho,\gamma)$. We
construct a lattice homomorphism $V\colon X\to F$ with $qV=\mathrm{id}_X$ and $\|V\|\leq\lambda$. Then (a) holds by
{prf:ref}`prop-free-quotient-section`(2). The last sentence of (2) then follows from {prf:ref}`prop-chronological-constant`(2).

Let $\mathcal{C}=(C_n)$ and $(\theta_n)$ satisfy {eq}`eq-chronological-margins` for $\lambda$ and the chosen sequence. Put
$\delta_n=\frac17\min_{k\leq n}\theta_k$. The numbers $\delta_n\in(0,1]$ do not increase, and

$$
 (1+\delta_n)^3=1+3\delta_n+3\delta_n^2+\delta_n^3\leq1+7\delta_n\leq1+\theta_n .
$$

*The choice of the maps.* Let $i\in K$. We apply {prf:ref}`lem-finite-batches` to $X_i$ and to the numbers $\delta_n$ for the positions $n$
with $i(n)=i$, in increasing order. This gives pairwise disjoint nonempty finite sets $D_n$ for these $n$, with union $D^i$, and lattice
homomorphisms $S_i\colon X_i\to\mathrm{FBL}(D^i)$ and $p_i\colon\mathrm{FBL}(D^i)\to X_i$ with

$$
 p_iS_i=\mathrm{id},\qquad\|S_i\|\leq1,\qquad\|p_id_\kappa\|\leq1+\delta_n\quad(\kappa\in D_n,\ i(n)=i).
$$

Since $X_i$ is $1^+$-projective, $\iota_i\colon X_i\to X$ has a lift $X_i\to F$ along $q$ of norm at most $2$. The images of $\iota_i$ and
$\iota_j$ are disjoint for $i\neq j$. By {prf:ref}`lem-disjoint-ranges`, applied to these lifts and, if $K$ is finite, to zero maps on
$\{0\}$, there are lattice homomorphisms $U_i\colon X_i\to F$ with $qU_i=\iota_i$ and $\|U_i\|\leq2$ such that $U_ix\perp U_jy$ for $i\neq
j$, $x\in X_i$, and $y\in X_j$. Let $M_k\colon F\to F$, $k\in\mathbb{N}$, be the contractive lattice homomorphisms of
{prf:ref}`cor-decreasing-cutoffs` for $q$. So $qM_k=q$, and for $x\in F_+$ the elements $M_kx\geq0$ decrease and $\|M_kx\|\to\|qx\|$.

For $n\in\mathbb{N}$, $i=i(n)$, and $j\in C_n\setminus\{i\}$ there is, by {prf:ref}`lem-positive-dual-tests`(1), a finite nonempty set
$B_{n,j}$ of elements $b\in(X_j)_+$ with $\|b\|\leq1$ such that

$$
 \max_{b\in B_{n,j}}f(b)\geq\frac{\gamma_j}{1+\delta_n}\|f\|\qquad(f\in X_j^*,\ f\geq0).
$$ (eq-countable-test-sets)

Indeed $\gamma_j/(1+\delta_n)<\gamma_j$ if $\gamma_j>0$, and for $\gamma_j=0$ we take $B_{n,j}=\{0\}$.

*The choice of the indices.* There are numbers $k_1<k_2<\cdots$ such that, for all $n$ and $i=i(n)$,

$$
 \Bigl\|M_{k_n}\Bigl(\frac{t_i}{1+\delta_n}U_i|p_id_\kappa|+\sum_{j\in C_n\setminus\{i\}}t_jU_jb_j\Bigr)\Bigr\|\leq1+\delta_n
$$ (eq-countable-cutoff)

for all $\kappa\in D_n$, all $b_j\in B_{n,j}$, and all $t\in c_{00}(C_n)$ with $t\geq0$ and $\rho(t)\leq1$. It is enough to show for fixed
$n$ that {eq}`eq-countable-cutoff` holds with every sufficiently large number in place of $k_n$. There are only finitely many choices of
$\kappa$ and of the $b_j$, so we fix one of them and write $y(t)$ for the element in parentheses. The family $qy(t)$ has the members
$t_i(1+\delta_n)^{-1}|p_id_\kappa|$ and $t_jb_j$, whose norms are at most $t_i$ and $t_j$. So $\|qy(t)\|\leq\rho(t)\leq1$, and
$\|M_ky(t)\|\to\|qy(t)\|$ for $k\to\infty$. Moreover

$$
 \|M_ky(t)-M_ky(t')\|\leq\|y(t)-y(t')\|\leq2\sum_{j\in C_n}|t_j-t'_j|\qquad(k\in\mathbb{N}).
$$

The set $Q$ of all $t\in c_{00}(C_n)$ with $t\geq0$ and $\rho(t)\leq1$ is compact by {prf:ref}`thm-heine-borel`, since
$\max_j|t_j|\leq\rho(t)\leq\sum_j|t_j|$. So it has a finite subset $Q_0$ such that for every $t\in Q$ there is $t'\in Q_0$ for which the
right-hand side is at most $\delta_n/2$. For all large $k$ we have $\|M_ky(t')\|\leq1+\delta_n/2$ for $t'\in Q_0$, and then
$\|M_ky(t)\|\leq1+\delta_n$ for all $t\in Q$.

*The lifts of the summands.* Let $i\in K$. By {prf:ref}`prop-free-lattice-set`(4) there is a lattice homomorphism
$L_i\colon\mathrm{FBL}(D^i)\to F$ with

$$
 L_id_\kappa=M_{k_n}U_ip_id_\kappa\qquad(\kappa\in D_n,\ i(n)=i),
$$

since these elements have norm at most $4$. We have $qL_id_\kappa=qU_ip_id_\kappa=\iota_ip_id_\kappa$, and the uniqueness in the same
statement gives $qL_i=\iota_ip_i$. Moreover $|L_id_\kappa|=M_{k_n}U_i|p_id_\kappa|\leq U_i|p_id_\kappa|$. Let $J_i$ be the closed ideal of
$F$ generated by $U_i(X_i)$. The set $L_i^{-1}(J_i)$ is a closed vector sublattice of $\mathrm{FBL}(D^i)$ that contains all $d_\kappa$, so
$L_i$ has values in $J_i$. For $i\neq j$ the elements of $J_i$ and $J_j$ are disjoint, because the disjoint complement of a set is a band
and bands are closed ({prf:ref}`prop-bands`(1) and {prf:ref}`prop-lattice-norm`(4)): so $J_i\subseteq U_j(X_j)^\perp$, hence
$U_j(X_j)\subseteq J_i^\perp$ and $J_j\subseteq J_i^\perp$. Put

$$
 V_i=L_iS_i\colon X_i\to F .
$$

This is a lattice homomorphism with values in $J_i$, and $qV_i=\iota_ip_iS_i=\iota_i$.

*The estimate.* Let $g\in F^*$ with $g\geq0$ and $\|g\|\leq1$, and let $H\subseteq K$ be finite and nonempty. For $i\in H$ let $y_i=\|g\circ
L_i\|$. Then $\|g\circ V_i\|\leq y_i$, and $y_i=\sup_{\kappa\in D^i}g(|L_id_\kappa|)$ by {prf:ref}`cor-free-positive-functionals`. Let
$\varepsilon>0$. Choose $\kappa_i\in D^i$ for $i\in H$ such that

$$
 z_i=g(|L_id_{\kappa_i}|)\geq y_i-\varepsilon,
$$

and let $n_i$ be the number with $i(n_i)=i$ and $\kappa_i\in D_{n_i}$. Then $(H,(n_i)_{i\in H})$ is a selection. Let $z\in c_{00}(K)$ have
the coordinates $z_i$ for $i\in H$ and $0$ otherwise. We show that

$$
 \rho^*(r_i(z))\leq1+\theta_{n_i}\qquad(i\in H).
$$ (eq-countable-row-bound)

Let $i\in H$ and $n=n_i$, and let $A$ be the set of all $j\in H\cap C_n$ with $n_j>n$. For $j\in A$ we have $k_{n_j}>k_n$ and
$\delta_{n_j}\leq\delta_n$, so

$$
 z_j=g\bigl(M_{k_{n_j}}U_j|p_jd_{\kappa_j}|\bigr)\leq g\bigl(M_{k_n}U_j|p_jd_{\kappa_j}|\bigr)
 \leq(1+\delta_n)\|g\circ M_{k_n}U_j\| ,
$$

and {eq}`eq-countable-test-sets` gives $b_j\in B_{n,j}$ with $g(M_{k_n}U_jb_j)\geq(1+\delta_n)^{-2}\gamma_jz_j$. For the other $j\in
C_n\setminus\{i\}$ let $b_j$ be any element of $B_{n,j}$. Let $t\in c_{00}(K)$ with $t\geq0$, $\operatorname{supp}t\subseteq A\cup\{i\}$,
and $\rho(t)\leq1$. We apply $g$ to the element in {eq}`eq-countable-cutoff` with $\kappa=\kappa_i$ and get

$$
 \frac{t_iz_i}{1+\delta_n}+\sum_{j\in A}\frac{t_j\gamma_jz_j}{(1+\delta_n)^2}\leq1+\delta_n .
$$

So the sum of the products of the coordinates of $t$ and $r_i(z)$ is at most $(1+\delta_n)^3\leq1+\theta_n$. By
{prf:ref}`prop-absolute-norm-rules`(4) the number $\rho^*(r_i(z))$ is the largest of these sums. This proves {eq}`eq-countable-row-bound`.

By {eq}`eq-chronological-margins` we have $\rho^*(z)\leq\lambda$. Hence

$$
 \rho^*\bigl((\|g\circ V_i\|)_{i\in H}\bigr)\leq\rho^*\bigl((y_i)_{i\in H}\bigr)
 \leq\rho^*(z)+\varepsilon|H|\leq\lambda+\varepsilon|H| ,
$$

and this is true for every $\varepsilon>0$. By {prf:ref}`prop-absolute-sum-duality`(3) and (4) there is a lattice homomorphism $V\colon X\to
F$ with $V\iota_i=V_i$ for all $i\in K$ and $\|V\|\leq\lambda$. The maps $qV$ and $\mathrm{id}_X$ agree on $\iota_i(X_i)$ for every $i$,
hence on the families of finite support, and these are dense. So $qV=\mathrm{id}_X$.
:::

If $K$ is finite, part (2) is contained in {prf:ref}`thm-finite-sums-constant`, by {prf:ref}`prop-chronological-constant`(4). For infinite
$K$ the number $D_{\mathrm{seq}}(\rho,\gamma)$ can belong to $\Lambda(\rho,\gamma)$, and then the margins $\theta_n$ need not be bounded
away from $0$, even along the positions of one element of $K$.

:::{prf:example} Margins that depend on the position
:label: ex-position-margins

Let $K=\{0,1,2,\dots\}$, $w_0=1$, and $w_i=2^{1-i}$ for $i\geq1$. So $\sum_{i\in K}w_i=3$ and $w_i\leq1$. Then

$$
 \sigma(z)=\max\Bigl\{\|z\|_\infty,\sum_{i\in K}w_i|z_i|\Bigr\}\qquad(z\in c_{00}(K))
$$

is a normalised absolute norm on $c_{00}(K)$. Let $\rho=\sigma^*$. Then $\rho^*=\sigma$ by {prf:ref}`prop-absolute-norm-rules`(5). Let
$X_0=\ell^1$, and let $X_i$ for $i\geq1$ be the Banach lattice $B_2$ of {prf:ref}`ex-clipped-free-lattice`. Then $\gamma(X_0)=0$ and
$\gamma(X_i)=\frac12$ for $i\geq1$. Let $\gamma=(\gamma(X_i))_{i\in K}$ and $X=\bigl(\bigoplus_{i\in K}X_i\bigr)_\rho$.

1. $D_{\mathrm{seq}}(\rho,\gamma)=3$.
1. The admissible factors of $X$ are the numbers $\lambda\geq3$, and so are its admissible factors for separable Banach lattices.
1. If $\mathcal{C}$ and $(\theta_n)$ satisfy {eq}`eq-chronological-margins` for $\lambda=3$, then the numbers $\theta_n$ with $i(n)=0$
   converge to $0$ for $n\to\infty$.
:::

:::{prf:proof}
The space $\ell^1$ is an absolute sum of infinitely many copies of $\mathbb{R}$, so $\gamma(\ell^1)=0$
({prf:ref}`prop-positive-dual-constant-sums`(6)). It is $1^+$-projective by {prf:ref}`cor-ell-one-index-set`. The Banach lattice $B_2$ is
separable and $1^+$-projective, and $\gamma(B_2)=\frac12$, by {prf:ref}`ex-clipped-free-lattice`.

(1) If all rows of $z$ have $\rho^*$-norm at most $1$, then $0\leq z_i\leq1$ for all $i$ and $\rho^*(z)=\sigma(z)\leq\max\{1,\sum_iw_i\}=3$.
So $D_{\mathrm{seq}}(\rho,\gamma)\leq3$. Conversely let $\mathcal{C}$ be any sequence as in {prf:ref}`def-chronological-constant`, and let
$N\in\mathbb{N}$. Let $H=\{0,\dots,N\}$ with positions $n_N<\dots<n_1<n_0$, and $z=\sum_{i\in H}e_i$. Since $0$ has the last position,
$r_0(z)=e_0$. For $1\leq i\leq N$ the coordinate $0$ of $r_i(z)$ vanishes, because $\gamma(X_0)=0$, and $r_i(z)\leq e_i+\frac12\sum_{1\leq
j<i}e_j$. So

$$
 \sigma(r_i(z))\leq\max\Bigl\{1,w_i+\tfrac12\sum_{j=1}^{i-1}2^{1-j}\Bigr\}=\max\{1,2^{1-i}+1-2^{1-i}\}=1 .
$$

Hence $D(\mathcal{C})\geq\sigma(z)=1+\sum_{j=1}^N2^{1-j}=3-2^{1-N}$ for all $N$, and $D(\mathcal{C})\geq3$.

(3) Let $N\in\mathbb{N}$, and fix positions $n_N<\dots<n_1$. Let $n_0>n_1$ be any position of $0$. Let $H=\{0,\dots,N\}$ and
$z=(1+\theta_{n_0})e_0+\sum_{i=1}^Ne_i$. The rows of $1,\dots,N$ are those in the proof of (1), since $\gamma(X_0)=0$, and
$r_0(z)=(1+\theta_{n_0})e_0$. So {eq}`eq-chronological-margins` gives $3\geq\sigma(z)\geq3-2^{1-N}+\theta_{n_0}$, and
$\theta_{n_0}\leq2^{1-N}$. This holds for all but finitely many positions $n_0$ of $0$, and $N$ is arbitrary.

(2) By (1), {prf:ref}`prop-chronological-constant`(2), and {prf:ref}`thm-countable-sums-constant`(2) it is enough to show that
$3\in\Lambda(\rho,\gamma)$. Let $C_n=\{0,1,\dots,1+\max_{k\leq n}i(k)\}$,

$$
 \beta_n=2^{-i(n)-1},\qquad\theta_n=2^{-n-2}\min_{k\leq n}\beta_k .
$$

Consider a selection and an element $z$ with $\sigma(r_j(z))\leq1+\theta_{n_j}$ for all $j\in H$. Let $n$ be the smallest of the positions,
let $i=i(n)\in H$, and let $T=\{0,\dots,i+1\}\subseteq C_n$. Write $\gamma_j=\gamma(X_j)$. We have

$$
 w_i+\sum_{j\in T\setminus\{i\}}\gamma_jw_j=1+\beta_n .
$$

Indeed, for $i=0$ the left-hand side is $1+\frac12$. For $i\geq1$ it is
$\frac12w_i+\frac12\sum_{j=1}^{i+1}2^{1-j}=2^{-i}+1-2^{-i-1}=1+2^{-i-1}$. All $j\in H$ with $j\neq i$ have positions $n_j>n$. So $r_i(z)$
has the coordinates $\gamma_jz_j$ for $j\in T\cap H$ with $j\neq i$, and $z_j=0$ for $j\in T\setminus H$. Therefore

$$
 w_iz_i+\sum_{j\in T\setminus\{i\}}\gamma_jw_jz_j\leq\sigma(r_i(z))\leq1+\theta_n .
$$

Subtracting this from the preceding identity, we get, with $u^+=\max\{u,0\}$,

$$
 \beta_n-\theta_n\leq w_i(1-z_i)+\sum_{j\in T\setminus\{i\}}\gamma_jw_j(1-z_j)\leq\sum_{j\in K}w_j(1-z_j)^+ .
$$

On the other hand $z_j\leq\sigma(r_j(z))\leq1+\theta_{n_j}$ for $j\in H$. The positions $n_j$ are distinct and at least $n$, and
$\theta_m\leq2^{-m-2}\beta_n$ for $m\geq n$. So

$$
 \sum_{j\in K}w_j(z_j-1)^+\leq\sum_{m\geq n}\theta_m\leq2^{-n-1}\beta_n\leq\tfrac14\beta_n .
$$

Since also $\theta_n\leq\frac18\beta_n$,

$$
 \sum_{j\in K}w_jz_j=3-\sum_{j\in K}w_j(1-z_j)^++\sum_{j\in K}w_j(z_j-1)^+
 \leq3-\tfrac78\beta_n+\tfrac14\beta_n\leq3 .
$$

Moreover $\|z\|_\infty\leq2$. So $\rho^*(z)=\sigma(z)\leq3$.
:::

(sec-sections-of-summands)=
## Sections for the single summands

For summands that need not be projective, a given factor can still be tested with one section for every summand. The sections are coupled
only by positive functionals on the free Banach lattice.

:::{prf:theorem} Sections of the coordinate maps
:label: thm-block-sections

Let $K$ be a nonempty countable set, $\rho$ a normalised absolute norm on $c_{00}(K)$, $(X_i)_{i\in K}$ a family of separable Banach
lattices different from $\{0\}$, and $X=\bigl(\bigoplus_{i\in K}X_i\bigr)_\rho$. Let $a_1,a_2,\dots$ be a dense sequence in the open unit
ball of $X$ such that every $a_l=(a_l(i))_{i\in K}$ has finite support. For $i\in K$ let $q_i\colon\mathrm{FBL}(\mathbb{N})\to X_i$ be the
lattice homomorphism with $q_id_l=a_l(i)$ for $l\in\mathbb{N}$, and let $1\leq\lambda<\infty$. The following are equivalent.

1. $\lambda$ is an admissible factor of $X$.
1. $\lambda$ is an admissible factor of $X$ for separable Banach lattices.
1. There are lattice homomorphisms $R_i\colon X_i\to\mathrm{FBL}(\mathbb{N})$, $i\in K$, with $q_iR_i=\mathrm{id}$ such that for every
   finite nonempty set $H\subseteq K$ and all positive linear functionals $h_i$ on $\mathrm{FBL}(\mathbb{N})$, $i\in H$,

   $$
    \sum_{i\in H}h_i(|d_l|)\leq1\ \text{ for all }l\in\mathbb{N}\qquad\Longrightarrow\qquad
    \rho^*\bigl((\|h_i\circ R_i\|)_{i\in H}\bigr)\leq\lambda .
   $$ (eq-block-sections)

Moreover, for given lattice homomorphisms $R_i$ with $q_iR_i=\mathrm{id}$, the condition {eq}`eq-block-sections` holds for all $H$ and all
positive functionals $h_i$ if it holds for all $H$ and all functionals of the form $h_i(f)=\sum_{m=1}^{r_i}f(u_{i,m})$, where
$r_i\in\mathbb{N}$ and the $u_{i,m}$ are points of $[-1,1]^{\mathbb{N}}$ with finite support.
:::

:::{prf:proof}
Let $F=\mathrm{FBL}(\mathbb{N})$, and let $q\colon F\to X$ be the lattice homomorphism with $qd_l=a_l$. It is a lattice quotient map, (1)
and (2) are equivalent, and they hold if and only if there is a lattice homomorphism $R\colon X\to F$ with $qR=\mathrm{id}_X$ and
$\|R\|\leq\lambda$ ({prf:ref}`prop-free-quotient-section`). Since $\pi_iqd_l=a_l(i)$, we have $q_i=\pi_iq$.

(1)$\Rightarrow$(3). Let $R$ be as described, and put $R_i=R\iota_i$. Then $q_iR_i=\pi_iqR\iota_i=\pi_i\iota_i=\mathrm{id}$. Let $h_i$,
$i\in H$, satisfy the condition on the left of {eq}`eq-block-sections`. The positive functional $h=\sum_{i\in H}h_i$ has norm at most $1$ by
{prf:ref}`cor-free-positive-functionals`. For $i\in H$ we have $0\leq h_i\circ R_i\leq h\circ R\circ\iota_i$ in $X_i^*$, so $\|h_i\circ
R_i\|\leq\|(h\circ R)\circ\iota_i\|$. By {prf:ref}`prop-absolute-sum-duality`(1) and the monotonicity of $\rho^*$

$$
 \rho^*\bigl((\|h_i\circ R_i\|)_{i\in H}\bigr)\leq\rho^*\bigl((\|(h\circ R)\circ\iota_i\|)_{i\in H}\bigr)
 \leq\|h\circ R\|\leq\lambda .
$$

(3)$\Rightarrow$(1). Let $i\in K$. Since $\|\iota_ia_l(i)\|=\|a_l(i)\|\leq\|a_l\|<1$, there are $f_{i,l}\in F$ with $\|f_{i,l}\|<1$ and
$qf_{i,l}=\iota_ia_l(i)$. Let $W_i\colon F\to F$ be the lattice homomorphism with $W_id_l=f_{i,l}$ for all $l$
({prf:ref}`prop-free-lattice-set`(4)). It is contractive, and $qW_i=\iota_iq_i$. So $W_iR_i\colon X_i\to F$ is a lattice homomorphism with
$qW_iR_i=\iota_i$. The images of $\iota_i$ and $\iota_j$ are disjoint for $i\neq j$. By {prf:ref}`lem-disjoint-ranges`, applied to the maps
$W_iR_i$ and, if $K$ is finite, to zero maps on $\{0\}$, there are lattice homomorphisms $U_i\colon X_i\to F$ with $qU_i=\iota_i$ such that
$U_ix\perp U_jy$ for $i\neq j$, $x\in X_i$, and $y\in X_j$.

Let $M_k\colon F\to F$, $k\in\mathbb{N}$, be the contractive lattice homomorphisms of {prf:ref}`cor-decreasing-cutoffs` for $q$. For
$l\in\mathbb{N}$ let $y_l=\sum_{i\in\operatorname{supp}a_l}U_i|a_l(i)|\in F$. Then $qy_l=|a_l|$ has norm less than $1$. So there is
$k_l\in\mathbb{N}$ with $\|M_{k_l}y_l\|\leq1$. For $i\in K$ let $L_i\colon F\to F$ be the lattice homomorphism with

$$
 L_id_l=M_{k_l}U_ia_l(i)\qquad(l\in\mathbb{N}).
$$

It exists, since $|L_id_l|=M_{k_l}U_i|a_l(i)|\leq M_{k_l}y_l$ for $i\in\operatorname{supp}a_l$ and $L_id_l=0$ for the other $i$, so that
these elements have norm at most $1$. We have $qL_id_l=\iota_ia_l(i)=\iota_iq_id_l$ for all $l$, and hence $qL_i=\iota_iq_i$. Let $J_i$ be
the closed ideal of $F$ generated by $U_i(X_i)$. Since $|L_id_l|\leq U_i|a_l(i)|$, the closed vector sublattice $L_i^{-1}(J_i)$ of $F$
contains all $d_l$, and $L_i$ has values in $J_i$. For $i\neq j$ the elements of $J_i$ and $J_j$ are disjoint, because the disjoint
complement of a set is a band and bands are closed ({prf:ref}`prop-bands`(1) and {prf:ref}`prop-lattice-norm`(4)). So the lattice
homomorphisms $V_i=L_iR_i\colon X_i\to F$ satisfy $qV_i=\iota_iq_iR_i=\iota_i$ and $V_ix\perp V_jy$ for $i\neq j$, $x\in X_i$, and $y\in
X_j$.

Let $g\in F^*$ with $g\geq0$ and $\|g\|\leq1$, and let $H\subseteq K$ be finite and nonempty. The positive functionals $h_i=g\circ L_i$,
$i\in H$, satisfy

$$
 \sum_{i\in H}h_i(|d_l|)=g\Bigl(\sum_{i\in H}|L_id_l|\Bigr)\leq g(M_{k_l}y_l)\leq1\qquad(l\in\mathbb{N}).
$$

So {eq}`eq-block-sections` gives $\rho^*((\|g\circ V_i\|)_{i\in H})\leq\lambda$. By {prf:ref}`prop-absolute-sum-duality`(3) and (4) there is
a lattice homomorphism $V\colon X\to F$ with $V\iota_i=V_i$ for all $i$ and $\|V\|\leq\lambda$. The maps $qV$ and $\mathrm{id}_X$ agree on
the dense set of the families of finite support. So $qV=\mathrm{id}_X$, and (1) holds.

*The last assertion.* Suppose that {eq}`eq-block-sections` holds for the functionals of the special form. Let $H$ be finite and nonempty,
and let $h_i$, $i\in H$, be positive functionals on $F$ with $\sum_{i\in H}h_i(|d_l|)\leq1$ for all $l$. Let $\varepsilon>0$. Since
$h_i\circ R_i$ is a positive functional, there is $x_i\in(X_i)_+$ with $\|x_i\|\leq1$ and $h_i(R_ix_i)\geq\|h_i\circ R_i\|-\varepsilon$. By
{prf:ref}`prop-free-lattice-truncations`(3) there is $N\in\mathbb{N}$ such that, with $P_N=P_{\{1,\dots,N\}}$, we have $h_i(P_NR_ix_i)\geq
h_i(R_ix_i)-\varepsilon$ for all $i\in H$. By {prf:ref}`lem-free-finite-moments`, applied to $h_i$, to the set $\{1,\dots,N\}$, and to the
one element $R_ix_i$, there are points $u_{i,1},\dots,u_{i,r_i}\in[-1,1]^{\mathbb{N}}$ that vanish outside $\{1,\dots,N\}$ with

$$
 \sum_{m=1}^{r_i}|u_{i,m}(l)|=h_i(|d_l|)\quad(1\leq l\leq N),\qquad
 \sum_{m=1}^{r_i}(R_ix_i)(u_{i,m})=h_i(P_NR_ix_i).
$$

Let $h'_i(f)=\sum_mf(u_{i,m})$. Then $h'_i(|d_l|)$ is $h_i(|d_l|)$ for $l\leq N$ and $0$ for $l>N$. So the condition on the left of
{eq}`eq-block-sections` holds for the $h'_i$, and $\rho^*((\|h'_i\circ R_i\|)_{i\in H})\leq\lambda$. Since $\|h'_i\circ R_i\|\geq
h'_i(R_ix_i)\geq\|h_i\circ R_i\|-2\varepsilon$, it follows that $\rho^*((\|h_i\circ R_i\|)_{i\in H})\leq\lambda+2\varepsilon|H|$ for every
$\varepsilon>0$.
:::

(sec-cover-criterion)=
## Locally finite covers

If all weights $\gamma_i$ are $0$ or $1$, the selections can be replaced by a locally finite cover of the set of the $i$ with $\gamma_i=1$.
For such a cover $\mathcal{G}$ and a normalised absolute norm $\rho$ the decomposition norm $H_{\mathcal{G}}$ is that of
{prf:ref}`def-cover-decomposition-norm`. If $K$ is the union of two disjoint sets $I$ and $J$, we write the elements of $c_{00}(K)$ as pairs
$(s,t)$ with $s\in c_{00}(I)$ and $t\in c_{00}(J)$.

:::{prf:proposition} Weights zero and one
:label: prop-chronological-covers

Let $K$ be a nonempty countable set, $\rho$ a normalised absolute norm on $c_{00}(K)$, $I\subseteq K$, and $J=K\setminus I$. Let
$\gamma_i=1$ for $i\in I$ and $\gamma_j=0$ for $j\in J$. A number $\lambda$ with $1\leq\lambda<\infty$ belongs to $\Lambda(\rho,\gamma)$ if
and only if there are a locally finite cover $\mathcal{G}$ of $I$ and numbers $\varepsilon_k>0$, $k\in K$, such that

$$
 H_{\mathcal{G}}(s)+\sum_{j\in J}t_j+\sum_{i\in I}\varepsilon_is_i+\sum_{j\in J}\varepsilon_jt_j\leq\lambda\rho(s,t)
$$ (eq-cover-criterion)

for all $s\in c_{00}(I)$ and $t\in c_{00}(J)$ with $s\geq0$ and $t\geq0$, where $H_{\mathcal{G}}$ is the decomposition norm of $\rho_I$ for
$\mathcal{G}$, and $\rho(s,t)$ is the value of $\rho$ at the element of $c_{00}(K)$ that agrees with $s$ on $I$ and with $t$ on $J$.
:::

:::{prf:proof}
Fix a sequence $i(1),i(2),\dots$ in $K$ in which every element of $K$ occurs infinitely often. For $k\in K$ let $\nu_k=\min\{n:i(n)=k\}$.
The numbers $\nu_k$ are pairwise distinct, so $\sum_{k\in K}2^{-\nu_k}\leq1$. By {prf:ref}`prop-absolute-norm-rules`(1), (2), and (4) the
norm $\rho^*$ is monotone in the moduli of the coordinates and $|z_k|\leq\rho^*(z)\leq\sum_l|z_l|$ for all $k$ and $z$.

*The condition is sufficient.* Let $\mathcal{G}$ and $(\varepsilon_k)$ satisfy {eq}`eq-cover-criterion`. For $n\in\mathbb{N}$ let $C_n$ be
the union of $\{i(1),\dots,i(n)\}$ and of all $B\in\mathcal{G}$ that meet this set. Since $\mathcal{G}$ is locally finite and consists of
finite sets, $C_n$ is finite. Moreover $C_1\subseteq C_2\subseteq\cdots$ and $i(n)\in C_n$. If $i(n)\in J$, let
$\theta_n=\min\{1,\varepsilon_{i(n)}\}$. If $i(n)\in I$, let $\theta_n$ be the smallest of the number $1$ and of the numbers $\varepsilon_k$
for which $k$ and $i(n)$ belong to a common member of $\mathcal{G}$. These are finitely many, so $\theta_n>0$.

Consider a selection and an element $z\geq0$ with $\operatorname{supp}z\subseteq H$ and $\rho^*(r_i(z))\leq1+\theta_{n_i}$ for all $i\in H$.
For $j\in H\cap J$ we get $z_j\leq1+\theta_{n_j}\leq1+\varepsilon_j$. Let $B\in\mathcal{G}$ with $B\cap H\neq\emptyset$. We claim that

$$
 \rho^*(z|_B)\leq1+\min\{\varepsilon_k:k\in B\}.
$$ (eq-cover-groups)

Let $i$ be the element of $B\cap H$ with the smallest position. Then $B\subseteq C_{n_i}$, and all $j\in B\cap H$ with $j\neq i$ satisfy
$n_j>n_i$ and $\gamma_j=1$. So $z|_B\leq r_i(z)$, and $\rho^*(z|_B)\leq1+\theta_{n_i}$, which implies {eq}`eq-cover-groups`.

By {prf:ref}`prop-absolute-norm-rules`(4) there are $s\in c_{00}(I)$ and $t\in c_{00}(J)$ with $s\geq0$, $t\geq0$, $\rho(s,t)\leq1$,
$\operatorname{supp}s\cup\operatorname{supp}t\subseteq\operatorname{supp}z$, and $\rho^*(z)=\sum_{i\in I}z_is_i+\sum_{j\in J}z_jt_j$. By
{prf:ref}`prop-cover-decomposition-norm`(1) there are $y_B\in c_{00}(I)$, $B\in\mathcal{G}$, with $y_B\geq0$,
$\operatorname{supp}y_B\subseteq B$, $\sum_By_B=s$, and $\sum_B\rho(y_B)=H_{\mathcal{G}}(s)$. If $y_B\neq0$, then $B$ meets
$\operatorname{supp}s\subseteq H$, and {eq}`eq-cover-groups` with Hölder's inequality ({prf:ref}`prop-absolute-norm-rules`(4)) gives

$$
 \sum_{i\in B}z_i(y_B)_i\leq\bigl(1+\min_{k\in B}\varepsilon_k\bigr)\rho(y_B)\leq\rho(y_B)+\sum_{k\in B}\varepsilon_k(y_B)_k ,
$$

since $\rho(y_B)\leq\sum_{k\in B}(y_B)_k$. Summing over $B$ and using {eq}`eq-cover-criterion` we get

$$
 \rho^*(z)\leq H_{\mathcal{G}}(s)+\sum_{i\in I}\varepsilon_is_i+\sum_{j\in J}(1+\varepsilon_j)t_j\leq\lambda\rho(s,t)\leq\lambda .
$$

So $\lambda\in\Lambda(\rho,\gamma)$.

*The condition is necessary.* Let $\mathcal{C}=(C_n)$ and $(\theta_n)$ satisfy {eq}`eq-chronological-margins` for $\lambda$. For $i\in I$
let

$$
 G_i=\{k\in I\cap C_{\nu_i}:\nu_k\geq\nu_i\}.
$$

This is a finite set that contains $i$. If $k\in G_i$, then $\nu_i\leq\nu_k$, and for given $k$ this holds for only finitely many $i$. So
$\mathcal{G}=\{G_i:i\in I\}$ is a locally finite cover of $I$. For $s\in c_{00}(I)$ and $t\in c_{00}(J)$ with $s\geq0$ and $t\geq0$ let

$$
 \Delta(s,t)=\lambda\rho(s,t)-H_{\mathcal{G}}(s)-\sum_{j\in J}t_j .
$$

For $i\in I$ the number $\alpha_i=2^{-\nu_i}\min\{\theta_{\nu_k}:k\in I,\ i\in G_k\}$ is positive. We show first that

$$
 \Delta(s,t)\geq\sum_{i\in I}\alpha_is_i .
$$ (eq-cover-gap-one)

Let $(s,t)\neq0$. By {prf:ref}`prop-cover-decomposition-norm`(2) there is $m\in c_{00}(I)$ with $m\geq0$,
$\operatorname{supp}m\subseteq\operatorname{supp}s$, $\rho^*(m|_B)\leq1$ for all $B\in\mathcal{G}$, and $\sum_im_is_i=H_{\mathcal{G}}(s)$.
Let $H=\operatorname{supp}s\cup\operatorname{supp}t$ and

$$
 z=m+\sum_{i\in\operatorname{supp}s}\alpha_ie_i+\sum_{j\in\operatorname{supp}t}e_j .
$$

For $i\in\operatorname{supp}s$ we choose the position $\nu_i$, and for $j\in\operatorname{supp}t$ we choose positions that are greater than
all these. The coordinates in $J$ of the row of $i\in\operatorname{supp}s$ vanish, since $\gamma_j=0$ for $j\in J$. So this row is the
restriction of $m+\sum_{k\in\operatorname{supp}s}\alpha_ke_k$ to $G_i$, and

$$
 \rho^*(r_i(z))\leq1+\sum_{k\in G_i}\alpha_k\leq1+\sum_{k\in G_i}2^{-\nu_k}\theta_{\nu_i}\leq1+\theta_{\nu_i}.
$$

The row of $j\in\operatorname{supp}t$ is $e_j$, because all elements of $H$ with later positions belong to $J$. So
{eq}`eq-chronological-margins` gives $\rho^*(z)\leq\lambda$. Hölder's inequality implies $\lambda\rho(s,t)\geq
H_{\mathcal{G}}(s)+\sum_i\alpha_is_i+\sum_jt_j$, which is {eq}`eq-cover-gap-one`.

Let $j\in J$, let $F_j=I\cap C_{\nu_j}$, and let $c_j=1+\sum_{i\in F_j}\alpha_i^{-1}$. We show next that

$$
 \Delta(s,t)\geq c_j^{-1}\theta_{\nu_j}t_j .
$$ (eq-cover-gap-two)

We may assume that $t_j>0$. Let $s'=s|_{I\setminus F_j}$, and let $m\in c_{00}(I)$ have the properties above for $s'$ in place of $s$. Let
$H=\operatorname{supp}s'\cup\operatorname{supp}t$ and

$$
 z=m+(1+\theta_{\nu_j})e_j+\sum_{k\in\operatorname{supp}t\setminus\{j\}}e_k .
$$

For $i\in\operatorname{supp}s'$ we choose the position $\nu_i$, for $j$ the position $\nu_j$, and for the other elements of
$\operatorname{supp}t$ positions that are greater than all these. The row of $i\in\operatorname{supp}s'$ is at most equal to $m|_{G_i}$, and
its $\rho^*$-norm is at most $1$. The set $H$ contains no element of $I\cap C_{\nu_j}=F_j$, so the row of $j$ is $(1+\theta_{\nu_j})e_j$.
The rows of the other elements $k$ of $\operatorname{supp}t$ are $e_k$. So {eq}`eq-chronological-margins` gives $\rho^*(z)\leq\lambda$, and
Hölder's inequality implies $\Delta(s',t)\geq\theta_{\nu_j}t_j$. On the other hand $\rho(s',t)\leq\rho(s,t)$, and $H_{\mathcal{G}}(s)\leq
H_{\mathcal{G}}(s')+\sum_{i\in F_j}s_i$, because $H_{\mathcal{G}}$ is a norm that is at most equal to the $\ell^1$-norm
({prf:ref}`prop-cover-decomposition-norm`(1)). With {eq}`eq-cover-gap-one` it follows that

$$
 \theta_{\nu_j}t_j\leq\Delta(s',t)\leq\Delta(s,t)+\sum_{i\in F_j}s_i\leq c_j\Delta(s,t).
$$

Now let $\varepsilon_i=\frac12\alpha_i$ for $i\in I$ and $\varepsilon_j=2^{-\nu_j-1}c_j^{-1}\theta_{\nu_j}$ for $j\in J$. By
{eq}`eq-cover-gap-one` and {eq}`eq-cover-gap-two`

$$
 \sum_{i\in I}\varepsilon_is_i+\sum_{j\in J}\varepsilon_jt_j
 \leq\tfrac12\Delta(s,t)+\sum_{j\in J}2^{-\nu_j-1}\Delta(s,t)\leq\Delta(s,t),
$$

and this is {eq}`eq-cover-criterion`.
:::

:::{prf:theorem} Cover criterion
:label: thm-cover-criterion

Let $K$ be a nonempty countable set that is the union of two disjoint sets $I$ and $J$, and let $\rho$ be a normalised absolute norm on
$c_{00}(K)$. Let $(X_k)_{k\in K}$ be a family of separable Banach lattices different from $\{0\}$ such that $X_j$ has no order unit for
$j\in J$, and let $X=\bigl(\bigoplus_{k\in K}X_k\bigr)_\rho$. Let $a_1,a_2,\dots$ be a dense sequence in the open unit ball of $X$ such that
every $a_l$ has finite support, let $q\colon\mathrm{FBL}(\mathbb{N})\to X$ be the lattice homomorphism with $qd_l=a_l$ for $l\in\mathbb{N}$,
and let $1\leq\lambda<\infty$.

1. If there is a bounded linear map $R\colon X\to\mathrm{FBL}(\mathbb{N})$ with $qR=\mathrm{id}_X$ and $\|R\|\leq\lambda$, then there are a
   locally finite cover $\mathcal{G}$ of $I$ and numbers $\varepsilon_k>0$, $k\in K$, that satisfy {eq}`eq-cover-criterion`. In particular
   this is the case if $\lambda$ is an admissible factor of $X$ for separable Banach lattices.
1. Suppose that all $X_k$ are $1^+$-projective and that $\gamma(X_i)=1$ for all $i\in I$. The following are equivalent.

   1. $\lambda$ is an admissible factor of $X$.
   1. $\lambda$ is an admissible factor of $X$ for separable Banach lattices.
   1. There is a bounded linear map $R\colon X\to\mathrm{FBL}(\mathbb{N})$ with $qR=\mathrm{id}_X$ and $\|R\|\leq\lambda$.
   1. There are a locally finite cover $\mathcal{G}$ of $I$ and numbers $\varepsilon_k>0$, $k\in K$, that satisfy {eq}`eq-cover-criterion`.
:::

:::{prf:proof}
Let $\gamma=(\gamma(X_k))_{k\in K}$, and let $\gamma'_i=1$ for $i\in I$ and $\gamma'_j=0$ for $j\in J$. By
{prf:ref}`lem-positive-dual-tests`(2) we have $\gamma(X_j)=0$ for $j\in J$. So $\gamma_k\leq\gamma'_k$ for all $k\in K$.

(1) By {prf:ref}`thm-countable-sums-constant`(1) the existence of $R$ implies that $\lambda\in\Lambda(\rho,\gamma)$, and so does the
assumption that $\lambda$ is an admissible factor of $X$ for separable Banach lattices. By {prf:ref}`prop-chronological-constant`(5)
$\lambda\in\Lambda(\rho,\gamma')$, and {prf:ref}`prop-chronological-covers` gives $\mathcal{G}$ and the numbers $\varepsilon_k$.

(2) Now $\gamma=\gamma'$. By {prf:ref}`thm-countable-sums-constant`(2) each of (a), (b), and (c) holds if and only if
$\lambda\in\Lambda(\rho,\gamma)$. By {prf:ref}`prop-chronological-covers` this is equivalent to (d).
:::

If all $X_k$ are equal to $\mathbb{R}$, then $J=\emptyset$, and {eq}`eq-cover-criterion` is the inequality $H_{\mathcal{G}}(s)+\sum_{i\in
I}\varepsilon_i|s_i|\leq\lambda\rho(s)$ for $s\in c_{00}(I)$. The theorem also applies to every countable family of spaces $X_k=\ell^1(I_k)$
with nonempty countable sets $I_k$: here $I$ is the set of the $k$ for which $I_k$ is finite.

:::{prf:corollary} The constant for covers
:label: cor-cover-constant

Let $K$ be a nonempty countable set that is the union of two disjoint sets $I$ and $J$, and let $\rho$ be a normalised absolute norm on
$c_{00}(K)$. Let $(X_k)_{k\in K}$ be a family of separable $1^+$-projective Banach lattices different from $\{0\}$ such that $\gamma(X_i)=1$
for $i\in I$ and $X_j$ has no order unit for $j\in J$. Let $X=\bigl(\bigoplus_{k\in K}X_k\bigr)_\rho$ and

$$
 D=\inf_{\mathcal{G}}\,\sup\Bigl\{H_{\mathcal{G}}(s)+\sum_{j\in J}t_j:s,t\geq0,\ \rho(s,t)\leq1\Bigr\}\in[1,\infty],
$$ (eq-cover-constant)

where $\mathcal{G}$ runs through the locally finite covers of $I$, $H_{\mathcal{G}}$ is the decomposition norm of $\rho_I$ for
$\mathcal{G}$, the supremum is taken over $s\in c_{00}(I)$ and $t\in c_{00}(J)$ with the given properties, and $\rho(s,t)$ is the value of
$\rho$ at the element of $c_{00}(K)$ that agrees with $s$ on $I$ and with $t$ on $J$.

1. Every real number $\lambda>D$ is an admissible factor of $X$, and no number $\lambda<D$ is an admissible factor of $X$, not even for
   separable Banach lattices.
1. Suppose that $D<\infty$. The number $D$ is an admissible factor of $X$ if and only if there is a locally finite cover $\mathcal{G}$ of
   $I$ such that the function

   $$
    \Delta(s,t)=D\rho(s,t)-H_{\mathcal{G}}(s)-\sum_{j\in J}t_j\qquad(s\in c_{00}(I),\ t\in c_{00}(J),\ s,t\geq0)
   $$

   satisfies $\inf\{\Delta(s,t):s_i=1\}>0$ for every $i\in I$ and $\inf\{\Delta(s,t):t_j=1\}>0$ for every $j\in J$. The same condition is
   necessary and sufficient for $D$ to be an admissible factor of $X$ for separable Banach lattices.
1. $X$ is $1^+$-projective if and only if $D=1$. The number $1$ is not an admissible factor of $X$.
:::

:::{prf:proof}
We have $D\geq1$, because $H_{\mathcal{G}}(e_i)=1$ for $i\in I$ and $\sum_jt_j=1$ for $t=e_j$. The Banach lattice $X$ is separable
({prf:ref}`prop-absolute-sum-rules`(5)), so it has the same admissible factors with and without the restriction to separable Banach lattices
({prf:ref}`lem-separable-quotient`(3)). Let $\nu\colon K\to\mathbb{N}$ be an injective map.

(1) Let $\lambda>D$. There are a locally finite cover $\mathcal{G}$ of $I$ and a real number $D'<\lambda$ with
$H_{\mathcal{G}}(s)+\sum_jt_j\leq D'\rho(s,t)$ for all $s,t\geq0$. Let $\varepsilon_k=2^{-\nu(k)}(\lambda-D')$. Since all coordinates of
$(s,t)$ are at most $\rho(s,t)$ ({prf:ref}`prop-absolute-norm-rules`(2)),

$$
 \sum_{i\in I}\varepsilon_is_i+\sum_{j\in J}\varepsilon_jt_j\leq(\lambda-D')\rho(s,t).
$$

So {eq}`eq-cover-criterion` holds, and $\lambda$ is an admissible factor of $X$ by {prf:ref}`thm-cover-criterion`(2). If $\lambda$ is an
admissible factor of $X$, then the same theorem gives a cover with $H_{\mathcal{G}}(s)+\sum_jt_j\leq\lambda\rho(s,t)$ for all $s,t\geq0$. So
$D\leq\lambda$.

(2) If $D$ is an admissible factor, then {prf:ref}`thm-cover-criterion`(2) gives $\mathcal{G}$ and $\varepsilon_k>0$ with
$\Delta(s,t)\geq\sum_i\varepsilon_is_i+\sum_j\varepsilon_jt_j$. So the infimum that belongs to $k\in K$ is at least $\varepsilon_k$.
Conversely let $\mathcal{G}$ be a cover for which all these infima $g_k$, $k\in K$, are positive. Since $\Delta$ is positively homogeneous,
$\Delta(s,t)\geq g_is_i$ for all $i\in I$ and $\Delta(s,t)\geq g_jt_j$ for all $j\in J$, first if the coordinate is positive, and then for
all $(s,t)$, because $\Delta(s,t)\geq0$ if some coordinate is positive and $\Delta(0,0)=0$. Let $\varepsilon_k=2^{-\nu(k)}g_k$. Then
$\sum_i\varepsilon_is_i+\sum_j\varepsilon_jt_j\leq\sum_k2^{-\nu(k)}\Delta(s,t)\leq\Delta(s,t)$. This is {eq}`eq-cover-criterion` for
$\lambda=D$, and {prf:ref}`thm-cover-criterion`(2) shows that $D$ is an admissible factor.

(3) The first assertion follows from (1), since $D\geq1$. The second one is {prf:ref}`prop-factor-one`(2).
:::

The next result characterises the semiprojective countable sums without any assumption on the numbers $\gamma(X_i)$. A summand with
$\gamma(X_i)<1$ has to split off as in an $\ell^1$-sum, and the others are controlled by covers.

:::{prf:corollary} Semiprojective countable sums
:label: cor-countable-sums-semiprojective

Let $K$ be a nonempty countable set, $\rho$ a normalised absolute norm on $c_{00}(K)$, $(X_i)_{i\in K}$ a family of separable Banach
lattices different from $\{0\}$, and $X=\bigl(\bigoplus_{i\in K}X_i\bigr)_\rho$. Let $I=\{i\in K:\gamma(X_i)=1\}$. The following are
equivalent.

1. $X$ is semiprojective.
1. $X$ is $1^+$-projective.
1. All $X_i$ are $1^+$-projective, every $i\in K\setminus I$ is an $\ell^1$-additive coordinate of $\rho$, and for every $\varepsilon>0$
   there is a locally finite cover $\mathcal{G}$ of $I$ with $H_{\mathcal{G}}\leq(1+\varepsilon)\rho_I$, where $H_{\mathcal{G}}$ is the
   decomposition norm of $\rho_I$ for $\mathcal{G}$.
:::

:::{prf:proof}
Since $X$ is separable ({prf:ref}`prop-absolute-sum-rules`(5)), (1) and (2) are equivalent by {prf:ref}`cor-separable-semiprojective`.

(2)$\Rightarrow$(3). For $A\subseteq K$ write $X_A=\bigl(\bigoplus_{i\in A}X_i\bigr)_{\rho_A}$. By {prf:ref}`prop-absolute-sum-rules`(4) all
$X_i$ and all $X_A$ with $A\neq\emptyset$ are $1^+$-projective. Let $i\in K\setminus I$, let $s\in c_{00}(K)$ with $s\geq0$ and $s_i=0$, and
let $u\geq0$. Let $A=\{i\}\cup\operatorname{supp}s$. {prf:ref}`thm-finite-sums-semiprojective`, applied to the finite sum $X_A$, shows that
$i$ is an $\ell^1$-additive coordinate of $\rho_A$. So $\rho(s+ue_i)=\rho(s)+u$. Hence $i$ is an $\ell^1$-additive coordinate of $\rho$. If
$I=\emptyset$, then $\mathcal{G}=\emptyset$ is a locally finite cover of $I$ with $H_{\mathcal{G}}=0$. Otherwise we apply
{prf:ref}`cor-cover-constant` to $X_I$, with $I$ and $\emptyset$ in place of $I$ and $J$. By part (3) the number $D$ for $X_I$ is $1$. So
for every $\varepsilon>0$ there is a locally finite cover $\mathcal{G}$ of $I$ with $H_{\mathcal{G}}\leq(1+\varepsilon)\rho_I$.

(3)$\Rightarrow$(2). If $I\neq\emptyset$, then (3) says that the number $D$ of {prf:ref}`cor-cover-constant` for $X_I$ is $1$, and $X_I$ is
$1^+$-projective by part (3) of that corollary. By {prf:ref}`prop-additive-coordinates`(2) $X$ is isometrically lattice isomorphic to the
$\ell^1$-sum of the countable family that consists of $X_I$, if $I\neq\emptyset$, and of the $X_i$ with $i\in K\setminus I$. These Banach
lattices are separable, so their positive cones have quasi-interior points ({prf:ref}`prop-principal-ideals`(4)), and they are
$1^+$-projective. By {prf:ref}`thm-ell-one-sums`(1) $X$ is $1^+$-projective.
:::

(sec-infinite-sums-ell-one)=
## Infinite sums of $\ell^1$-spaces

Lifts along maps between separable Banach lattices depend only on countably many summands. This reduces arbitrary sums to countable ones.

:::{prf:proposition} Countable restrictions
:label: prop-countable-restrictions

Let $\Gamma$ be a nonempty set, $\rho$ a normalised absolute norm on $c_{00}(\Gamma)$, $(X_i)_{i\in\Gamma}$ a family of Banach lattices
different from $\{0\}$, and $X_A=\bigl(\bigoplus_{i\in A}X_i\bigr)_{\rho_A}$ for nonempty $A\subseteq\Gamma$.

1. Let $1\leq\lambda<\infty$. Then $\lambda$ is an admissible factor of $X_\Gamma$ for separable Banach lattices if and only if it is an
   admissible factor of $X_A$ for separable Banach lattices for every countable nonempty set $A\subseteq\Gamma$.
1. If $\Gamma$ is uncountable, then $X_\Gamma$ has no admissible factor.
:::

:::{prf:proof}
Let $X=X_\Gamma$, and let $\iota_i\colon X_i\to X$ be the canonical maps.

(1) If $\lambda$ is an admissible factor of $X$ for separable Banach lattices, then it is one of every $X_A$ by
{prf:ref}`prop-absolute-sum-rules`(4). Conversely suppose that the condition holds for the countable sets. Let $q\colon E\to F$ be a lattice
quotient map with $E$ separable and $T\colon X\to F$ a lattice homomorphism. Let $A$ be the set of the $i\in\Gamma$ with $T\iota_i\neq0$.
For $i\in A$ there is $x_i\in(X_i)_+$ such that $y_i=T\iota_ix_i$ has norm $1$, because the elements of $X_i$ are differences of positive
elements. For $i\neq j$ in $A$ the elements $\iota_ix_i$ and $\iota_jx_j$ are disjoint, and so are $y_i$ and $y_j$
({prf:ref}`prop-lattice-homomorphisms`). So $|y_i-y_j|=y_i+y_j\geq y_i$ and $\|y_i-y_j\|\geq1$. The space $F=q(E)$ is separable. Each open
ball with centre $y_i$ and radius $\frac12$ contains an element of a fixed countable dense set, and these balls are pairwise disjoint. So
$A$ is countable.

If $A=\emptyset$, then $T$ vanishes on the families of finite support, hence $T=0$, and $S=0$ is a lift. Otherwise identify $X_A$ with the
band of the $x\in X$ with $x_i=0$ for $i\notin A$, and let $P_A\colon X\to X_A$ be the band projection, which is a contractive lattice
homomorphism ({prf:ref}`prop-absolute-sum-rules`(2)). The map $T-TP_A$ vanishes on the families of finite support, so $T=TP_A$. By
assumption $T|_{X_A}$ has a lift $S_0\colon X_A\to E$ along $q$ with $\|S_0\|\leq\lambda\|T\|$. Then $S=S_0P_A$ is a lift of $T$ with
$\|S\|\leq\lambda\|T\|$.

(2) Choose $x_i\in X_i$ with $x_i\neq0$ for $i\in\Gamma$. The elements $\iota_ix_i$ are nonzero and pairwise disjoint. If $X$ were
$\infty$-projective, then $\Gamma$ would be countable by {prf:ref}`prop-projective-disjoint-families`.
:::

:::{prf:theorem} Infinite sums of $\ell^1$-spaces
:label: thm-infinite-sums-ell-one

Let $\Gamma$ be a nonempty set, $\rho$ a normalised absolute norm on $c_{00}(\Gamma)$, $(I_i)_{i\in\Gamma}$ a family of infinite sets, and
$X=\bigl(\bigoplus_{i\in\Gamma}\ell^1(I_i)\bigr)_\rho$. Let

$$
 D=\sup\Bigl\{\sum_{i\in\Gamma}t_i:t\in c_{00}(\Gamma),\ t\geq0,\ \rho(t)\leq1\Bigr\}\in[1,\infty],
$$

and, if $D<\infty$,

$$
 \delta_i=\inf\Bigl\{D\rho(t)-\sum_{j\in\Gamma}t_j:t\in c_{00}(\Gamma),\ t\geq0,\ t_i=1\Bigr\}\geq0\qquad(i\in\Gamma).
$$

1. Every real number $\lambda>D$ is an admissible factor of $X$ for separable Banach lattices, and no number $\lambda<D$ is one. If
   $D<\infty$, then $D$ is an admissible factor of $X$ for separable Banach lattices if and only if $\delta_i>0$ for all $i\in\Gamma$.
1. If $\Gamma$ and all sets $I_i$ are countable, then the admissible factors of $X$ are its admissible factors for separable Banach
   lattices, which are described in (1). Otherwise $X$ has no admissible factor.
1. $X$ is semiprojective if and only if $D=1$, and this holds if and only if $\rho$ is the $\ell^1$-norm.
:::

:::{prf:proof}
Write $D(\rho)$ and $\delta_i(\rho)$ for the numbers in the statement.

*Countable sets.* Suppose first that $\Gamma$ and all $I_i$ are countable. The spaces $\ell^1(I_i)$ are separable and $1^+$-projective
({prf:ref}`cor-ell-one-index-set`). They are absolute sums of infinitely many copies of $\mathbb{R}$, so they have no order unit
({prf:ref}`prop-positive-dual-constant-sums`(6)). We apply {prf:ref}`cor-cover-constant` with $\emptyset$ and $\Gamma$ in place of $I$ and
$J$. The only locally finite cover of $\emptyset$ is $\emptyset$, and its decomposition norm is $0$. So the number {eq}`eq-cover-constant`
is $D(\rho)$, the infima in part (2) of that corollary are the numbers $\delta_i(\rho)$, and (1) and the first half of (2) follow.

*Arbitrary sets.* Let $\Gamma'$ be the set of all pairs $(i,a)$ with $i\in\Gamma$ and $a\in I_i$. The formula
$\rho'(x)=\rho\bigl((\sum_{a\in I_i}|x_{(i,a)}|)_{i\in\Gamma}\bigr)$ defines a normalised absolute norm on $c_{00}(\Gamma')$. Both $X$ and
the absolute sum of copies of $\mathbb{R}$ with the index set $\Gamma'$ and the norm $\rho'$ are completions of $c_{00}(\Gamma')$ with this
norm, so they are isometrically lattice isomorphic. For a set $A\subseteq\Gamma'$ let $A_i=\{a\in I_i:(i,a)\in A\}$ and
$\Gamma_A=\{i\in\Gamma:A_i\neq\emptyset\}$. Up to an isometric lattice isomorphism the sum over $A$ is

$$
 X_A=\Bigl(\bigoplus_{i\in\Gamma_A}\ell^1(A_i)\Bigr)_{\rho_{\Gamma_A}} .
$$

By {prf:ref}`prop-countable-restrictions`(1) a number $\lambda$ is an admissible factor of $X$ for separable Banach lattices if and only if
it is one of $X_A$ for all countable nonempty $A\subseteq\Gamma'$. If $\Gamma$ or some $I_i$ is uncountable, then $\Gamma'$ is uncountable,
and $X$ has no admissible factor by {prf:ref}`prop-countable-restrictions`(2). This proves the second half of (2). It remains to prove (1).

Let $\lambda$ be an admissible factor of $X$ for separable Banach lattices, and let $\Gamma_0\subseteq\Gamma$ be a nonempty countable set.
Choose a countable infinite subset of $I_i$ for every $i\in\Gamma_0$, and let $A$ be the set of the corresponding pairs. The first case,
applied to $X_A$, gives $\lambda\geq D(\rho_{\Gamma_0})$, and it gives $\delta_i(\rho_{\Gamma_0})>0$ for all $i\in\Gamma_0$ if
$\lambda=D(\rho_{\Gamma_0})$. Since $D(\rho)$ is the supremum of the numbers $D(\rho_{\Gamma_0})$ for finite $\Gamma_0$, we get $\lambda\geq
D(\rho)$. Suppose that $\lambda=D(\rho)$ and that $\delta_i(\rho)=0$ for some $i$. There are $t^{(n)}\in c_{00}(\Gamma)$, $n\in\mathbb{N}$,
with $t^{(n)}\geq0$, $t^{(n)}_i=1$, and $D(\rho)\rho(t^{(n)})-\sum_jt^{(n)}_j\leq\frac1n$. Let $\Gamma_0$ be the union of their supports.
Since $\rho(t^{(n)})\geq1$, we have $\sum_jt^{(n)}_j\geq(D(\rho)-\frac1n)\rho(t^{(n)})$. So $D(\rho_{\Gamma_0})=D(\rho)=\lambda$ and
$\delta_i(\rho_{\Gamma_0})=0$, a contradiction.

Conversely let $\lambda>D(\rho)$, or let $\lambda=D(\rho)<\infty$ and $\delta_i(\rho)>0$ for all $i\in\Gamma$. Let $A\subseteq\Gamma'$ be
countable and nonempty. For $i\in\Gamma_A$ choose a countable infinite set $A'_i$ with $A_i\subseteq A'_i\subseteq I_i$, and let $A'$ be the
set of the corresponding pairs, so that $\Gamma_{A'}=\Gamma_A$. We have $D(\rho_{\Gamma_A})\leq D(\rho)$, because the supremum is taken over
a smaller set. If $\lambda=D(\rho_{\Gamma_A})$, then $\lambda=D(\rho)$, and $\delta_i(\rho_{\Gamma_A})\geq\delta_i(\rho)>0$ for
$i\in\Gamma_A$, because the infimum is taken over a smaller set, too. So $\lambda$ is an admissible factor of $X_{A'}$ for separable Banach
lattices by the first case, and hence of $X_A$ by {prf:ref}`prop-absolute-sum-rules`(4). Since $A$ was arbitrary, $\lambda$ is an admissible
factor of $X$ for separable Banach lattices.

(3) By {prf:ref}`thm-semiprojective-characterisation` $X$ is semiprojective if and only if every $\lambda>1$ is an admissible factor of $X$
for separable Banach lattices, and by (1) this means that $D=1$. Since $\rho(t)\leq\sum_i|t_i|$ ({prf:ref}`prop-absolute-norm-rules`(2)),
$D=1$ if and only if $\rho$ is the $\ell^1$-norm.
:::

:::{prf:example} Equal constants with different factors
:label: ex-endpoint-behaviour

Let $0<a<1$. On $c_{00}(\mathbb{N})$ consider the normalised absolute norms

$$
\begin{aligned}
 \rho_+(t)&=a\|t\|_1+(1-a)\|t\|_\infty,\\
 \rho_0(t)&=\max\{a\|t\|_1,\|t\|_\infty\},\\
 \rho_1(t)&=\max\Bigl\{\|t\|_\infty,\tfrac12\sum_{i=1}^\infty(1+2^{-i})|t_i|\Bigr\}.
\end{aligned}
$$

Let $Y=\ell^1$ or $Y=\mathrm{FBL}(\mathbb{N})$. For $\rho\in\{\rho_+,\rho_0,\rho_1\}$ let $X_\rho$ be the absolute sum of the family
$(X_i)_{i\in\mathbb{N}}$ with $X_i=Y$ for all $i$.

1. The admissible factors of $X_{\rho_+}$ are the numbers $\lambda\geq1/a$.
1. The admissible factors of $X_{\rho_0}$ are the numbers $\lambda>1/a$.
1. The admissible factors of $X_{\rho_1}$ are the numbers $\lambda\geq2$. In this case the infima $\delta_i$ of
   {prf:ref}`thm-infinite-sums-ell-one` are the numbers $2^{-i}$, and $\inf_i\delta_i=0$.

If $Y=\mathrm{FBL}(\mathbb{N})$, then the Banach lattices $X_\rho$ are atomless.
:::

:::{prf:proof}
Both choices of $Y$ are separable $1^+$-projective Banach lattices without order unit. For $\ell^1$ see {prf:ref}`cor-ell-one-index-set` and
{prf:ref}`prop-positive-dual-constant-sums`(6), and for $\mathrm{FBL}(\mathbb{N})$ see {prf:ref}`prop-free-projective`(1),
{prf:ref}`prop-free-lattice-truncations`(5), and {prf:ref}`prop-free-infinite-order-unit`(1). So {prf:ref}`cor-cover-constant` applies with
$\emptyset$ and $\mathbb{N}$ in place of $I$ and $J$. As in the proof of {prf:ref}`thm-infinite-sums-ell-one` the number $D$ is the supremum
of $\|t\|_1$ over all $t\geq0$ with $\rho(t)\leq1$, and $D$ is an admissible factor if and only if all numbers
$\delta_i=\inf\{D\rho(t)-\|t\|_1:t\geq0,\ t_i=1\}$ are positive.

(1) We have $\|t\|_1\leq a^{-1}\rho_+(t)$. For $t=\sum_{i\leq n}e_i$ the quotient $\|t\|_1/\rho_+(t)$ is equal to $n/(an+1-a)$, which
converges to $a^{-1}$ for $n\to\infty$. So $D=a^{-1}$, and $D\rho_+(t)-\|t\|_1=(a^{-1}-1)\|t\|_\infty$. Hence $\delta_i=a^{-1}-1>0$ for all
$i$.

(2) Again $\|t\|_1\leq a^{-1}\rho_0(t)$. Let $i\in\mathbb{N}$, let $B\subseteq\mathbb{N}$ be a finite set with $i\in B$ and with $n\geq
a^{-1}$ elements, and let $t=\sum_{j\in B}e_j$. Then $\rho_0(t)=an$ and $a^{-1}\rho_0(t)-\|t\|_1=0$. So $D=a^{-1}$ and $\delta_i=0$.

(3) The norm $\rho_1$ is normalised, because $\frac12(1+2^{-i})\leq1$. For $t\geq0$ we have $2\rho_1(t)-\|t\|_1\geq\sum_i2^{-i}t_i$. So
$D\leq2$. For $i\neq j$ and $t=e_i+e_j$ we have $2\rho_1(t)=2+2^{-i}+2^{-j}$. So $\|t\|_1/\rho_1(t)$ converges to $2$ if $i$ and $j$ tend to
infinity, and $D=2$. Moreover $\delta_i\geq2^{-i}$, and the vectors $e_i+e_j$ with $j\to\infty$ show that $\delta_i\leq2^{-i}$.

Let $Y=\mathrm{FBL}(\mathbb{N})$, and suppose that $x$ is an atom of $X_\rho$. Some coordinate $x_i$ is not $0$. Since $0\leq\iota_ix_i\leq
x$, the element $\iota_ix_i$ is a multiple of $x$, and $x=\iota_ix_i$. If $0\leq y\leq x_i$ in $Y$, then $\iota_iy\leq x$ is a multiple of
$x$, and $y$ is a multiple of $x_i$. So $x_i$ is an atom of $\mathrm{FBL}(\mathbb{N})$, in contradiction to
{prf:ref}`prop-free-infinite-order-unit`(2).
:::

(sec-atomic-norms-covers)=
## Completions of $c_{00}(I)$ for absolute norms

Let $N$ be a normalised absolute norm on $c_{00}(I)$, where $I$ is a nonempty countable set. The absolute sum $\bigl(\bigoplus_{i\in
I}\mathbb{R}\bigr)_N$ of copies of $\mathbb{R}$ is the completion of $c_{00}(I)$ for the norm $N$. The Banach lattice $\mathbb{R}$ is
$1^+$-projective, and $\gamma(\mathbb{R})=1$. So {prf:ref}`cor-cover-constant` describes the admissible factors of this completion by the
locally finite covers of $I$. If $N$ does not change under permutations, the covers play no role.

:::{prf:theorem} Norms invariant under permutations
:label: thm-symmetric-atomic-norms

Let $N$ be a normalised absolute norm on $c_{00}(\mathbb{N})$ with $N((t_{\pi(i)})_i)=N(t)$ for all $t\in c_{00}(\mathbb{N})$ and all
permutations $\pi$ of $\mathbb{N}$ that move only finitely many elements. Let $X=\bigl(\bigoplus_{i\in\mathbb{N}}\mathbb{R}\bigr)_N$ be the
completion of $c_{00}(\mathbb{N})$ for $N$, and let

$$
 D=\sup\{\|t\|_1:t\in c_{00}(\mathbb{N}),\ N(t)\leq1\}\in[1,\infty].
$$

1. $D=\sup_{n\in\mathbb{N}}n/N(e_1+\dots+e_n)$.
1. Every real number $\lambda>D$ is an admissible factor of $X$, and no number $\lambda<D$ is one.
1. If $D<\infty$, then $D$ is an admissible factor of $X$ if and only if

   $$
    \inf\{DN(t)-\|t\|_1:t\in c_{00}(\mathbb{N}),\ \|t\|_\infty=1\}>0 .
   $$

In particular $X$ is $\infty$-projective if and only if $N$ is equivalent to the $\ell^1$-norm, and it is $1^+$-projective if and only if
$N$ is the $\ell^1$-norm. The statements remain true for the admissible factors for separable Banach lattices.
:::

:::{prf:proof}
Since $X$ is separable ({prf:ref}`prop-absolute-sum-rules`(5)), its admissible factors for separable Banach lattices are its admissible
factors ({prf:ref}`lem-separable-quotient`(3)). If $A,B\subseteq\mathbb{N}$ are finite sets with the same number of elements, every
bijection of $A$ onto $B$ extends to a permutation of $\mathbb{N}$ that moves only elements of $A\cup B$.

(1) Let $t\geq0$ with $t\neq0$, and let $A$ be its support, with $n$ elements. The arithmetic mean of the $n!$ vectors that arise from $t$
by the permutations of $A$ is $n^{-1}\|t\|_1\sum_{i\in A}e_i$. So $n^{-1}\|t\|_1N(e_1+\dots+e_n)\leq N(t)$, and $\|t\|_1/N(t)\leq
n/N(e_1+\dots+e_n)$. This proves (1).

Let $\mathcal{G}$ be a locally finite cover of $\mathbb{N}$ and $H_{\mathcal{G}}$ the decomposition norm of $N$ for $\mathcal{G}$. We claim
that for every $t\in c_{00}(\mathbb{N})$ with $t\geq0$ and $t\neq0$, every $i_0\in\operatorname{supp}t$, and every $k\in\mathbb{N}$ there is
a permutation $\pi$ that moves only finitely many elements such that the vector $s=(t_{\pi(i)})_i$ satisfies

$$
 s_k=t_{i_0},\qquad N(s)=N(t),\qquad H_{\mathcal{G}}(s)=\|t\|_1 .
$$ (eq-symmetric-moved-vector)

Let $i_0,\dots,i_m$ be the elements of $\operatorname{supp}t$. Put $k_0=k$. If $k_0,\dots,k_{l-1}$ have been chosen, then the union of the
members of $\mathcal{G}$ that contain one of them is finite, and we choose $k_l$ outside this set and different from $k_0,\dots,k_{l-1}$.
Let $\pi$ be a permutation of the described kind with $\pi(k_l)=i_l$ for all $l$. Then $\operatorname{supp}s=\{k_0,\dots,k_m\}$, and every
member of $\mathcal{G}$ contains at most one of these points. So in every decomposition $s=\sum_By_B$ as in
{prf:ref}`def-cover-decomposition-norm` each $y_B$ is supported in at most one point, and $\sum_BN(y_B)=\sum_B\|y_B\|_1=\|s\|_1=\|t\|_1$.
This proves the claim.

{prf:ref}`cor-cover-constant` applies with $\mathbb{N}$ and $\emptyset$ in place of $I$ and $J$, because $\mathbb{R}$ is $1^+$-projective by
{prf:ref}`cor-finite-dimensional-projective` and $\gamma(\mathbb{R})=1$ by {prf:ref}`prop-positive-dual-constant-sums`(1). For every
$\mathcal{G}$ we have $H_{\mathcal{G}}\leq\|\cdot\|_1$ ({prf:ref}`prop-cover-decomposition-norm`(1)), and {eq}`eq-symmetric-moved-vector`
shows that the supremum of $H_{\mathcal{G}}(s)$ over all $s\geq0$ with $N(s)\leq1$ is $D$. So the number {eq}`eq-cover-constant` is $D$, and
(2) follows.

(3) Let $D<\infty$, and let $g$ be the infimum in (3). Suppose that $g>0$, and let $\mathcal{G}$ be the cover of $\mathbb{N}$ by the sets
with one element. Then $H_{\mathcal{G}}=\|\cdot\|_1$. If $s\geq0$ and $s_i=1$ for some $i$, then $DN(s)-\|s\|_1\geq g\|s\|_\infty\geq g$. So
the condition in {prf:ref}`cor-cover-constant`(2) is satisfied, and $D$ is an admissible factor. Conversely let $D$ be an admissible factor.
There is a cover $\mathcal{G}$ such that $g'=\inf\{DN(s)-H_{\mathcal{G}}(s):s\geq0,\ s_1=1\}>0$. Let $t\in c_{00}(\mathbb{N})$ with
$\|t\|_\infty=1$. We may assume that $t\geq0$, and we choose $i_0$ with $t_{i_0}=1$ and $k=1$ in {eq}`eq-symmetric-moved-vector`. Then
$DN(t)-\|t\|_1=DN(s)-H_{\mathcal{G}}(s)\geq g'$. So $g\geq g'>0$.

Finally $N\leq\|\cdot\|_1\leq DN$ if $D<\infty$ ({prf:ref}`prop-absolute-norm-rules`(2)). So $D<\infty$ if and only if $N$ is equivalent to
the $\ell^1$-norm, and $D=1$ if and only if $N$ is the $\ell^1$-norm.
:::

For $1<p\leq\infty$ and the norm $N=\|\cdot\|_p$ we have $n/N(e_1+\dots+e_n)=n^{1-1/p}$, with $1/\infty=0$. So $\ell^p$ for $1<p<\infty$ and
$c_0$ are not $\infty$-projective; compare {prf:ref}`cor-sequence-lattices-not-projective`. For the norms $\rho_+$ and $\rho_0$ of
{prf:ref}`ex-endpoint-behaviour` the infimum in (3) is $a^{-1}-1$ and $0$. So the completions of $c_{00}(\mathbb{N})$ for these norms have
the same constant $1/a$, which is an admissible factor for $\rho_+$ and not for $\rho_0$.

For general norms the locally finite covers can be replaced by covers of a simple form.

:::{prf:proposition} Intervals and windows
:label: prop-window-covers

Let $N$ be a normalised absolute norm on $c_{00}(\mathbb{N})$. For $0=n_0<n_1<n_2<\cdots$ let $F_k=\{n_{k-1}+1,\dots,n_k\}$ and $W_k=F_k\cup
F_{k+1}$ for $k\in\mathbb{N}$. Then $\mathcal{W}=\{W_k:k\in\mathbb{N}\}$ is a locally finite cover of $\mathbb{N}$. Let

$$
 N_0(s)=\sum_{k=1}^\infty N(s|_{F_k})\qquad(s\in c_{00}(\mathbb{N})).
$$

1. $N_0$ is a normalised absolute norm, and $N\leq N_0\leq2H_{\mathcal{W}}$, where $H_{\mathcal{W}}$ is the decomposition norm of $N$ for
   $\mathcal{W}$.
1. For every locally finite cover $\mathcal{G}$ of $\mathbb{N}$ the numbers $n_1<n_2<\cdots$ can be chosen such that every member of
   $\mathcal{G}$ is contained in some $W_k$. Then $H_{\mathcal{W}}\leq H_{\mathcal{G}}$ and $N\leq N_0\leq2H_{\mathcal{G}}$.
:::

:::{prf:proof}
Every element of $\mathbb{N}$ belongs to one of the finite sets $F_k$ and to at most two of the sets $W_k$, so $\mathcal{W}$ is a locally
finite cover.

(1) The sets $F_k$ form a locally finite cover of $\mathbb{N}$, and $|s|=\sum_k|s|_{F_k}|$ is the only decomposition of $|s|$ into parts
that are supported in the sets $F_k$. So $N_0$ is the decomposition norm of $N$ for this cover, and it is a normalised absolute norm with
$N\leq N_0$ by {prf:ref}`prop-cover-decomposition-norm`(1). Let $s\in c_{00}(\mathbb{N})$, and let $y_k\geq0$, $k\in\mathbb{N}$, be a
decomposition of $|s|$ with $\operatorname{supp}y_k\subseteq W_k$. Then

$$
 N_0(s)\leq\sum_{k=1}^\infty N_0(y_k)=\sum_{k=1}^\infty\bigl(N(y_k|_{F_k})+N(y_k|_{F_{k+1}})\bigr)\leq2\sum_{k=1}^\infty N(y_k).
$$

The infimum over all decompositions is $N_0(s)\leq2H_{\mathcal{W}}(s)$.

(2) Let $n_1=1$. If $n_k$ has been chosen, then only finitely many members of $\mathcal{G}$ meet $\{1,\dots,n_k\}$, and they are finite. So
there is $n_{k+1}>n_k$ such that all of them are contained in $\{1,\dots,n_{k+1}\}$. Let $B\in\mathcal{G}$, and let $F_k$ be the interval
that contains the smallest element of $B$. Then $B$ meets $\{1,\dots,n_k\}$, so $B\subseteq\{n_{k-1}+1,\dots,n_{k+1}\}=W_k$. Now
$H_{\mathcal{W}}\leq H_{\mathcal{G}}$ follows from {prf:ref}`prop-cover-decomposition-norm`(4), and the last assertion from (1).
:::

:::{prf:theorem} $\infty$-projective completions of $c_{00}$
:label: thm-atomic-norms-windows

Let $I$ be a nonempty countable set, $N$ a normalised absolute norm on $c_{00}(I)$, and $X=\bigl(\bigoplus_{i\in I}\mathbb{R}\bigr)_N$ the
completion of $c_{00}(I)$ for $N$.

1. The following are equivalent.

   1. $X$ is $\infty$-projective.
   1. There are a locally finite cover $\mathcal{G}$ of $I$ and a real number $C$ with $H_{\mathcal{G}}\leq CN$, where $H_{\mathcal{G}}$ is
      the decomposition norm of $N$ for $\mathcal{G}$.
   1. There are a partition $\mathcal{P}$ of $I$ into finite nonempty sets and a real number $C$ with

      $$
       \sum_{P\in\mathcal{P}}N(s|_P)\leq CN(s)\qquad(s\in c_{00}(I)).
      $$ (eq-partition-norm)
   1. $X$ is lattice isomorphic to an $\ell^1$-sum of a countable family of finite-dimensional Banach lattices.
1. If $\lambda$ is an admissible factor of $X$, then there is a partition $\mathcal{P}$ of $I$ into finite nonempty sets for which
   {eq}`eq-partition-norm` holds with $C=2\lambda$. If {eq}`eq-partition-norm` holds for a partition $\mathcal{P}$ of $I$ into finite
   nonempty sets and a number $C$, then every $\lambda>C$ is an admissible factor of $X$.
1. Let $Y\neq\{0\}$ be a Banach lattice such that the set $A$ of its atoms of norm $1$ is countable and spans a dense subspace. Then
   $N_Y(s)=\bigl\|\sum_{a\in A}s_aa\bigr\|$ defines a normalised absolute norm on $c_{00}(A)$, and $Y$ is isometrically lattice isomorphic
   to $\bigl(\bigoplus_{a\in A}\mathbb{R}\bigr)_{N_Y}$, where $a\in A$ corresponds to the unit vector $e_a$. So (1) and (2) apply to $Y$.
:::

:::{prf:proof}
Let $\lambda$ be an admissible factor of $X$. By {prf:ref}`thm-cover-criterion`(1) with $J=\emptyset$ there is a locally finite cover
$\mathcal{G}$ of $I$ with $H_{\mathcal{G}}\leq\lambda N$. So (a) implies (b). Next let $\mathcal{G}$ be a locally finite cover of $I$ and
$C$ a real number with $H_{\mathcal{G}}\leq CN$. Then $C\geq1$. If $I$ is finite, then {eq}`eq-partition-norm` holds for $\mathcal{P}=\{I\}$
and the constant $1$. If $I$ is infinite, we may assume that $I=\mathbb{N}$, and {prf:ref}`prop-window-covers`(2) gives a partition of
$\mathbb{N}$ into finite intervals for which {eq}`eq-partition-norm` holds with the constant $2C$. So (b) implies (c), and the first
assertion of (2) is proved.

Suppose that {eq}`eq-partition-norm` holds for $\mathcal{P}$ and $C$, and let $N_0(s)$ be the left-hand side. As in the proof of
{prf:ref}`prop-window-covers`(1), $N_0$ is a normalised absolute norm with $N\leq N_0\leq CN$. So the identity map of $c_{00}(I)$ extends to
a lattice isomorphism $U$ of $X$ onto $X_0=\bigl(\bigoplus_{i\in I}\mathbb{R}\bigr)_{N_0}$ with $\|U\|\leq C$ and $\|U^{-1}\|\leq1$. The
Banach lattice $X_0$ is isometrically lattice isomorphic to the $\ell^1$-sum of the finite-dimensional Banach lattices
$\bigl(\bigoplus_{i\in P}\mathbb{R}\bigr)_{N_P}$, $P\in\mathcal{P}$, because both are completions of $c_{00}(I)$ with the norm $N_0$. So (c)
implies (d).

An $\ell^1$-sum of a countable family of finite-dimensional Banach lattices is $1^+$-projective by {prf:ref}`thm-ell-one-sums`(1), since its
summands are $1^+$-projective by {prf:ref}`cor-finite-dimensional-projective` and are separable, so that their positive cones have
quasi-interior points ({prf:ref}`prop-principal-ideals`(4)). By {prf:ref}`lem-projective-retract` (d) implies (a). In the situation of the
preceding paragraph the same lemma, applied to $U$ and $U^{-1}$, shows that $C\mu$ is an admissible factor of $X$ for every $\mu>1$. This
proves the second assertion of (2).

(3) The Banach lattice $Y$ is Archimedean ({prf:ref}`prop-lattice-norm`(2)). So two different elements of $A$ are disjoint by
{prf:ref}`prop-atom-coefficients`(4), since both have norm $1$. By induction, with parts (2), (4), and (5) of
{prf:ref}`prop-vector-lattice-rules`, $\bigl|\sum_{a\in A}s_aa\bigr|=\sum_{a\in A}|s_a|a$ for $s\in c_{00}(A)$. Hence $N_Y$ is a normalised
absolute norm, since the elements of $A$ are linearly independent, and $s\mapsto\sum_{a\in A}s_aa$ is an isometric lattice homomorphism of
$c_{00}(A)$ with the norm $N_Y$ onto a dense subspace of $Y$ ({prf:ref}`prop-lattice-homomorphisms`). It extends to an isometric lattice
isomorphism of the completion onto $Y$, because the lattice operations are continuous ({prf:ref}`prop-lattice-norm`(1)). The set $A$ is not
empty, since $Y\neq\{0\}$.
:::

The factor $2$ in part (2) cannot be omitted, as {prf:ref}`ex-overlap-norm` shows. For sums of the kind considered in
{prf:ref}`cor-cover-constant` the passage to a partition gives an explicit equivalent norm for which the sum is $1^+$-projective.

:::{prf:corollary} Partitions for mixed sums
:label: cor-mixed-partition-norms

Let $K$ be a nonempty countable set that is the union of two disjoint sets $I$ and $J$, and let $\rho$ be a normalised absolute norm on
$c_{00}(K)$. Let $(X_k)_{k\in K}$ be a family of separable $1^+$-projective Banach lattices different from $\{0\}$ such that $\gamma(X_i)=1$
for $i\in I$ and $X_j$ has no order unit for $j\in J$. Let $\lambda$ be an admissible factor of $X=\bigl(\bigoplus_{k\in K}X_k\bigr)_\rho$.
For $s\in c_{00}(I)$ and $t\in c_{00}(J)$ let $(s,t)$ be the element of $c_{00}(K)$ that agrees with $s$ on $I$ and with $t$ on $J$. There
is a partition $\mathcal{P}$ of $I$ into finite nonempty sets such that

$$
 \rho_{\mathcal{P}}(s,t)=\sum_{P\in\mathcal{P}}\rho(s|_P)+\sum_{j\in J}|t_j|\qquad(s\in c_{00}(I),\ t\in c_{00}(J))
$$

is a normalised absolute norm on $c_{00}(K)$ with $\rho\leq\rho_{\mathcal{P}}\leq2\lambda\rho$. The Banach lattice $\bigl(\bigoplus_{k\in
K}X_k\bigr)_{\rho_{\mathcal{P}}}$ consists of the same families as $X$ and has an equivalent norm, and it is $1^+$-projective.
:::

:::{prf:proof}
By {prf:ref}`thm-cover-criterion`(1) there is a locally finite cover $\mathcal{G}$ of $I$ with
$H_{\mathcal{G}}(s)+\sum_jt_j\leq\lambda\rho(s,t)$ for all $s,t\geq0$, where $H_{\mathcal{G}}$ is the decomposition norm of $\rho_I$. If $I$
is finite and nonempty, let $\mathcal{P}=\{I\}$, and if $I=\emptyset$, let $\mathcal{P}=\emptyset$. Then
$\sum_{P\in\mathcal{P}}\rho(s|_P)=\rho_I(s)\leq H_{\mathcal{G}}(s)$ by {prf:ref}`prop-cover-decomposition-norm`(1). If $I$ is infinite, then
{prf:ref}`prop-window-covers`(2), applied to $\rho_I$ and to an enumeration of $I$, gives a partition $\mathcal{P}$ with
$\sum_{P\in\mathcal{P}}\rho(s|_P)\leq2H_{\mathcal{G}}(s)$. In all cases

$$
 \rho_{\mathcal{P}}(s,t)\leq2H_{\mathcal{G}}(|s|)+\sum_{j\in J}|t_j|\leq2\lambda\rho(s,t),
$$

and $\rho\leq\rho_{\mathcal{P}}$ by the triangle inequality. The function $\rho_{\mathcal{P}}$ is a norm, and it is absolute and normalised.
By {prf:ref}`def-absolute-sum` the two inequalities imply that the absolute sums for $\rho$ and for $\rho_{\mathcal{P}}$ consist of the same
families and have equivalent norms.

The sum for $\rho_{\mathcal{P}}$ is isometrically lattice isomorphic to the $\ell^1$-sum of the countable family of the Banach lattices
$\bigl(\bigoplus_{i\in P}X_i\bigr)_{\rho_P}$, $P\in\mathcal{P}$, and $X_j$, $j\in J$, because the families of finite support are dense in
both and have the same norm ({prf:ref}`prop-absolute-sum-rules`(1)). The finite sums are $1^+$-projective by
{prf:ref}`thm-finite-sums-constant`(2), since $\gamma(X_i)=1$ for $i\in I$. All summands are separable, so their positive cones have
quasi-interior points ({prf:ref}`prop-principal-ideals`(4)), and {prf:ref}`thm-ell-one-sums`(1) applies.
:::

The numbers $\varepsilon_i$ in the cover criterion can be absorbed into weights of the windows. In this form the criterion has a simple
dual.

:::{prf:proposition} Weighted windows
:label: prop-weighted-windows

Let $N$ be a normalised absolute norm on $c_{00}(\mathbb{N})$, $X=\bigl(\bigoplus_{i\in\mathbb{N}}\mathbb{R}\bigr)_N$ the completion of
$c_{00}(\mathbb{N})$ for $N$, and $1\leq\lambda<\infty$. For $0=n_0<n_1<\cdots$ let $W_k=\{n_{k-1}+1,\dots,n_{k+1}\}$ be the windows of
{prf:ref}`prop-window-covers`. For numbers $c_k>1$, $k\in\mathbb{N}$, and $s\in c_{00}(\mathbb{N})$ let

$$
 N_c(s)=\inf\sum_{k=1}^\infty c_kN(y_k),
$$

where the infimum is taken over all sequences $(y_k)$ in $c_{00}(\mathbb{N})$ with $y_k\geq0$ and $\operatorname{supp}y_k\subseteq W_k$ for
all $k$ and $\sum_ky_k=|s|$. The following are equivalent.

1. $\lambda$ is an admissible factor of $X$.
1. There are $0=n_0<n_1<\cdots$ and $c_k>1$ with $N_c\leq\lambda N$.
1. There are $0=n_0<n_1<\cdots$ and $c_k>1$ with

   $$
    N^*(m)\leq\lambda\max_{k\in\mathbb{N}}\frac{N^*(m|_{W_k})}{c_k}\qquad(m\in c_{00}(\mathbb{N})).
   $$ (eq-weighted-windows)

More precisely, for given numbers $n_k$ and $c_k$ the inequality $N_c\leq\lambda N$ is equivalent to {eq}`eq-weighted-windows`.
:::

:::{prf:proof}
In all decompositions $|s|=\sum_ky_k$ only finitely many $y_k$ are different from $0$, since every element of $\mathbb{N}$ belongs to at
most two windows. {prf:ref}`thm-cover-criterion`(2) applies to $X$ with $J=\emptyset$, because $\mathbb{R}$ is $1^+$-projective and
$\gamma(\mathbb{R})=1$ ({prf:ref}`cor-finite-dimensional-projective` and {prf:ref}`prop-positive-dual-constant-sums`(1)). Let
$\mathcal{W}=\{W_k:k\in\mathbb{N}\}$.

(1)$\Rightarrow$(2). By {prf:ref}`thm-cover-criterion`(2) there are a locally finite cover $\mathcal{G}$ of $\mathbb{N}$ and
$\varepsilon_i>0$ with $H_{\mathcal{G}}(s)+\sum_i\varepsilon_i|s_i|\leq\lambda N(s)$ for all $s$. Choose the numbers $n_k$ as in
{prf:ref}`prop-window-covers`(2), so that $H_{\mathcal{W}}\leq H_{\mathcal{G}}$, and let $c_k=1+\min\{\varepsilon_i:i\in W_k\}$. Let $s\in
c_{00}(\mathbb{N})$. By {prf:ref}`prop-cover-decomposition-norm`(1) there is a decomposition $|s|=\sum_ky_k$ as above with
$\sum_kN(y_k)=H_{\mathcal{W}}(s)$. Since $N(y_k)\leq\|y_k\|_1$,

$$
 \sum_{k=1}^\infty c_kN(y_k)\leq H_{\mathcal{W}}(s)+\sum_{k=1}^\infty\sum_{i\in W_k}\varepsilon_i(y_k)_i
 =H_{\mathcal{W}}(s)+\sum_{i=1}^\infty\varepsilon_i|s_i|\leq\lambda N(s).
$$

(2)$\Rightarrow$(1). Let $\varepsilon_i=2^{-i}\min\{c_k-1:i\in W_k\}>0$ for $i\in\mathbb{N}$. If $|s|=\sum_ky_k$ is a decomposition as
above, then $N(y_k)\geq\max_i(y_k)_i\geq\sum_i2^{-i}(y_k)_i$, so

$$
 \begin{aligned}
 \sum_{k=1}^\infty c_kN(y_k)&=\sum_{k=1}^\infty N(y_k)+\sum_{k=1}^\infty(c_k-1)N(y_k)\\
 &\geq H_{\mathcal{W}}(s)+\sum_{k=1}^\infty\sum_{i\in W_k}\varepsilon_i(y_k)_i
 =H_{\mathcal{W}}(s)+\sum_{i=1}^\infty\varepsilon_i|s_i| .
 \end{aligned}
$$

Taking the infimum we get $H_{\mathcal{W}}(s)+\sum_i\varepsilon_i|s_i|\leq N_c(s)\leq\lambda N(s)$, and (1) follows from
{prf:ref}`thm-cover-criterion`(2).

It remains to prove the last assertion. The function $N_c$ is an absolute norm. Indeed it is positively homogeneous and depends only on
$|s|$, and $N_c\geq N$ by the triangle inequality for $N$. If $|s|\leq|s'|$, then a decomposition of $|s'|$ gives a decomposition of $|s|$
with smaller parts, by multiplication of the coordinates with numbers in $[0,1]$. So $N_c(s)\leq N_c(s')$. Since the sum of decompositions
of $|s|$ and $|s'|$ is a decomposition of $|s|+|s'|\geq|s+s'|$, the triangle inequality holds. It is finite, because $s=\sum_i s_ie_i$ and
every $i$ belongs to some $W_k$. For $m\in c_{00}(\mathbb{N})$ let $\mu(m)=\max_kN^*(m|_{W_k})/c_k$. The maximum exists, because only
finitely many windows meet $\operatorname{supp}m$.

Suppose that $N_c\leq\lambda N$, and let $m\in c_{00}(\mathbb{N})$. By {prf:ref}`prop-absolute-norm-rules`(4) there is $t$ with $N(t)\leq1$
and $\sum_im_it_i=N^*(m)$. For every decomposition $|t|=\sum_ky_k$ as above, Hölder's inequality gives

$$
 \begin{aligned}
 N^*(m)&\leq\sum_{i=1}^\infty|m_i||t_i|=\sum_{k=1}^\infty\sum_{i\in W_k}|m_i|(y_k)_i\\
 &\leq\sum_{k=1}^\infty N^*(m|_{W_k})N(y_k)\leq\mu(m)\sum_{k=1}^\infty c_kN(y_k).
 \end{aligned}
$$

So $N^*(m)\leq\mu(m)N_c(t)\leq\lambda\mu(m)$, which is {eq}`eq-weighted-windows`.

Conversely suppose that {eq}`eq-weighted-windows` holds. Let $s\in c_{00}(\mathbb{N})$ with $s\geq0$ and $s\neq0$, and let
$S=\operatorname{supp}s$. By {prf:ref}`cor-norming-functionals`, applied to $\mathbb{R}^S$ with the norm $N_c$, there is $m\in c_{00}(S)$
with $\sum_im_is_i=N_c(s)$ and $\bigl|\sum_im_it_i\bigr|\leq N_c(t)$ for all $t\in c_{00}(S)$. Since $N_c$ is absolute, $|m|$ has the second
property too, and since $s\geq0$, it follows that it has the first one. So we may assume that $m\geq0$. Let $k\in\mathbb{N}$, and let $t\in
c_{00}(S\cap W_k)$ with $t\geq0$ and $N(t)\leq1$. Then $\sum_im_it_i\leq N_c(t)\leq c_kN(t)\leq c_k$. By
{prf:ref}`prop-absolute-norm-rules`(4) this gives $N^*(m|_{W_k})\leq c_k$. Hence $\mu(m)\leq1$, and $N^*(m)\leq\lambda$ by
{eq}`eq-weighted-windows`. Therefore $N_c(s)=\sum_im_is_i\leq N^*(m)N(s)\leq\lambda N(s)$.
:::

:::{prf:example} Overlapping pairs
:label: ex-overlap-norm

Let $\mathcal{G}$ be the locally finite cover of $\mathbb{N}$ by the sets $\{k,k+1\}$ with $k\in\mathbb{N}$, and let $N$ be the
decomposition norm of $\|\cdot\|_\infty$ for $\mathcal{G}$. So for $s\in c_{00}(\mathbb{N})$

$$
 N(s)=\inf\sum_{k=1}^\infty\|y_k\|_\infty,
$$

where the infimum is taken over all sequences $(y_k)$ in $c_{00}(\mathbb{N})$ with $y_k\geq0$ and $\operatorname{supp}y_k\subseteq\{k,k+1\}$
for all $k$ and $\sum_ky_k=|s|$. Let $X=\bigl(\bigoplus_{i\in\mathbb{N}}\mathbb{R}\bigr)_N$ be the completion of $c_{00}(\mathbb{N})$ for
$N$.

1. $N$ is a normalised absolute norm, $\frac12\|s\|_1\leq N(s)\leq\|s\|_1$ for all $s$, and $N(e_k+e_{k+1})=1$ for all $k$.
1. $X$ is $1^+$-projective.
1. For every partition $\mathcal{P}$ of $\mathbb{N}$ into finite nonempty sets there is $s\in c_{00}(\mathbb{N})$ with
   $\sum_{P\in\mathcal{P}}N(s|_P)=2N(s)$ and $s\neq0$. So {eq}`eq-partition-norm` does not hold for a number $C<2$.
1. $X$ is lattice isomorphic to $\ell^1$, but it is not isometrically lattice isomorphic to an $\ell^1$-sum of finite-dimensional Banach
   lattices.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-cover-decomposition-norm`(1) $N$ is a normalised absolute norm with $N\leq\|\cdot\|_1$, and it agrees with
$\|\cdot\|_\infty$ on the vectors that are supported in a set $\{k,k+1\}$. For a decomposition $|s|=\sum_ky_k$ as in the definition,
$\|y_k\|_\infty\geq\frac12\|y_k\|_1$. Hence $N(s)\geq\frac12\|s\|_1$.

(2) By {prf:ref}`prop-cover-decomposition-norm`(5) the decomposition norm of $N$ for $\mathcal{G}$ is $N$. So the number $D$ of
{prf:ref}`cor-cover-constant` is $1$ for $X$, with $I=\mathbb{N}$ and $J=\emptyset$; the assumptions hold, because $\mathbb{R}$ is
$1^+$-projective and $\gamma(\mathbb{R})=1$ ({prf:ref}`cor-finite-dimensional-projective` and
{prf:ref}`prop-positive-dual-constant-sums`(1)). By part (3) of that corollary $X$ is $1^+$-projective.

(3) Since the members of $\mathcal{P}$ are finite, there is $k$ such that $k$ and $k+1$ belong to different members of $\mathcal{P}$. For
$s=e_k+e_{k+1}$ the sum is $N(e_k)+N(e_{k+1})=2$, and $N(s)=1$.

(4) By (1) the identity map of $c_{00}(\mathbb{N})$ extends to a lattice isomorphism of $X$ onto $\ell^1$. Suppose that there is an
isometric lattice isomorphism $U$ of $X$ onto the $\ell^1$-sum $Y$ of a family $(Y_\alpha)$ of finite-dimensional Banach lattices. The
elements $e_k$ are atoms of $X$, because $0\leq x\leq e_k$ implies that $x_i=0$ for $i\neq k$. So $u_k=Ue_k$ is an atom of $Y$ with
$\|u_k\|=1$. Some coordinate of $u_k$ is different from $0$, say the one in $Y_\alpha$. The element of $Y$ that agrees with $u_k$ in this
coordinate and is $0$ in all others is between $0$ and $u_k$, so it is a multiple of $u_k$, and it is therefore equal to $u_k$. So $u_k$
belongs to exactly one summand $Y_{\alpha(k)}$. If $\alpha(k)\neq\alpha(k+1)$, then $\|u_k+u_{k+1}\|=\|u_k\|+\|u_{k+1}\|=2$, but
$\|u_k+u_{k+1}\|=N(e_k+e_{k+1})=1$. So all $\alpha(k)$ are equal, and the infinitely many linearly independent elements $u_k$ belong to one
finite-dimensional space. This is a contradiction.
:::

By (2) and (3) the factor $2$ in {prf:ref}`thm-atomic-norms-windows`(2) cannot be replaced by a smaller number: every $\lambda>1$ is an
admissible factor of $X$, but {eq}`eq-partition-norm` needs $C\geq2$.

% history

In the paper of 2015 in which they introduced projective Banach lattices, de Pagter and Wickstead proved that countable $\ell^1$-sums of
$1^+$-projective Banach lattices with quasi-interior points are $1^+$-projective (Theorem 11.11 of {cite}`DePagterWickstead2015`). Avilés,
Martínez-Cervantes, and Rodríguez Abellán introduced the constant $\lambda$ in 2020 and proved a theorem on sequences in
$\lambda$-projective Banach lattices, from which it follows that $\ell^p$ is not $\infty$-projective for $1<p<\infty$ (Definition 1.1 and
Theorem 1.2 of {cite}`AvilesMartinezCervantesRodriguezAbellan2020`). This also follows from {prf:ref}`thm-symmetric-atomic-norms`. A
preprint of Kania and Niwiński of 2026 on semiprojective Banach lattices asks about countable $\ell^1$-sums of semiprojective Banach
lattices (Question 8.2 of {cite}`KaniaNiwinski2026`), and a preprint of Lupini of the same year contains the answer that they are
semiprojective (Theorem 4.3 of {cite}`LupiniSemiprojectivity2026`); see {prf:ref}`thm-ell-one-sums`(2).

The results of this page on other sums come from two preprints of Lupini of 2026, which are on Zenodo. The first one treats absolute sums
{cite:p}`LupiniAbsoluteSums2026`. It contains the theorem on infinite sums of spaces $\ell^1(I)$, with the examples in which the infimum of
the admissible factors is or is not an admissible factor, and the theorem on norms that are invariant under permutations (Theorem 5.1,
Example 5.2, and Theorem 5.3 of {cite}`LupiniAbsoluteSums2026`). For countable sums of $1^+$-projective Banach lattices it proves
{prf:ref}`thm-countable-sums-constant` with the sequences of finite sets and margins that are called chronological here (Theorem 8.1 and
Example 8.3 of {cite}`LupiniAbsoluteSums2026`), and for arbitrary separable summands {prf:ref}`thm-block-sections` (Theorem 8.11 of
{cite}`LupiniAbsoluteSums2026`). It also contains the criterion with locally finite covers, the formula for the constant, and the
characterisation of the semiprojective sums (Theorem 8.12 and Corollaries 8.13 and 8.14 of {cite}`LupiniAbsoluteSums2026`), and it applies
them to completions of $c_{00}(I)$ (Section 8.7 and Example 8.16 of {cite}`LupiniAbsoluteSums2026`).

The second preprint, on the structure of projective Banach lattices, proves the cover criterion again for sums of copies of $\mathbb{R}$ and
uses it to describe the Dedekind $\sigma$-complete Banach lattices that are $\infty$-projective (Theorems 3.1 and 3.4, Corollary 3.2, and
Example 3.3 of {cite}`LupiniProjectiveStructure2026`). Neither of the two preprints has been refereed.

The arguments on this page differ from those of the preprints in three places. The cover criterion is deduced from
{prf:ref}`thm-countable-sums-constant` through {prf:ref}`prop-chronological-covers`, where the first preprint constructs the lifts a second
time and uses the functionals in the proof of the lower estimate again. The theorem on infinite sums of spaces $\ell^1(I)$ and the theorem
on norms that are invariant under permutations are deduced from {prf:ref}`cor-cover-constant`, where the preprint gives separate
constructions.
