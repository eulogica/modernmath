(sec-nested-block-cocycles)=
# Nested-block cocycles and Kolmogorov skew products

A nested-block shift is the shift on random arrangements of blocks on the integers, in which every block consists of smaller blocks, on
infinitely many levels, and the row of the smaller blocks in a block is displaced by a random number of sites. A nested-block cocycle is a
function with integer values that records how the place of the origin inside these blocks changes under the shift. It is the exponent of a
skew product that turns an arbitrary ergodic automorphism of a probability space into a K-automorphism of any prescribed positive entropy.

For example, let a block of level $n$ consist of an even number $N_n$ of blocks of level $n-1$ and of a few sites between them, and call the
first $N_n/2$ of these smaller blocks left blocks and the others right blocks. Let the row of the smaller blocks be displaced, independently
in every block of level $n$, by $0$ sites or by $1$ site, with the probabilities $1-\varepsilon_n$ and $\varepsilon_n$. When the origin
moves by one site, apply to a second coordinate the power of an ergodic automorphism $T$ whose exponent is the change in the number of the
right blocks that contain the origin. The resulting skew product is a K-automorphism for $\varepsilon_n=1/(n+1)$, but it is not one for
$\varepsilon_n=1/(n+1)^2$.

This page contains, as its main results, the ergodicity of the counting extension of a nested-block cocycle
({prf:ref}`lem-counting-extension-of-the-nested-block-shift`); the theorem that the skew product by the cocycle is ergodic exactly if the
map $T$ is, and that it is a K-automorphism in this case if the random displacements have enough overlap
({prf:ref}`thm-nested-block-skew-products-are-kolmogorov`); the formula for its entropy, which does not depend on $T$ and can be prescribed
({prf:ref}`prop-entropy-of-nested-block-skew-products`); and the theorem that the skew product is not a K-automorphism if the displacements
are almost deterministic, with an exact criterion for displacements by $0$ or $1$
({prf:ref}`thm-kolmogorov-property-for-nonuniform-block-shifts`).

It also contains the parameters of the construction ({prf:ref}`def-nested-block-parameters`), estimates for them
({prf:ref}`lem-sizes-of-nested-blocks`), and their existence ({prf:ref}`lem-nested-block-parameters-exist`); the finite trees that describe
one block ({prf:ref}`def-nested-block-tree` and {prf:ref}`lem-places-in-a-nested-block-tree`); the arrays of nested blocks on the line
({prf:ref}`def-block-hierarchy`) and their description by the blocks that contain the origin
({prf:ref}`prop-rooted-codes-of-block-hierarchies`); their stationary law ({prf:ref}`prop-law-of-the-nested-block-shift`), the nested-block
shift ({prf:ref}`def-nested-block-shift`), and the conditional law of a block given all that lies outside it
({prf:ref}`lem-conditional-law-of-a-block`); the nested-block cocycle ({prf:ref}`def-nested-block-cocycle`) and its values
({prf:ref}`prop-values-of-the-nested-block-cocycle`); the skew product ({prf:ref}`def-nested-block-skew-product`) and the labels of the
blocks ({prf:ref}`prop-labels-of-nested-blocks`); a comparison of adjacent displacements ({prf:ref}`lem-comparison-of-adjacent-shifts`); and
an example that is not a K-automorphism because all smallest blocks start at sites of the same parity
({prf:ref}`ex-period-two-obstruction`).

**Conventions.** We write $\mathbb{N}=\{0,1,2,\dots\}$. For integers $a\leq b$ let $[a,b)$ be the set of the integers $t$ with $a\leq t<b$;
it has $b-a$ elements. The elements of $\mathbb{Z}$ are called sites. Logarithms are natural, and $\varphi(t)=-t\log t$ for $t>0$ and
$\varphi(0)=0$. A *standard probability space* is a standard Borel space with a probability measure on its Borel sets; it may have atoms,
and it may consist of one point. Finite sets carry the $\sigma$-algebra of all their subsets, and products the product $\sigma$-algebra.
Automorphisms, the skew product $S\ltimes_cT$, and the cocycle $c^{(t)}$ of a function $c$ are those of [](#sec-cocycles-and-skew-products);
we write $Sx$ for $S(x)$. For a probability measure $\mu$ and an event $A$ with $\mu(A)>0$ the measure $\mu(\cdot\mid A)$ is the conditional
probability given $A$. The law of a random variable is its distribution, and for a probability measure $\pi$ on a finite set we write
$\pi(j)$ for $\pi(\{j\})$. For a set $J$ and a measure $\nu$ the measure $\nu^J$ is the product of copies of $\nu$ that are indexed by $J$.

(sec-nested-block-parameters)=
## Blocks and their parameters

:::{prf:definition} Nested-block parameters
:label: def-nested-block-parameters

For $n\geq1$ let $e_n=2^{-n-20}$.

1. A *system of nested-block parameters* consists of an integer $h_0\geq10$ and, for every $n\geq1$, of an integer $s_n\geq0$, an even
   integer $N_n\geq2$, and integers $u_{n,i}\in\{0,1,\dots,s_n\}$ for $0\leq i<N_n$, such that the following holds. Let

   $$
     D_0=1,\quad D_n=2h_{n-1},\quad H_n=h_{n-1}+s_n,\quad h_n=N_nH_n+n\qquad(n\geq1).
   $$

   Then for every $n\geq1$

   $$
   \begin{aligned}
   s_n+n&\leq e_nh_{n-1}, & s_n+1&\geq4(2D_{n-1}+1)e_n^{-2},
   \end{aligned}
   $$ (eq-nested-block-sizes)

   $$
   \begin{aligned}
   N_n&\geq100\,e_n^{-3}, & (2h_n+1)(n+1)\exp(-e_nN_n/10)&\leq2^{-n},
   \end{aligned}
   $$ (eq-nested-block-union-bound)

   and for every integer $k\neq0$ and every integer $v$

   $$
     \#\big\{i:0\leq i<N_n,\ 0\leq i+k<N_n,\ |u_{n,i+k}-u_{n,i}-v|\leq D_{n-1}\big\}\leq e_n^2N_n .
   $$ (eq-nested-block-spread)

   The number $h_n$ is the *length* of the blocks of level $n$, and $N_n$ is the number of their *children*. We put

   $$
     \theta_n=\frac{N_nh_{n-1}}{h_n}\quad(n\geq1),\qquad\gamma_q=\prod_{j>q}\theta_j\quad(q\geq0).
   $$
1. *Balanced bits* for the system are functions $b_n\colon\{0,\dots,N_n-1\}\to\{0,1\}$, for $n\geq1$, that take each of the values $0$ and
   $1$ exactly $N_n/2$ times. The *bits by halves* are given by $b_n(i)=0$ for $i<N_n/2$ and $b_n(i)=1$ for $i\geq N_n/2$.
1. *Shift laws* are probability measures $\pi_n$ on $\{0,1,\dots,n\}$, for $n\geq1$. The *uniform shift laws* are given by
   $\pi_n(j)=1/(n+1)$. A *noise space* is a standard probability space $(\Omega,\nu)$.
1. *Nested-block data* consist of a system of nested-block parameters, balanced bits for it, shift laws, and a noise space.
:::

The numbers $u_{n,i}$ are fixed once and for all. The randomness of the construction lies in the shifts, which are chosen with the laws
$\pi_n$, and in the noise. The inequalities {eq}`eq-nested-block-union-bound` and {eq}`eq-nested-block-spread` say that there are many
children and that the differences of the numbers $u_{n,i}$ are spread out. Of all these inequalities, the results of this page on the shift
and the skew product use only that $s_n+n\leq e_nh_{n-1}$ and that $N_n\geq100\,e_n^{-3}$. The others serve to recover $T$ from the skew
product, which is the subject of [](#sec-recovery-from-kolmogorov-skew-products).

:::{prf:lemma} Sizes of the blocks
:label: lem-sizes-of-nested-blocks

Let a system of nested-block parameters be given.

1. For every $n\geq1$ we have $h_n\geq N_nh_{n-1}\geq2h_{n-1}$ and $s_n<H_n$. So $h_n\geq2^nh_0$, and the sums $\sum_{n\geq1}1/h_n$ and
   $\sum_{n\geq1}1/N_n$ are finite.
1. We have $1-\theta_n\leq e_n$ for $n\geq1$, and $\gamma_q=\theta_{q+1}\gamma_{q+1}$ and $0\leq1-\gamma_q\leq2^{-q-20}$ for $q\geq0$. In
   particular $\gamma_q>0$, and $\gamma_q\to1$ for $q\to\infty$. For $0\leq j\leq n$ we have $h_jN_{j+1}\cdots
   N_n=h_n\theta_{j+1}\cdots\theta_n$.
1. Let $n\geq1$ and $0\leq f\leq n$, and for $0\leq i<N_n$ let $J_i=[a_i,a_i+h_{n-1})$ with $a_i=f+iH_n+u_{n,i}$. These intervals are
   disjoint subsets of $[0,h_n)$, and $J_{i+1}$ lies to the right of $J_i$. In $[0,h_n)$ there are at most $s_n+n$ sites to the left of
   $J_0$, at most $s_n+n$ sites to the right of $J_{N_n-1}$, and at most $2s_n$ sites between $J_i$ and $J_{i+1}$.
:::

:::{prf:proof}
(1) We have $H_n\geq h_{n-1}$, so $h_n\geq N_nh_{n-1}$, and $N_n\geq2$. Since $h_{n-1}\geq h_0>0$, also $s_n<H_n$. The bound
$N_n\geq100e_n^{-3}\geq2^n$ from {eq}`eq-nested-block-union-bound` gives the second sum.

(2) By the definition of $h_n$ and by {eq}`eq-nested-block-sizes`,

$$
1-\theta_n=\frac{N_ns_n+n}{h_n}\leq\frac{N_n(s_n+n)}{N_nh_{n-1}}\leq e_n .
$$

For numbers $x_1,\dots,x_m\in[0,1]$ we have $1-\prod_l(1-x_l)\leq\sum_lx_l$, by induction on $m$. In the limit this gives
$1-\gamma_q\leq\sum_{j>q}e_j=2^{-q-20}$. The next equation is clear from the definition of $\gamma_q$, and the last one follows from
$N_mh_{m-1}=\theta_mh_m$ for $j<m\leq n$.

(3) The number of sites to the left of $J_0$ is $a_0=f+u_{n,0}\in[0,n+s_n]$. Between $J_i$ and $J_{i+1}$ there are
$a_{i+1}-a_i-h_{n-1}=s_n+u_{n,i+1}-u_{n,i}\in[0,2s_n]$ sites. The number of sites of $[0,h_n)$ to the right of $J_{N_n-1}$ is

$$
\begin{aligned}
h_n-a_{N_n-1}-h_{n-1}&=N_nH_n+n-f-(N_n-1)H_n-u_{n,N_n-1}-h_{n-1}\\
&=(n-f)+(s_n-u_{n,N_n-1})\in[0,n+s_n].
\end{aligned}
$$

All these numbers are nonnegative, so the intervals are disjoint, ordered, and contained in $[0,h_n)$.
:::

:::{prf:lemma} Existence of nested-block parameters
:label: lem-nested-block-parameters-exist

For every integer $m$ there is a system of nested-block parameters with $h_0\geq m$. It can be chosen such that $h_0$, all $H_n$ with
$n\geq1$, and all $u_{n,i}$ are even.
:::

:::{prf:proof}
We choose the numbers in the order $s_1$, $h_0$, and then, for $n=1,2,\dots$, first $s_{n+1}$, then $N_n$, and then the numbers $u_{n,i}$.
We arrange that $s_n$ satisfies the stronger condition

$$
s_n+1\geq8(2D_{n-1}+1)e_n^{-2}
$$ (eq-strong-lower-bound-for-the-gaps)

and that $H_n$ is even. Let $s_1$ be an even integer with {eq}`eq-strong-lower-bound-for-the-gaps` for $n=1$, where $D_0=1$, and then let
$h_0\geq\max\{m,10\}$ be an even integer with $s_1+1\leq e_1h_0$. Then $H_1=h_0+s_1$ is even.

Let $n\geq1$, and let $h_{n-1}$ and $s_n$ be chosen, such that $H_n=h_{n-1}+s_n$ is even. The number $D_n=2h_{n-1}$ is known. Choose
$s_{n+1}$ with {eq}`eq-strong-lower-bound-for-the-gaps` for $n+1$ in place of $n$ and with $s_{n+1}\equiv n\pmod2$. For an even number $N_n$
let $h_n=N_nH_n+n$. If $N_n$ is large enough, then

$$
\begin{gathered}
s_{n+1}+n+1\leq e_{n+1}h_n,\qquad N_n\geq100e_n^{-3},\\
(2h_n+1)(n+1)\exp(-e_nN_n/10)\leq2^{-n},
\end{gathered}
$$

since $h_n$ is an affine function of $N_n$, and moreover

$$
2N_n(2s_n+2D_{n-1}+1)\exp\big(-\tfrac9{32}e_n^4N_n\big)<1 .
$$ (eq-number-of-spread-tests)

Fix such an $N_n$. Then $h_n\equiv n$ and $H_{n+1}=h_n+s_{n+1}\equiv2n\equiv0\pmod2$, as required for the next step.

It remains to choose the numbers $u_{n,i}$. Write $s$, $N$, $e$, and $D$ for $s_n$, $N_n$, $e_n$, and $D_{n-1}$. Let $U$ be the set of the
even integers in $[0,s]$. It has $\lfloor s/2\rfloor+1\geq(s+1)/2$ elements. Let $\bar u_0,\dots,\bar u_{N-1}$ be independent random
variables that are uniformly distributed on $U$; they exist by {prf:ref}`thm-independent-variables-and-products`(2). For integers $k\neq0$
and $v$ let $Y_{k,v}$ be the number of the indices $i$ with $0\leq i<N$, $0\leq i+k<N$, and $|\bar u_{i+k}-\bar u_i-v|\leq D$. We have to
show that, with positive probability, $Y_{k,v}\leq e^2N$ for all $k$ and $v$. If $|k|\geq N$, or if $|v|>s+D$, then $Y_{k,v}=0$, because
$|\bar u_{i+k}-\bar u_i|\leq s$. There remain at most $2N(2s+2D+1)$ pairs $(k,v)$.

Fix one of these pairs. For a given value of $\bar u_i$ the condition on $\bar u_{i+k}$ says that $\bar u_{i+k}$ lies in an interval with
$2D+1$ integers. Since $\bar u_i$ and $\bar u_{i+k}$ are independent, the probability of the condition is at most

$$
\frac{2D+1}{\#U}\leq\frac{2(2D+1)}{s+1}\leq\frac{e^2}4
$$

by {eq}`eq-strong-lower-bound-for-the-gaps`. So $\mathbb{E}(Y_{k,v})\leq e^2N/4$. If one of the variables $\bar u_l$ changes, then only the
terms with $i=l$ and with $i+k=l$ can change, so $Y_{k,v}$ changes by at most $2$. By {prf:ref}`thm-bounded-differences-inequality`, with
$c_l=2$ for all $l$, so that $\sum_lc_l^2=4N$, and with $r=\frac34e^2N$, the probability of $Y_{k,v}\geq e^2N$ is at most

$$
\exp\Big(-\frac{2r^2}{4N}\Big)=\exp\big(-\tfrac9{32}e^4N\big).
$$

By {eq}`eq-number-of-spread-tests` the sum of these probabilities over all pairs is less than $1$. So there are values $u_{n,i}\in U$ of the
variables with $Y_{k,v}<e^2N$ for all $k\neq0$ and all $v$. This is {eq}`eq-nested-block-spread`, and the numbers $u_{n,i}$ are even.
:::

(sec-nested-block-trees)=
## Trees and block hierarchies

The position of all smaller blocks in a block of level $n$ is determined by one shift for each block of positive level. We collect these
shifts in a tree, whose vertices are the addresses of the smaller blocks.

:::{prf:definition} Trees of nested blocks
:label: def-nested-block-tree

Let a system of nested-block parameters be given.

1. For $0\leq j\leq n$ let $\mathcal{A}_{n,j}$ be the set of the sequences $\alpha=(i_n,i_{n-1},\dots,i_{j+1})$ of integers with $0\leq
   i_m<N_m$ for $j<m\leq n$. They are the *addresses of level* $j$ in a block of level $n$. The only element of $\mathcal{A}_{n,n}$ is the
   empty sequence $\emptyset$. For $\alpha\in\mathcal{A}_{n,j}$ and $\beta\in\mathcal{A}_{j,l}$ let $\alpha\beta\in\mathcal{A}_{n,l}$ be the
   concatenation. In particular $\alpha i\in\mathcal{A}_{n,j-1}$ for $j\geq1$ and $0\leq i<N_j$.
1. An $n$-*tree* is a family $\tau$ of integers $\tau(\alpha)\in\{0,\dots,j\}$, one for every $\alpha\in\mathcal{A}_{n,j}$ with $1\leq j\leq
   n$. We put $\tau(\alpha)=0$ for $\alpha\in\mathcal{A}_{n,0}$. The finite set of the $n$-trees is $\mathcal{T}_n$; the set $\mathcal{T}_0$
   has one element. The number $\tau(\emptyset)$ is the *root shift*. For $\alpha\in\mathcal{A}_{n,j}$ the $j$-tree $\tau_\alpha$ with
   $\tau_\alpha(\beta)=\tau(\alpha\beta)$ is the *subtree* of $\tau$ at $\alpha$.
1. The *starts* of the addresses in $\tau\in\mathcal{T}_n$ are the integers $\sigma_\tau(\alpha)$ with

   $$
     \sigma_\tau(\emptyset)=0,\qquad\sigma_\tau(\alpha i)=\sigma_\tau(\alpha)+\tau(\alpha)+iH_j+u_{j,i}
   $$ (eq-starts-of-addresses)

   for $\alpha\in\mathcal{A}_{n,j}$, $j\geq1$, and $0\leq i<N_j$, and $J_\tau(\alpha)=[\sigma_\tau(\alpha),\sigma_\tau(\alpha)+h_j)$ for
   $\alpha\in\mathcal{A}_{n,j}$.
1. Let shift laws $\pi_j$ and a noise space $(\Omega,\nu)$ be given. The probability measure $P_n$ on $\mathcal{T}_n$ is the product of the
   measures $\pi_j$ over all addresses $\alpha\in\mathcal{A}_{n,j}$ with $1\leq j\leq n$; so the shifts $\tau(\alpha)$ are independent under
   $P_n$, and those at addresses of level $j$ have the law $\pi_j$. A *decorated* $n$-tree is a pair $(\tau,w)$ with $\tau\in\mathcal{T}_n$
   and $w\in\Omega^{[0,h_n)}$, and $Q_n=P_n\otimes\nu^{[0,h_n)}$ is a probability measure on the set of these pairs. The *decorated subtree*
   of $(\tau,w)$ at $\alpha\in\mathcal{A}_{n,j}$ is the decorated $j$-tree $(\tau_\alpha,w_\alpha)$ with
   $w_\alpha(t)=w(\sigma_\tau(\alpha)+t)$ for $0\leq t<h_j$.
:::

:::{prf:lemma} Places in a tree
:label: lem-places-in-a-nested-block-tree

Let a system of nested-block parameters be given, let $0\leq j\leq n$, and let $\tau\in\mathcal{T}_n$.

1. For $\alpha\in\mathcal{A}_{n,j}$ and $\beta\in\mathcal{A}_{j,l}$ we have
   $\sigma_\tau(\alpha\beta)=\sigma_\tau(\alpha)+\sigma_{\tau_\alpha}(\beta)$ and $J_\tau(\alpha\beta)\subseteq J_\tau(\alpha)$.
1. The intervals $J_\tau(\alpha)$ with $\alpha\in\mathcal{A}_{n,j}$ are disjoint subsets of $[0,h_n)$, and their union has
   $h_n\theta_{j+1}\cdots\theta_n$ elements. If $J_\tau(\beta)$ meets $J_\tau(\alpha)$, where $\alpha\in\mathcal{A}_{n,j}$ and
   $\beta\in\mathcal{A}_{n,l}$ with $l\leq j$, then $\alpha$ is an initial segment of $\beta$.
1. Let shift laws and a noise space be given, and let $(\tau,w)$ be a random decorated $n$-tree with the law $Q_n$. Let $\xi$ be the family
   of the shifts of $\tau$ at the addresses of the levels $>j$, and let $w^\circ(t)$ be $w(t)$ for the sites $t\in[0,h_n)$ that lie in no
   interval $J_\tau(\alpha)$ with $\alpha\in\mathcal{A}_{n,j}$, and a fixed symbol $\ast\notin\Omega$ for the other sites. Then the starts
   $\sigma_\tau(\alpha)$ with $\alpha\in\mathcal{A}_{n,j}$ are functions of $\xi$, the decorated subtrees $(\tau_\alpha,w_\alpha)$ with
   $\alpha\in\mathcal{A}_{n,j}$ have the law $Q_j$, and these subtrees and the pair $(\xi,w^\circ)$ are independent. In particular, if
   $n\geq1$, then the root shift and the decorated subtrees at the $N_n$ addresses of level $n-1$ are independent, with the laws $\pi_n$ and
   $Q_{n-1}$.
:::

:::{prf:proof}
(1) The equation holds for $\beta=\emptyset$. If it holds for $\beta$, of level $m\geq1$, then by {eq}`eq-starts-of-addresses`

$$
\begin{aligned}
\sigma_\tau(\alpha\beta i)&=\sigma_\tau(\alpha\beta)+\tau(\alpha\beta)+iH_m+u_{m,i}\\
&=\sigma_\tau(\alpha)+\sigma_{\tau_\alpha}(\beta)+\tau_\alpha(\beta)+iH_m+u_{m,i}=\sigma_\tau(\alpha)+\sigma_{\tau_\alpha}(\beta i).
\end{aligned}
$$

If $\alpha$ has the level $j\geq1$, then {prf:ref}`lem-sizes-of-nested-blocks`(3) with $f=\tau(\alpha)$ says that the intervals
$J_\tau(\alpha i)$ with $0\leq i<N_j$ are disjoint subsets of $J_\tau(\alpha)$. The inclusion follows by induction on the length of $\beta$.

(2) For $j=n$ the only interval is $[0,h_n)$. Let the intervals of the level $j\geq1$ be disjoint subsets of $[0,h_n)$. Two different
addresses of level $j-1$ either extend different addresses of level $j$, or they are $\alpha i$ and $\alpha i'$ with $i\neq i'$. In both
cases their intervals are disjoint, by the remark in the proof of (1). The number of elements of the union is $h_jN_{j+1}\cdots
N_n=h_n\theta_{j+1}\cdots\theta_n$ by {prf:ref}`lem-sizes-of-nested-blocks`(2). For the last statement let $\alpha'\in\mathcal{A}_{n,j}$ be
the initial segment of $\beta$ of this level. By (1), $J_\tau(\beta)\subseteq J_\tau(\alpha')$, so $J_\tau(\alpha')$ meets $J_\tau(\alpha)$,
and $\alpha'=\alpha$.

(3) By {eq}`eq-starts-of-addresses` the start of an address depends only on the shifts at its proper initial segments, which have higher
levels. The family $\xi$ and the subtrees $\tau_\alpha$ with $\alpha\in\mathcal{A}_{n,j}$ consist of disjoint groups of the independent
shifts, so they are independent, and $\tau_\alpha$ has the law $P_j$. Fix a value of $\xi$ that has positive probability. Then the intervals
$J_\tau(\alpha)$ are fixed and disjoint. So, given this value, the subtrees $\tau_\alpha$, the restrictions of $w$ to the intervals
$J_\tau(\alpha)$, and the restriction of $w$ to the rest of $[0,h_n)$ are independent, the functions $w_\alpha$ have the law
$\nu^{[0,h_j)}$, and the decorated subtrees are therefore independent of each other and of $w^\circ$ with the law $Q_j$. This conditional
law of the family of the decorated subtrees does not depend on the value of $\xi$. So the family is independent of $(\xi,w^\circ)$. For
$j=n-1$ the family $\xi$ is the root shift.
:::

We now fill the whole line with blocks. At each site and for each level we record in which position of a block the site lies, and which
shift this block has.

:::{prf:definition} Block hierarchies
:label: def-block-hierarchy

Let a system of nested-block parameters be given. For $j\geq0$ let $\mathcal{R}_j$ be the finite set
$\{\ast\}\cup\big([0,h_j)\times\{0,1,\dots,j\}\big)$, whose element $\ast$ is called *blank*. An *array* is a family
$\rho=(\rho_j(t))_{j\geq0,\,t\in\mathbb{Z}}$ with $\rho_j(t)\in\mathcal{R}_j$. The *shift* $S$ of arrays is given by
$(S\rho)_j(t)=\rho_j(t+1)$.

1. Let $v\in\mathbb{Z}$. The interval $[v,v+h_j)$ is a *block of level* $j$, or a $j$-*block*, of $\rho$ with the *start* $v$ and the
   *shift* $f\in\{0,\dots,j\}$, if $\rho_j(v+p)=(p,f)$ for all $p\in[0,h_j)$.
1. The array $\rho$ is a *block hierarchy* if it has the following properties.

   - (H1) If $\rho_j(t)=(p,f)$, then $[t-p,t-p+h_j)$ is a $j$-block with the shift $f$.
   - (H2) Let $j\geq1$, and let $[v,v+h_j)$ be a $j$-block with the shift $f$. Then for $0\leq i<N_j$ the interval $[v_i,v_i+h_{j-1})$ with
     $v_i=v+f+iH_j+u_{j,i}$ is a $(j-1)$-block, the $i$th *child* of $[v,v+h_j)$, and every $(j-1)$-block that meets $[v,v+h_j)$ is one of
     its children.
   - (H3) Every $(j-1)$-block with $j\geq1$ is a child of a $j$-block.
   - (H4) Every finite set of sites is contained in an $n$-block for some $n\geq0$.

The set of the block hierarchies is denoted by $\mathcal{H}$. For $j\geq0$ let $A_j$ be the set of the $\rho\in\mathcal{H}$ such that $0$
lies in a $j$-block, that is, $\rho_j(0)\neq\ast$. For $\rho\in A_j$ we write $\rho_j(0)=(p_j(\rho),F_j(\rho))$. So $p_j$ is the position of
the site $0$ in its $j$-block, and $F_j$ is the shift of this block, with $F_0=0$.
:::

By (H1), two $j$-blocks of a block hierarchy that have a site in common are equal. A $j$-block of $\rho$ is translated by $-1$ in $S\rho$.

:::{prf:proposition} Trees and codes of block hierarchies
:label: prop-rooted-codes-of-block-hierarchies

Let a system of nested-block parameters be given.

1. The set $\mathcal{H}$ is a Borel subset of the compact metrizable space of all arrays, and $S(\mathcal{H})=\mathcal{H}$. So $\mathcal{H}$
   is a standard Borel space, and $S$ is a bijection of $\mathcal{H}$ that is measurable together with its inverse.
1. Let $B=[v,v+h_n)$ be an $n$-block of $\rho\in\mathcal{H}$. There is exactly one $n$-tree $\tau$, the *tree of* $B$, such that for $0\leq
   j\leq n$ and $t\in B$

   $$
     \rho_j(t)=\begin{cases}\big(t-v-\sigma_\tau(\alpha),\tau(\alpha)\big)&\text{if }t-v\in J_\tau(\alpha),\ \alpha\in\mathcal{A}_{n,j},\\
     \ast&\text{if }t-v\notin J_\tau(\alpha)\text{ for all }\alpha\in\mathcal{A}_{n,j}.\end{cases}
   $$ (eq-records-of-a-tree)

   The $j$-blocks that meet $B$ are the intervals $v+J_\tau(\alpha)$ with $\alpha\in\mathcal{A}_{n,j}$, and we say that $\alpha$ is the
   *address* of $v+J_\tau(\alpha)$ in $B$. The $i$th child of the block with the address $\alpha$ has the address $\alpha i$.
1. Every $j$-block of $\rho\in\mathcal{H}$ is contained in exactly one $n$-block, for every $n\geq j$. Every finite set of sites is
   contained in an $n$-block for all large $n$. In particular $A_0\subseteq A_1\subseteq\cdots$ and $\bigcup_jA_j=\mathcal{H}$.
1. For $\rho\in A_n$ let $\tau_n(\rho)$ be the tree of the $n$-block that contains $0$. If $n\geq1$ and $\rho\in A_{n-1}$, let $i_n(\rho)$
   be the index of the child of this block that contains $0$, and let $\vartheta_n(\rho)\in\mathcal{T}_{n-1}^{N_n-1}$ be the family of the
   subtrees of $\tau_n(\rho)$ at the addresses $i\neq i_n(\rho)$ of level $n-1$, in the order of $i$. Then

   $$
     p_n=p_{n-1}+F_n+i_nH_n+u_{n,i_n}\qquad\text{on }A_{n-1}.
   $$ (eq-recursion-for-the-positions)

   Let $q\geq0$. The map

   $$
     \Phi_q(\rho)=\big(p_q(\rho),\tau_q(\rho),(i_n(\rho),F_n(\rho),\vartheta_n(\rho))_{n>q}\big)
   $$

   is an isomorphism of standard Borel spaces from $A_q$ onto the set $\mathcal{C}_q'$ of those elements of

   $$
     \mathcal{C}_q=[0,h_q)\times\mathcal{T}_q\times\prod_{n>q}\big(\{0,\dots,N_n-1\}\times\{0,\dots,n\}\times\mathcal{T}_{n-1}^{N_n-1}\big)
   $$

   for which the numbers $p_n$ with $n>q$ that are defined by {eq}`eq-recursion-for-the-positions` satisfy $p_n\to\infty$ and
   $h_n-p_n\to\infty$ for $n\to\infty$. An element of $\mathcal{C}_q$ belongs to $\mathcal{C}_q'$ if $1\leq i_n\leq N_n-2$ for all large
   $n$.
:::

:::{prf:proof}
(1) The space of arrays is a product of countably many finite sets. Each of the conditions (H1)–(H4) is a countable intersection of
countable unions of conditions that depend on finitely many entries of the array, so $\mathcal{H}$ is a Borel set. All four conditions are
invariant under translations of $\mathbb{Z}$, so $S(\mathcal{H})=\mathcal{H}$. The rest follows from {prf:ref}`cor-borel-subspace-standard`.

(2) Put $B_\emptyset=B$. If the $j$-block $B_\alpha$ is defined for an address $\alpha\in\mathcal{A}_{n,j}$ with $j\geq1$, let
$\tau(\alpha)$ be its shift, and let $B_{\alpha i}$ be its $i$th child. This defines an $n$-tree $\tau$, and by (H2) and
{eq}`eq-starts-of-addresses` we have $B_\alpha=v+J_\tau(\alpha)$ for all $\alpha$. We show by induction, from $j=n$ downwards, that every
$j$-block $B'$ that meets $B$ is one of the blocks $B_\alpha$. For $j=n$ we have $B'=B$ by (H1). Let the claim hold for $j\geq1$, and let
$B'$ be a $(j-1)$-block that meets $B$. By (H3), $B'$ is a child of a $j$-block $B''$, and $B'\subseteq B''$ by
{prf:ref}`lem-sizes-of-nested-blocks`(3). So $B''$ meets $B$, thus $B''=B_\alpha$ for some $\alpha$, and $B'=B_{\alpha i}$ for some $i$.
This proves the claim. Now let $0\leq j\leq n$ and $t\in B$. If $\rho_j(t)\neq\ast$, then by (H1) the site $t$ lies in a $j$-block, which is
$B_\alpha$ for some $\alpha$, and $\rho_j(t)$ is as in {eq}`eq-records-of-a-tree` because $B_\alpha$ has the start $v+\sigma_\tau(\alpha)$
and the shift $\tau(\alpha)$. If $t\in B_\alpha$ with $\alpha\in\mathcal{A}_{n,j}$, then $\rho_j(t)\neq\ast$. This proves
{eq}`eq-records-of-a-tree`. Conversely {eq}`eq-records-of-a-tree` for a tree $\tau$ implies that $v+J_\tau(\alpha)$ is a $j$-block with the
shift $\tau(\alpha)$ for every $\alpha\in\mathcal{A}_{n,j}$, and by {eq}`eq-starts-of-addresses` and (H2) this is $B_\alpha$, by induction
on the length of $\alpha$. So $\tau$ is unique.

(3) By (H3) and {prf:ref}`lem-sizes-of-nested-blocks`(3) every $j$-block is contained in a $(j+1)$-block, and by induction in an $n$-block
for every $n\geq j$. The $n$-block is unique by (H1). With (H4) this gives the other statements.

(4) Let $J_n=[-p_n,h_n-p_n)$ be the $n$-block of $\rho\in A_n$ that contains $0$. For $\rho\in A_{n-1}$ its $i_n$th child is $J_{n-1}$, so
$-p_{n-1}=-p_n+F_n+i_nH_n+u_{n,i_n}$ by (H2). This is {eq}`eq-recursion-for-the-positions`.

The coordinates of $\Phi_q(\rho)$ have finitely many values, and those of the level $n$ depend only on the entries of $\rho$ at the levels
$\leq n$ and at the sites $t$ with $|t|\leq h_n$. So $\Phi_q\colon A_q\to\mathcal{C}_q$ is a Borel map. By (3) the blocks $J_n$ with $n\geq
q$ increase and exhaust $\mathbb{Z}$, so $\Phi_q(\rho)\in\mathcal{C}_q'$. The code $\Phi_q(\rho)$ determines $\rho$: it determines $p_n$ for
$n\geq q$ by {eq}`eq-recursion-for-the-positions`, and it determines $\tau_n(\rho)$ for $n\geq q$, since $\tau_n(\rho)$ is the $n$-tree with
the root shift $F_n$ whose subtree at the address $i_n$ is $\tau_{n-1}(\rho)$ and whose other subtrees of level $n-1$ are given by
$\vartheta_n(\rho)$; and then {eq}`eq-records-of-a-tree` gives $\rho_j(t)$ for $j\leq n$ and $t\in J_n$. So $\Phi_q$ is injective.

To see that the image is $\mathcal{C}_q'$, let an element of $\mathcal{C}_q'$ be given. For $n\geq q$ define $p_n$ by
{eq}`eq-recursion-for-the-positions`, define the $n$-trees $\tau_n$ by the recursion that was just described, and let $J_n=[-p_n,h_n-p_n)$.
By {eq}`eq-starts-of-addresses` we have $\sigma_{\tau_n}(i_n)=p_n-p_{n-1}$ for $n>q$, so $J_{n-1}=-p_n+J_{\tau_n}(i_n)$. Hence $0\in
J_q\subseteq J_{q+1}\subseteq\cdots$, and by assumption the union of these intervals is $\mathbb{Z}$. For $t\in J_n$ and $j\leq n$ let
$\rho_j(t)$ be given by {eq}`eq-records-of-a-tree` with $v=-p_n$ and $\tau=\tau_n$. This does not depend on the choice of $n$. Indeed, let
$j\leq n-1$ and $t\in J_{n-1}$. By {prf:ref}`lem-places-in-a-nested-block-tree`(2) and (1) the intervals of level $j$ of $\tau_n$ that meet
$J_{\tau_n}(i_n)$ are the intervals $J_{\tau_n}(i_n\beta)=\sigma_{\tau_n}(i_n)+J_{\tau_{n-1}}(\beta)$ with $\beta\in\mathcal{A}_{n-1,j}$,
and $\tau_n(i_n\beta)=\tau_{n-1}(\beta)$. So the formula for $n$ and the one for $n-1$ give the same value $\rho_j(t)$. We have obtained an
array $\rho$ with the following property: if $n\geq\max\{j,q\}$, then a site $t\in J_n$ with $\rho_j(t)=(p,f)$ lies in an interval
$-p_n+J_{\tau_n}(\alpha)$ with $\alpha\in\mathcal{A}_{n,j}$, this interval has the start $t-p$ and is a $j$-block with the shift
$f=\tau_n(\alpha)$, and all the intervals $-p_n+J_{\tau_n}(\alpha)$ with $\alpha\in\mathcal{A}_{n,j}$ are $j$-blocks. The properties
(H1)–(H4) follow. For (H1) take $n$ so large that $t\in J_n$. For (H2) take $n\geq q$ with $n>j$ and $v\in J_n$. Then
$[v,v+h_j)=-p_n+J_{\tau_n}(\alpha)$ for some $\alpha\in\mathcal{A}_{n,j}$; its children are the blocks $-p_n+J_{\tau_n}(\alpha i)$; and a
$(j-1)$-block that has a site in common with it is $-p_n+J_{\tau_n}(\beta)$ for some $\beta\in\mathcal{A}_{n,j-1}$, and $\beta=\alpha i$ for
some $i$ by {prf:ref}`lem-places-in-a-nested-block-tree`(2). For (H3) take $n\geq\max\{j,q\}$ such that $J_n$ contains a site of the
$(j-1)$-block, which is $-p_n+J_{\tau_n}(\alpha i)$ for some $\alpha\in\mathcal{A}_{n,j}$. For (H4) use that $J_n$ is an $n$-block and that
the intervals $J_n$ exhaust $\mathbb{Z}$. By construction $\Phi_q(\rho)$ is the given element.

So $\Phi_q$ is an injective Borel map with the image $\mathcal{C}_q'$, and {prf:ref}`thm-lusin-souslin` shows that $\mathcal{C}_q'$ is a
Borel set and that $\Phi_q$ is an isomorphism onto it. Finally let $1\leq i_n\leq N_n-2$ for all $n\geq n_0>q$. Then the children $i_n-1$
and $i_n+1$ of the tree $\tau_n$ lie on the two sides of $J_{\tau_n}(i_n)$ in $[0,h_n)$, by {prf:ref}`lem-sizes-of-nested-blocks`(3). So
$p_n\geq h_{n-1}$ and $h_n-p_n\geq h_{n-1}$ for $n\geq n_0$, and both numbers tend to $\infty$.
:::

The entries of the code $\Phi_q(\rho)$ can be chosen at random and independently of each other. This gives the law of a random block
hierarchy.

:::{prf:proposition} Stationary law of the block hierarchies
:label: prop-law-of-the-nested-block-shift

Let a system of nested-block parameters and shift laws $\pi_n$ be given.

1. There is exactly one probability measure $\kappa$ on $\mathcal{H}$ such that, for every $q\geq0$, $\kappa(A_q)=\gamma_q$, and under
   $\kappa(\cdot\mid A_q)$ the random variables $p_q$, $\tau_q$, and $i_n$, $F_n$, $\vartheta_n$ for $n>q$ are independent, where $p_q$ is
   uniformly distributed on $[0,h_q)$, $\tau_q$ has the law $P_q$, $i_n$ is uniformly distributed on $\{0,\dots,N_n-1\}$, $F_n$ has the law
   $\pi_n$, and $\vartheta_n$ has the law $P_{n-1}^{N_n-1}$.
1. The measure $\kappa$ is invariant under the shift $S$.
1. For $q\geq0$ and $v\in\mathbb{Z}$ the set of the $\rho\in\mathcal{H}$ that have a $q$-block with the start $v$ has the measure
   $\gamma_q/h_q$.
:::

:::{prf:proof}
(1) For $q\geq0$ let $\chi_q$ be the product measure on $\mathcal{C}_q$ ({prf:ref}`thm-infinite-product-measures`) of the uniform
distribution on $[0,h_q)$, the measure $P_q$, and, for $n>q$, the uniform distribution on $\{0,\dots,N_n-1\}$, the measure $\pi_n$, and the
measure $P_{n-1}^{N_n-1}$. The probability that $i_n\in\{0,N_n-1\}$ is $2/N_n$, and these numbers have a finite sum by
{prf:ref}`lem-sizes-of-nested-blocks`(1). By {prf:ref}`thm-borel-cantelli`, $1\leq i_n\leq N_n-2$ for all large $n$, almost surely. So
$\chi_q(\mathcal{C}_q')=1$ by {prf:ref}`prop-rooted-codes-of-block-hierarchies`(4). Let $\kappa_q$ be the image of $\chi_q$ under the Borel
isomorphism $\Phi_q^{-1}\colon\mathcal{C}_q'\to A_q$, regarded as a probability measure on $\mathcal{H}$ with $\kappa_q(A_q)=1$. The
conditions of (1) for the number $q$ say that $\kappa(A_q)=\gamma_q$ and $\kappa(\cdot\mid A_q)=\kappa_q$, that is, that $\kappa(D\cap
A_q)=\gamma_q\kappa_q(D)$ for every Borel set $D\subseteq\mathcal{H}$.

We show that

$$
\kappa_{q+1}(A_q)=\theta_{q+1}\qquad\text{and}\qquad\kappa_{q+1}(\cdot\mid A_q)=\kappa_q .
$$ (eq-consistency-of-the-block-laws)

Under $\kappa_{q+1}$ the position $p_{q+1}$ is uniformly distributed on $[0,h_{q+1})$ and independent of the tree $\tau_{q+1}$, which
consists of the root shift $F_{q+1}$ and of the independent subtrees at the addresses $i$ of level $q$; $F_{q+1}$ has the law $\pi_{q+1}$,
and the subtrees have the law $P_q$. By (2) of {prf:ref}`prop-rooted-codes-of-block-hierarchies`, $0$ lies in a $q$-block if and only if
$p_{q+1}$ lies in one of the intervals $J_{\tau_{q+1}}(i)$, and then $i=i_{q+1}$ and $p_{q+1}=\sigma_{\tau_{q+1}}(i)+p_q$. So for every
$i\in\{0,\dots,N_{q+1}-1\}$, $p\in[0,h_q)$, and $\tau\in\mathcal{T}_{q+1}$

$$
\begin{aligned}
\kappa_{q+1}\big(A_q\cap\{i_{q+1}=i,\ p_q=p,\ \tau_{q+1}=\tau\}\big)
&=\kappa_{q+1}\big(p_{q+1}=\sigma_\tau(i)+p,\ \tau_{q+1}=\tau\big)\\
&=\frac{P_{q+1}(\{\tau\})}{h_{q+1}} .
\end{aligned}
$$

The sum over all $i$, $p$, and $\tau$ is $\kappa_{q+1}(A_q)=N_{q+1}h_q/h_{q+1}=\theta_{q+1}$. The right side does not depend on $i$ and $p$.
So under $\kappa_{q+1}(\cdot\mid A_q)$ the variables $i_{q+1}$, $p_q$, and $\tau_{q+1}$ are independent, $i_{q+1}$ and $p_q$ are uniformly
distributed, and $\tau_{q+1}$ has the law $P_{q+1}$. Given $i_{q+1}=i$, the tree $\tau_q$ is the subtree of $\tau_{q+1}$ at $i$, and
$\vartheta_{q+1}$ consists of the other subtrees. So $p_q$, $i_{q+1}$, $F_{q+1}$, $\tau_q$, and $\vartheta_{q+1}$ are independent and have
the laws that are required for $\kappa_q$. The variables $i_n$, $F_n$, $\vartheta_n$ with $n>q+1$ are, under $\kappa_{q+1}$, independent of
the pair $(p_{q+1},\tau_{q+1})$, on which the event $A_q$ and the variables just named depend. So the image of $\kappa_{q+1}(\cdot\mid A_q)$
under $\Phi_q$ is $\chi_q$, and this proves {eq}`eq-consistency-of-the-block-laws`.

By {eq}`eq-consistency-of-the-block-laws` and $\gamma_{q+1}\theta_{q+1}=\gamma_q$ we have $\gamma_{q+1}\kappa_{q+1}(D\cap
A_q)=\gamma_q\kappa_q(D)$ for every Borel set $D\subseteq\mathcal{H}$, and by induction

$$
\gamma_n\kappa_n(D\cap A_q)=\gamma_q\kappa_q(D)\qquad(n\geq q).
$$ (eq-increasing-block-laws)

In particular the numbers $\gamma_n\kappa_n(D)$ increase with $n$. The limit $\kappa(D)=\lim_n\gamma_n\kappa_n(D)$ of an increasing sequence
of measures is a measure, and $\kappa(\mathcal{H})=\lim_n\gamma_n=1$. By {eq}`eq-increasing-block-laws`, $\kappa(D\cap
A_q)=\gamma_q\kappa_q(D)$ for every $q$, so $\kappa$ has the required properties. These equations determine $\kappa$ on all sets $D\cap
A_q$, and $\kappa(D)=\lim_q\kappa(D\cap A_q)$, because the sets $A_q$ increase to $\mathcal{H}$. So $\kappa$ is unique.

(2) Let $D\subseteq\mathcal{H}$ be a Borel set and let $n\geq0$. If $\rho\in A_n$ and $p_n(\rho)\leq h_n-2$, then $S\rho\in A_n$,
$p_n(S\rho)=p_n(\rho)+1$, and all other coordinates of the codes $\Phi_n(\rho)$ and $\Phi_n(S\rho)$ agree, since $1$ lies in the $n$-block
of $\rho$ that contains $0$. Under $\kappa_n$ the position $p_n$ is uniformly distributed and independent of the other coordinates.
Therefore

$$
\kappa_n\big(S^{-1}(D)\cap\{p_n\leq h_n-2\}\big)=\kappa_n\big(D\cap\{p_n\geq1\}\big),
$$

and $|\kappa_n(S^{-1}(D))-\kappa_n(D)|\leq1/h_n$. For every Borel set $D'$ we have $\kappa(D')-\kappa_n(D')=\kappa(D'\setminus
A_n)-(1-\gamma_n)\kappa_n(D')$, so $|\kappa(D')-\kappa_n(D')|\leq1-\gamma_n$. For $n\to\infty$ we get $\kappa(S^{-1}(D))=\kappa(D)$.

(3) By (2) we may take $v=0$. The set is $\{\rho\in A_q:p_q(\rho)=0\}$, and its measure is $\gamma_q/h_q$ by (1).
:::

:::{prf:definition} Nested-block shift
:label: def-nested-block-shift

Let nested-block data be given, with the noise space $(\Omega,\nu)$, and let $\kappa$ be the measure of
{prf:ref}`prop-law-of-the-nested-block-shift`. The *nested-block shift* is the map

$$
S\colon X\to X,\qquad X=\mathcal{H}\times\Omega^{\mathbb{Z}},\qquad S(\rho,\omega)=\big(S\rho,(\omega(t+1))_{t\in\mathbb{Z}}\big),
$$

on the standard probability space $(X,\mu)$ with $\mu=\kappa\otimes\nu^{\mathbb{Z}}$. It is an automorphism of $(X,\mu)$, namely the product
of the shift of $\mathcal{H}$ and of the two-sided Bernoulli shift with the base $(\Omega,\nu)$. The blocks of $x=(\rho,\omega)$ are those
of $\rho$, and the sets $A_q$ and the functions $p_q$, $F_q$, $\tau_q$, $i_n$, and $\vartheta_n$ of $\rho$ are regarded as subsets of $X$
and as functions of $x$. The element $\omega(t)$ is the *noise* at the site $t$. The *decorated tree* of a $q$-block $[v,v+h_q)$ of $x$ is
the decorated $q$-tree $(\tau,w)$, where $\tau$ is the tree of the block and $w(t)=\omega(v+t)$ for $0\leq t<h_q$. For $x\in A_q$ let
$\mathbf{t}_q(x)$ be the decorated tree of the $q$-block that contains $0$, and for $0\leq q\leq n$ and $x\in A_q$ let

$$
\alpha_{n,q}(x)=(i_n(x),i_{n-1}(x),\dots,i_{q+1}(x))\in\mathcal{A}_{n,q}
$$

be the address of this block in the $n$-block that contains $0$.
:::

By {eq}`eq-recursion-for-the-positions` and {eq}`eq-starts-of-addresses` we have $p_n=\sigma_{\tau_n}(\alpha_{n,q})+p_q$ on $A_q$ for $n\geq
q$.

:::{prf:lemma} Conditional law of a block
:label: lem-conditional-law-of-a-block

Let $(X,\mu)$ and $S$ be the space and the nested-block shift of given nested-block data.

1. Let $0\leq q\leq n$. Under $\mu(\cdot\mid A_q)$ the position $p_q$, the address $\alpha_{n,q}$, and the decorated tree $\mathbf{t}_n$ of
   the $n$-block that contains $0$ are independent, $p_q$ and $\alpha_{n,q}$ are uniformly distributed on $[0,h_q)$ and on
   $\mathcal{A}_{n,q}$, and $\mathbf{t}_n$ has the law $Q_n$.
1. Let $L$ be the set of the $x\in X$ such that $0$ is the start of a $0$-block. Then $\mu(L)=\gamma_0/h_0$ and $L\subseteq A_n$ for all
   $n$. Under $\mu(\cdot\mid L)$ the address $\alpha_{n,0}$ and the decorated tree $\mathbf{t}_n$ are independent, $\alpha_{n,0}$ is
   uniformly distributed on $\mathcal{A}_{n,0}$, and $\mathbf{t}_n$ has the law $Q_n$, for every $n\geq0$.
1. Let $q\geq0$, and let $V\subseteq\mathbb{Z}$ be a finite nonempty set such that the intervals $[v,v+h_q)$ with $v\in V$ are disjoint; let
   $W$ be their union. Let $G_V$ be the set of the $x\in X$ for which every $v\in V$ is the start of a $q$-block. The *exterior*
   $\sigma$-algebra $\mathcal{E}_V$ on $G_V$ is generated by the restrictions to $G_V$ of the functions $\rho_j(t)$ with $j>q$ and
   $t\in\mathbb{Z}$, of the functions $\rho_j(t)$ with $j\leq q$ and $t\in\mathbb{Z}\setminus W$, and of the functions $\omega(t)$ with
   $t\in\mathbb{Z}\setminus W$. If $\mu(G_V)>0$, then under $\mu(\cdot\mid G_V)$ the decorated trees of the $q$-blocks with the starts $v\in
   V$ have the law $Q_q$, and these trees and the $\sigma$-algebra $\mathcal{E}_V$ are independent. For $V=\{v\}$ we have
   $\mu(G_V)=\gamma_q/h_q$.
1. Let $n\geq1$. Under $\mu(\cdot\mid A_n)$ the position $p_n$, the shift $F_n$, and the decorated trees of the $N_n$ children of the
   $n$-block that contains $0$ are independent, $p_n$ is uniformly distributed on $[0,h_n)$, $F_n$ has the law $\pi_n$, and the decorated
   trees have the law $Q_{n-1}$.
:::

:::{prf:proof}
Let $n\geq0$. On $A_n$ let $J_n=[-p_n,h_n-p_n)$ be the $n$-block that contains $0$, write $\mathbf{t}_n=(\tau_n,w_n)$, let
$\omega_n'(t)=\omega(t)$ for $t\notin J_n$ and $\omega_n'(t)=\ast$ for $t\in J_n$, and let

$$
Z_n=\big(p_n,(i_m,F_m,\vartheta_m)_{m>n},\omega_n'\big).
$$

We claim that under $\mu(\cdot\mid A_n)$ the variables $\mathbf{t}_n$ and $Z_n$ are independent and that $\mathbf{t}_n$ has the law $Q_n$.
For a given $\rho$ the values $\omega(t)$ are independent with the law $\nu$. So, given $\rho$, the variables $w_n$ and $\omega_n'$ are
independent, $w_n$ has the law $\nu^{[0,h_n)}$, and the law of $\omega_n'$ depends on $\rho$ only through $p_n$. Hence $w_n$ is independent
of $(\rho,\omega_n')$. By {prf:ref}`prop-law-of-the-nested-block-shift`(1) the tree $\tau_n$ has the law $P_n$ and is independent of
$(p_n,(i_m,F_m,\vartheta_m)_{m>n})$, so it is independent of $Z_n$. This proves the claim.

(1) By the claim, $p_n$ and $\mathbf{t}_n$ are independent under $\mu(\cdot\mid A_n)$, and $p_n$ is uniformly distributed. Let
$\alpha\in\mathcal{A}_{n,q}$, let $p\in[0,h_q)$, and let $E$ be a measurable set of decorated $n$-trees. Since
$p_n=\sigma_{\tau_n}(\alpha_{n,q})+p_q$ on $A_q$, and since the intervals $J_{\tau_n}(\alpha)$ with $\alpha\in\mathcal{A}_{n,q}$ are
disjoint,

$$
\begin{aligned}
\mu\big(A_q\cap\{\alpha_{n,q}=\alpha,\ p_q=p,\ \mathbf{t}_n\in E\}\,\big|\,A_n\big)
&=\mu\big(p_n=\sigma_{\tau_n}(\alpha)+p,\ \mathbf{t}_n\in E\,\big|\,A_n\big)\\
&=\frac{Q_n(E)}{h_n} .
\end{aligned}
$$

The right side does not depend on $\alpha$ and $p$. This proves (1).

(2) We have $L=\{x\in A_0:p_0(x)=0\}$, and $A_0\subseteq A_n$. So (2) follows from (1) with $q=0$, and from $\mu(A_0)=\gamma_0$.

(3) For $n\geq q$ let $G_V^n$ be the set of the $x\in G_V\cap A_n$ with $W\subseteq J_n$. By
{prf:ref}`prop-rooted-codes-of-block-hierarchies`(3) these sets increase to $G_V$. Let $\xi_n$ be the family of the shifts of $\tau_n$ at
the addresses of the levels $>q$, and let $w_n^\circ$ be equal to $w_n$ at the sites of $[0,h_n)$ that lie in no interval
$J_{\tau_n}(\alpha)$ with $\alpha\in\mathcal{A}_{n,q}$, and equal to $\ast$ at the others. By the claim and by
{prf:ref}`lem-places-in-a-nested-block-tree`(3), under $\mu(\cdot\mid A_n)$ the decorated subtrees of $\mathbf{t}_n$ at the addresses
$\alpha\in\mathcal{A}_{n,q}$ and the variable $Z=(\xi_n,w_n^\circ,Z_n)$ are independent, and these subtrees have the law $Q_q$.

A point $x\in A_n$ with $W\subseteq J_n$ belongs to $G_V$ if and only if for every $v\in V$ there is an address
$\alpha_v\in\mathcal{A}_{n,q}$ with $p_n+v=\sigma_{\tau_n}(\alpha_v)$. So the event $G_V^n$ and the addresses $\alpha_v$, which are
different for different $v$, depend only on $p_n$ and $\xi_n$. These have finitely many values. Fix values with $\mu(p_n=p,\ \xi_n=\xi)>0$
for which this event occurs, and let $G$ be the event $\{p_n=p,\ \xi_n=\xi\}\subseteq G_V^n$. On $G$ the decorated tree of the $q$-block
with the start $v$ is the decorated subtree of $\mathbf{t}_n$ at $\alpha_v$. The functions that generate $\mathcal{E}_V$ are, on $G$,
functions of $Z$ and of the decorated subtrees at the other addresses $\alpha\in\mathcal{A}_{n,q}$, $\alpha\notin\{\alpha_v:v\in V\}$.
Indeed, by {eq}`eq-records-of-a-tree` the entry $\rho_j(t)$ with $q<j\leq n$ and $t\in J_n$ is a function of $p_n$ and $\xi_n$. If $j\leq q$
and $t\in J_n\setminus W$, then $\rho_j(t)$ is either blank, because $t$ lies in no $q$-block, or it is given by the subtree at the address
$\alpha$ of the $q$-block that contains $t$, and this block is disjoint from $W$. The noise at a site $t\in J_n\setminus W$ is given by
$w_n^\circ$ or by one of these decorated subtrees. The array $\rho$ at sites outside $J_n$, and at the levels $>n$ at all sites, is
determined by $p_n$ and $(i_m,F_m,\vartheta_m)_{m>n}$, because this holds, by {eq}`eq-records-of-a-tree`, for the blocks $J_m$ with $m>n$
apart from the subtree at the address of $J_n$. The noise outside $J_n$ is given by $\omega_n'$.

So for $E\in\mathcal{E}_V$ and a measurable set $D$ of families, indexed by $V$, of decorated $q$-trees we have

$$
\mu\big(E\cap G\cap\{(\mathbf{t}_v)_{v\in V}\in D\}\big)=\mu(E\cap G)\,Q_q^V(D),
$$

where $\mathbf{t}_v$ is the decorated tree of the $q$-block with the start $v$. The sum over the values of $(p_n,\xi_n)$ gives the same
equation for $G_V^n$ in place of $G$, and for $n\to\infty$ we obtain it for $G_V$. This is the assertion. The value of $\mu(G_{\{v\}})$ is
given by {prf:ref}`prop-law-of-the-nested-block-shift`(3).

(4) By the claim, $p_n$ and $\mathbf{t}_n$ are independent. The decorated trees of the children are the decorated subtrees of $\mathbf{t}_n$
at the addresses of level $n-1$, and $F_n$ is the root shift. So (4) follows from {prf:ref}`lem-places-in-a-nested-block-tree`(3) with
$j=n-1$.
:::

(sec-nested-block-skew-products)=
## The cocycle, the skew product, and the labels

:::{prf:definition} Nested-block cocycle
:label: def-nested-block-cocycle

Let nested-block data with the balanced bits $b_n$ be given, and let $S$ be the nested-block shift on $(X,\mu)$. For $x\in X$ let $r(x)$ be
the least $j\geq0$ with $x\in A_j$. For $n\geq0$ let

$$
B_n(x)=\sum_{j=r(x)+1}^nb_j(i_j(x))\quad\text{if }n\geq r(x),\qquad B_n(x)=0\quad\text{if }n<r(x).
$$

So $B_n(x)$ is the sum of the bits along the address, in the $n$-block that contains $0$, of the smallest block that contains $0$. Let
$n(x)$ be the least $n$ such that the sites $0$ and $1$ lie in one $n$-block of $x$. The *nested-block cocycle* is the measurable function

$$
c\colon X\to\mathbb{Z},\qquad c(x)=B_{n(x)}(Sx)-B_{n(x)}(x).
$$
:::

:::{prf:proposition} Values of the nested-block cocycle
:label: prop-values-of-the-nested-block-cocycle

Let $c$ be the nested-block cocycle of given nested-block data, let $x\in X$ and $t\in\mathbb{Z}$, and let $c^{(t)}$ be the value at $t$ of
the cocycle of $c$ over $S$ ({prf:ref}`def-cocycle-of-a-function`). For every $n$ such that $0$ and $t$ lie in one $n$-block of $x$

$$
c^{(t)}(x)=B_n(S^tx)-B_n(x).
$$ (eq-values-of-the-cocycle)

In particular $c^{(t)}(x)=\lim_{n\to\infty}\big(B_n(S^tx)-B_n(x)\big)$, and the sequence is constant from some $n$ on.
:::

:::{prf:proof}
Let $0$ and $t$ lie in one $n$-block $B$ of $x$. Then $r(x)\leq n$ and $r(S^tx)\leq n$. The $(n+1)$-block that contains $B$ contains $0$ and
$t$, and $B$ is its child with the index $i_{n+1}(x)=i_{n+1}(S^tx)$. So $B_{n+1}(S^tx)-B_{n+1}(x)=B_n(S^tx)-B_n(x)$. By induction the right
side of {eq}`eq-values-of-the-cocycle` has the same value $\Delta_t(x)$ for all $n$ such that $0$ and $t$ lie in one $n$-block, and by
{prf:ref}`prop-rooted-codes-of-block-hierarchies`(3) this is so for all large $n$. By definition $\Delta_1=c$. For $s,t\in\mathbb{Z}$ let
$n$ be so large that $0$, $t$, and $s+t$ lie in one $n$-block of $x$. Then $0$ and $s$ lie in one $n$-block of $S^tx$, and

$$
\Delta_{s+t}(x)=\big(B_n(S^{s+t}x)-B_n(S^tx)\big)+\big(B_n(S^tx)-B_n(x)\big)=\Delta_s(S^tx)+\Delta_t(x).
$$

So $(t,x)\mapsto\Delta_t(x)$ is a strict cocycle, and $\Delta_t=c^{(t)}$ by {prf:ref}`prop-cocycles-of-one-automorphism`(2).
:::

:::{prf:definition} Nested-block skew product
:label: def-nested-block-skew-product

Let nested-block data be given, with the shift $S$ on $(X,\mu)$ and the cocycle $c$, and let $T$ be an automorphism of a standard
probability space $(I,\lambda)$. The *nested-block skew product* of $T$ is the automorphism

$$
K_T=S\ltimes_cT,\qquad K_T(x,z)=(Sx,T^{c(x)}z),
$$

of $(X\times I,\mu\otimes\lambda)$. By {prf:ref}`prop-skew-product-preserves-the-measure`(4) its powers are
$K_T^t(x,z)=(S^tx,T^{c^{(t)}(x)}z)$ for $t\in\mathbb{Z}$.
:::

If $I$ consists of one point, then $K_T$ is the nested-block shift $S$. So all statements about $K_T$ contain statements about $S$.

The point $T^{-B_n(x)}z$ does not change if the origin moves inside an $n$-block. So every block has a label in $I$. The bits tell how the
label changes from a block to its children.

:::{prf:proposition} Labels of the blocks
:label: prop-labels-of-nested-blocks

Let $K_T$ be the nested-block skew product of an automorphism $T$ of the standard probability space $(I,\lambda)$, for given nested-block
data.

1. Let $B$ be an $n$-block of $x\in X$, and let $z\in I$. The point $T^{c^{(t)}(x)-B_n(S^tx)}z$ is the same for all sites $t\in B$. It is
   called the *label* of $B$ at $(x,z)$. For $x\in A_n$ the $n$-block that contains $0$ has the label $z_n(x,z)=T^{-B_n(x)}z$. The label of
   the translated block $B-1$ of $Sx$ at $K_T(x,z)$ is equal to the label of $B$ at $(x,z)$.
1. If an $n$-block with $n\geq1$ has the label $\zeta$, then its $i$th child has the label $T^{b_n(i)}\zeta$. So the block with the address
   $(i_n,\dots,i_{j+1})$ in it has the label $T^m\zeta$ with $m=b_n(i_n)+\dots+b_{j+1}(i_{j+1})$. For every $t\in\mathbb{Z}$ the second
   coordinate of $K_T^t(x,z)$ is the label at $(x,z)$ of the block of least level of $x$ that contains $t$.
1. Let $q\geq0$ and $v\in\mathbb{Z}$, let $G$ be the set of the $x\in X$ that have a $q$-block with the start $v$, and let
   $\mathcal{E}_{\{v\}}$ be its exterior $\sigma$-algebra ({prf:ref}`lem-conditional-law-of-a-block`(3)). Under
   $(\mu\otimes\lambda)(\cdot\mid G\times I)$ the decorated tree of the $q$-block $[v,v+h_q)$, its label $\zeta$, and $\mathcal{E}_{\{v\}}$
   are independent, and the first two have the laws $Q_q$ and $\lambda$. Let $j\geq0$ and $t\in\mathbb{Z}$ with $j>q$ or $t\notin[v,v+h_q)$.
   Then there is an $\mathcal{E}_{\{v\}}$-measurable function $k$ with values in $\mathbb{Z}$ on the set of the $x\in G$ for which $t$ lies
   in a $j$-block, such that this $j$-block has the label $T^{k(x)}\zeta$.
1. Let $n\geq1$. Under $(\mu\otimes\lambda)(\cdot\mid A_n\times I)$ the position $p_n$, the shift $F_n$, the label $z_n$, and the decorated
   trees of the $N_n$ children of the $n$-block that contains $0$ are independent. Here $p_n$ is uniformly distributed on $[0,h_n)$, $F_n$
   has the law $\pi_n$, $z_n$ has the law $\lambda$, and the decorated trees have the law $Q_{n-1}$.
1. For $q\geq0$ let $D_q(x,z)=(p_q(x),\mathbf{t}_q(x),z_q(x,z))$ for $x\in A_q$ and $D_q(x,z)=\ast$ for $x\notin A_q$. The $\sigma$-algebras
   $\sigma(D_0)\subseteq\sigma(D_1)\subseteq\cdots$ increase, and their union generates the $\sigma$-algebra of $X\times I$. For every
   measurable map $g$ from $X\times I$ to a finite nonempty set and every $\varepsilon>0$ there are a number $q\geq0$ and a
   $\sigma(D_q)$-measurable map $g'$ to the same set, which is therefore constant on $(X\setminus A_q)\times I$, with
   $(\mu\otimes\lambda)(\{g\neq g'\})<\varepsilon$.
:::

:::{prf:proof}
(1) Let $t,t'\in B$, and put $y=S^tx$. The sites $0$ and $t'-t$ lie in one $n$-block of $y$. So $c^{(t'-t)}(y)=B_n(S^{t'}x)-B_n(S^tx)$ by
{prf:ref}`prop-values-of-the-nested-block-cocycle`, and $c^{(t')}(x)=c^{(t'-t)}(y)+c^{(t)}(x)$ by
{prf:ref}`prop-cocycles-of-one-automorphism`(1). Hence $c^{(t')}(x)-B_n(S^{t'}x)=c^{(t)}(x)-B_n(S^tx)$. For $t=0$ we get the label $z_n$.
The label of $B-1$ at $(Sx,T^{c(x)}z)$, computed with the site $t-1$, is $T^{c^{(t-1)}(Sx)-B_n(S^tx)}T^{c(x)}z$, and
$c^{(t-1)}(Sx)+c(x)=c^{(t)}(x)$.

(2) Let $t$ be a site of the $i$th child of the $n$-block $B$, and put $y=S^tx$. Then $r(y)\leq n-1$ and $B_n(y)=B_{n-1}(y)+b_n(i)$. So the
label $T^{c^{(t)}(x)-B_{n-1}(y)}z$ of the child is the image under $T^{b_n(i)}$ of the label $T^{c^{(t)}(x)-B_n(y)}z$ of $B$. The second
statement follows by induction. For the last one let $j=r(S^tx)$ be the least level of a block that contains $t$. Then $B_j(S^tx)=0$, and
the label of this block is $T^{c^{(t)}(x)}z$, the second coordinate of $K_T^t(x,z)$.

(3) The label of $[v,v+h_q)$ at $(x,z)$ is $\zeta=T^{m(x)}z$ with the measurable function $m(x)=c^{(v)}(x)-B_q(S^vx)$ on $G$. By
{prf:ref}`thm-tonelli` the map $(x,z)\mapsto(x,T^{m(x)}z)$ preserves the measure $\mu(\cdot\mid G)\otimes\lambda$. So under this measure
$\zeta$ is independent of $x$ and has the law $\lambda$. With {prf:ref}`lem-conditional-law-of-a-block`(3) for $V=\{v\}$ this proves the
first statement.

For the second one let $\bar n(x)$ be the least number $n\geq\max\{q,j\}$ such that $v$ and $t$ lie in one $n$-block $C$ of $x$, and let
$\zeta_C$ be the label of $C$. By (2) we have $\zeta=T^a\zeta_C$ and, for the $j$-block that contains $t$, the label $T^{a'}\zeta_C$, where

$$
a=\sum_{l=q+1}^{\bar n(x)}b_l(i_l(S^vx)),\qquad a'=\sum_{l=j+1}^{\bar n(x)}b_l(i_l(S^tx)).
$$

So $k=a'-a$ is as required, and it remains to see that $k$ is $\mathcal{E}_{\{v\}}$-measurable. If $x\in G$, then the $q$-block that
contains $v$ has the start $v$, so $t$ lies in it if and only if $t\in[v,v+h_q)$. Hence $\bar n(x)>q$ in all cases, and $\bar n(x)$ depends
only on entries of $\rho$ at levels $>q$. By {eq}`eq-recursion-for-the-positions`, and since $0\leq u_{l,i}\leq s_l<H_l$ by
{prf:ref}`lem-sizes-of-nested-blocks`(1), the index $i_l$ is determined by $p_l$, $p_{l-1}$, and $F_l$. For the point $S^vx$ with $x\in G$
we have $p_q(S^vx)=0$, and for $l>q$ the numbers $p_l(S^vx)$ and $F_l(S^vx)$ are given by $\rho_l(v)$. So $a$ is
$\mathcal{E}_{\{v\}}$-measurable. For the point $S^tx$ we need the entries $\rho_l(t)$ with $l\geq j$. If $j>q$, they have levels $>q$, and
if $t\notin[v,v+h_q)$, they are entries at a site outside of the block. In both cases they are $\mathcal{E}_{\{v\}}$-measurable, and so is
$a'$.

(4) As in (3), $z_n=T^{-B_n(x)}z$ is independent of $x$ under $\mu(\cdot\mid A_n)\otimes\lambda$ and has the law $\lambda$. So (4) follows
from {prf:ref}`lem-conditional-law-of-a-block`(4).

(5) The set $A_q$ consists of the $x\in A_{q+1}$ for which $p_{q+1}(x)$ lies in an interval $J_{\tau_{q+1}(x)}(i)$ with an address $i$ of
level $q$. Then $p_q$ is $p_{q+1}$ minus the start of $i$, $\mathbf{t}_q$ is the decorated subtree of $\mathbf{t}_{q+1}$ at $i$, and
$z_q=T^{b_{q+1}(i)}z_{q+1}$ by (2). So $D_q$ is a measurable function of $D_{q+1}$, and $\sigma(D_q)\subseteq\sigma(D_{q+1})$. Let
$\mathcal{B}$ be the $\sigma$-algebra that is generated by all $\sigma(D_q)$. Fix $j\geq0$ and $t\in\mathbb{Z}$, and for $q\geq j$ let $E_q$
be the set of the $x\in A_q$ with $p_q(x)+t\in[0,h_q)$, that is, for which $0$ and $t$ lie in one $q$-block. Then $E_q\times
I\in\sigma(D_q)$, and the sets $E_q$ increase to $X$ by {prf:ref}`prop-rooted-codes-of-block-hierarchies`(3). On $E_q\times I$ the entry
$\rho_j(t)$ is a function of $p_q$ and $\tau_q$ by {eq}`eq-records-of-a-tree`, the noise at $t$ is a value of the second component of
$\mathbf{t}_q$, the number $B_q(x)$ is a function of $p_q$ and $\tau_q$, and $z=T^{B_q(x)}z_q$. So $\rho_j(t)$, $\omega(t)$, and $z$ are
$\mathcal{B}$-measurable, and $\mathcal{B}$ is the $\sigma$-algebra of $X\times I$.

Let $g$ be a measurable map to a set $\{1,\dots,m\}$. The union of the $\sigma$-algebras $\sigma(D_q)$ is an algebra of sets that generates
$\mathcal{B}$. By {prf:ref}`thm-approximation-by-generators` there are $q$ and sets $R_1,\dots,R_m\in\sigma(D_q)$ with
$(\mu\otimes\lambda)(\{g=l\}\mathbin{\triangle}R_l)<\varepsilon/m$ for all $l$. Let $g'(y)$ be the least $l$ with $y\in R_l$, and $g'(y)=m$
if there is none. If $y$ lies in none of the sets $\{g=l\}\mathbin{\triangle}R_l$, then $y\in R_l$ only for $l=g(y)$, so $g'(y)=g(y)$. The
map $g'$ is $\sigma(D_q)$-measurable, and $D_q$ is constant on $(X\setminus A_q)\times I$.
:::

(sec-counting-extension-of-nested-blocks)=
## The counting extension

The counting extension of $S$ by $c$ is the map $R(x,l)=(Sx,l+c(x))$ of $X\times\mathbb{Z}$ ({prf:ref}`def-counting-extension`). To see that
it is ergodic, we average along the orbits over the starts of $0$-blocks whose addresses have the same sum of bits.

:::{prf:lemma} Counting extension of the nested-block shift
:label: lem-counting-extension-of-the-nested-block-shift

Let $c$ be the nested-block cocycle over the nested-block shift $S$ on $(X,\mu)$, for given nested-block data.

1. The map $R(x,l)=(Sx,l+c(x))$ of $X\times\mathbb{Z}$ is ergodic for the product of $\mu$ and the counting measure.
1. Let $a,a'\in\{0,\dots,N_1-1\}$ with $b_1(a)=0$ and $b_1(a')=1$, and let $d=(a'-a)H_1+u_{1,a'}-u_{1,a}$. Then $d\neq0$. The set $E$ of the
   $x\in X$ such that $0$ is the start of the child with the index $a$ of a $1$-block has the measure $\gamma_1/h_1>0$, and $c^{(d)}(x)=1$
   for $x\in E$.
:::

:::{prf:proof}
(2) The bits show that $a\neq a'$, and $|u_{1,a'}-u_{1,a}|\leq s_1<H_1$, so $d\neq0$. Let $L$ be the set of the $x\in X$ such that $0$ is
the start of a $0$-block. Then $E=\{x\in L:i_1(x)=a\}$, and by {prf:ref}`lem-conditional-law-of-a-block`(2), with $n=1$,

$$
\mu(E)=\frac{\mu(L)}{N_1}=\frac{\gamma_0}{N_1h_0}=\frac{\theta_1\gamma_1}{N_1h_0}=\frac{\gamma_1}{h_1}.
$$

For $x\in E$ the site $d$ is the start of the child with the index $a'$ of the $1$-block that contains $0$. So $r(x)=r(S^dx)=0$, and
$c^{(d)}(x)=B_1(S^dx)-B_1(x)=b_1(a')-b_1(a)=1$ by {prf:ref}`prop-values-of-the-nested-block-cocycle`.

(1) By {prf:ref}`prop-skew-product-preserves-the-measure`(4) the map $R$ preserves the product measure, and $R^t(x,l)=(S^tx,l+c^{(t)}(x))$
for $t\in\mathbb{Z}$. Let an almost invariant set be given. It is equal almost everywhere to a measurable set $M_0$, and
$M=\bigcap_{t\in\mathbb{Z}}R^t(M_0)$ is a measurable set with $R(M)=M$ that is equal to $M_0$ almost everywhere. We have to show that $M$ is
a null set or conull. For $l\in\mathbb{Z}$ let $g_l(x)=1$ if $(x,l)\in M$ and $g_l(x)=0$ otherwise. Then

$$
g_{l+c^{(t)}(x)}(S^tx)=g_l(x)\qquad(x\in X,\ l,t\in\mathbb{Z}).
$$ (eq-invariance-under-the-counting-extension)

*Averages over starts.* Let $L$ be as above, let $\mu_L=\mu(\cdot\mid L)$, and let $L^1(\mu_L)$ consist of real functions. For an address
$\alpha=(i_n,\dots,i_{j+1})$ let $|\alpha|=b_n(i_n)+\dots+b_{j+1}(i_{j+1})$. For $x\in L$ we have $r(x)=0$ and $B_n(x)=|\alpha_{n,0}(x)|$.
Since each value of $b_j$ is taken $N_j/2$ times, the number of the addresses $\alpha\in\mathcal{A}_{n,0}$ with $|\alpha|=s$ is

$$
\ell_{n,s}=\binom ns\prod_{j=1}^n\frac{N_j}2\qquad(0\leq s\leq n).
$$

Let $n\geq1$. For $x\in L$ let $\mathcal{S}_n(x)$ be the set of the sites $t$ in the $n$-block that contains $0$ which are starts of
$0$-blocks and satisfy $B_n(S^tx)=B_n(x)$. It has $\ell_{n,B_n(x)}$ elements, and $0\in\mathcal{S}_n(x)$. For a function $f$ on $L$ let

$$
\Pi_nf(x)=\frac1{\ell_{n,B_n(x)}}\sum_{t\in\mathcal{S}_n(x)}f(S^tx)\qquad(x\in L).
$$

Let $f\geq0$ be measurable, and extend $f$ by $0$ to $X$. Let $\eta_t(x)=1/\ell_{n,B_n(x)}$ if $x\in L$ and $t\in\mathcal{S}_n(x)$, and
$\eta_t(x)=0$ otherwise. If $x\in L$ and $t\in\mathcal{S}_n(x)$, then $S^tx\in L$, $-t\in\mathcal{S}_n(S^tx)$, and $B_n(S^tx)=B_n(x)$, and
conversely. So $\eta_t(x)=\eta_{-t}(S^tx)$ for all $x\in X$ and $t\in\mathbb{Z}$, and since $S$ preserves $\mu$,

$$
\begin{aligned}
\int_L\Pi_nf\,d\mu&=\sum_{t\in\mathbb{Z}}\int_X\eta_{-t}(S^tx)f(S^tx)\,d\mu(x)\\
&=\sum_{t\in\mathbb{Z}}\int_X\eta_{-t}(x)f(x)\,d\mu(x)=\int_Lf\,d\mu .
\end{aligned}
$$

In particular $\Pi_nf$ is well defined almost everywhere for $f\in L^1(\mu_L)$, and $\Pi_n$ is a linear map of $L^1(\mu_L)$ into itself with
$\|\Pi_nf\|_1\leq\|f\|_1$. For $x\in L$ and $t\in\mathcal{S}_n(x)$ we have $c^{(t)}(x)=B_n(S^tx)-B_n(x)=0$ by
{prf:ref}`prop-values-of-the-nested-block-cocycle`, so {eq}`eq-invariance-under-the-counting-extension` gives

$$
\Pi_ng_l=g_l\quad\text{on }L\qquad(l\in\mathbb{Z},\ n\geq1).
$$ (eq-averages-of-invariant-functions)

*Convergence of the averages.* We show that

$$
\lim_{n\to\infty}\Big\|\Pi_nf-\int f\,d\mu_L\Big\|_{L^1(\mu_L)}=0\qquad(f\in L^1(\mu_L)).
$$ (eq-convergence-of-the-averages)

The simple functions are dense in $L^1(\mu_L)$. By {prf:ref}`prop-labels-of-nested-blocks`(5), applied with a one-point space $I$, every
measurable subset of $X$ can be approximated in measure by sets that are measurable for $x\mapsto D_q(x)$ for some $q$. Since the maps
$\Pi_n$ do not increase the norm, we may therefore assume that $f$ is a function of $p_q$ and $\mathbf{t}_q$ on $L$, for a fixed $q$, and
that $|f|\leq1$. On $L$ we have $p_q=\sigma_{\tau_q}(\alpha_{q,0})$, so we can write $f(x)=\psi(\alpha_{q,0}(x),\mathbf{t}_q(x))$ with a
measurable function $\psi$ and $|\psi|\leq1$.

Let $n>q$. Every $\alpha\in\mathcal{A}_{n,0}$ is $\alpha=\beta\beta'$ with $\beta\in\mathcal{A}_{n,q}$ and $\beta'\in\mathcal{A}_{q,0}$. If
$t$ is the start of the $0$-block with this address in the $n$-block that contains $0$, then the $q$-block of $S^tx$ that contains $0$ has
the address $\beta$, its decorated tree is the decorated subtree $\mathbf{t}_{n,\beta}(x)$ of $\mathbf{t}_n(x)$ at $\beta$, and
$\alpha_{q,0}(S^tx)=\beta'$. So $\Pi_nf(x)=Z_s(x)$ for $x\in L$ and $s=B_n(x)$, where

$$
Z_s=\sum_{\beta\in\mathcal{A}_{n,q}}Y_{s,\beta},\qquad
Y_{s,\beta}=\frac1{\ell_{n,s}}\sum_{\substack{\beta'\in\mathcal{A}_{q,0}\\|\beta'|=s-|\beta|}}\psi(\beta',\mathbf{t}_{n,\beta}).
$$

By {prf:ref}`lem-conditional-law-of-a-block`(2) the address $\alpha_{n,0}$, and with it $B_n$, is independent of $\mathbf{t}_n$ under
$\mu_L$, and $\mathbf{t}_n$ has the law $Q_n$. By {prf:ref}`lem-places-in-a-nested-block-tree`(3) the decorated subtrees
$\mathbf{t}_{n,\beta}$ with $\beta\in\mathcal{A}_{n,q}$ are independent with the law $Q_q$. So for every $s$ the variables $Y_{s,\beta}$ are
independent, and they are independent of $B_n$. We have $|Y_{s,\beta}|\leq m_\beta/\ell_{n,s}$, where $m_\beta$ is the number of terms of
the sum. Here $m_\beta\leq M_q$ for $M_q=N_1\cdots N_q$, the number of elements of $\mathcal{A}_{q,0}$, and $\sum_\beta m_\beta=\ell_{n,s}$.
By {prf:ref}`thm-variance-of-sums`(2)

$$
\operatorname{Var}(Z_s)\leq\sum_\beta\frac{m_\beta^2}{\ell_{n,s}^2}\leq\frac{M_q}{\ell_{n,s}}\leq M_q\prod_{j=1}^n\frac2{N_j}
=2^q\prod_{j=q+1}^n\frac2{N_j} .
$$ (eq-variance-of-the-averages)

The right side does not depend on $s$ and tends to $0$ for $n\to\infty$, since $N_j\geq100e_j^{-3}>4$.

Now consider the expectation of $Z_s$. Let $\Psi(\beta')=\int\psi(\beta',\cdot)\,dQ_q$. The number of the $\beta\in\mathcal{A}_{n,q}$ with
$|\beta|=u$ is $\binom{n-q}u\prod_{j=q+1}^n(N_j/2)$, which is $0$ unless $0\leq u\leq n-q$. So

$$
\mathbb{E}(Z_s)=\frac1{M_q}\sum_{\beta'\in\mathcal{A}_{q,0}}2^q\,\varpi_n(s,|\beta'|)\,\Psi(\beta'),\qquad
\varpi_n(s,k)=\binom{n-q}{s-k}\Big/\binom ns .
$$

By {prf:ref}`lem-conditional-law-of-a-block`(2) with $q$ in place of $n$ we have $\int f\,d\mu_L=M_q^{-1}\sum_{\beta'}\Psi(\beta')$. Hence

$$
\Big|\mathbb{E}(Z_s)-\int f\,d\mu_L\Big|\leq\max_{0\leq k\leq q}|2^q\varpi_n(s,k)-1|\leq2^q .
$$ (eq-mean-of-the-averages)

The second inequality holds because $0\leq\varpi_n(s,k)\leq1$, which follows from $\binom ns=\sum_{l=0}^q\binom ql\binom{n-q}{s-l}$. For
$0\leq k\leq q$ we have

$$
\varpi_n(s,k)=\frac{s(s-1)\cdots(s-k+1)\cdot(n-s)(n-s-1)\cdots(n-s-q+k+1)}{n(n-1)\cdots(n-q+1)} .
$$

If $|s/n-1/2|\leq\delta$, then each of the $q$ factors of the numerator, divided by $n$, lies between $1/2-\delta-q/n$ and $1/2+\delta$, and
each of the $q$ factors of the denominator, divided by $n$, lies between $1-q/n$ and $1$. So for every $\varepsilon>0$ there are $\delta>0$
and $n_0$ such that the maximum in {eq}`eq-mean-of-the-averages` is at most $\varepsilon$ for all $n\geq n_0$ and all $s$ with
$|s/n-1/2|\leq\delta$. Under $\mu_L$ the number $B_n$ is the sum of the $n$ independent variables $b_j(i_j)$, each of which has the values
$0$ and $1$ with the probability $1/2$. Its expectation is $n/2$ and its variance is $n/4$, so $\mu_L(|B_n/n-1/2|>\delta)\leq1/(4n\delta^2)$
by {prf:ref}`thm-chebyshev-inequality`. Since $B_n$ is independent of the variables $Z_s$, we obtain

$$
\begin{aligned}
\Big\|\Pi_nf-\int f\,d\mu_L\Big\|_{L^1(\mu_L)}
&\leq\sum_{s=0}^n\mu_L(B_n=s)\Big(\operatorname{Var}(Z_s)^{1/2}+\Big|\mathbb{E}(Z_s)-\int f\,d\mu_L\Big|\Big)\\
&\leq\Big(2^q\prod_{j=q+1}^n\frac2{N_j}\Big)^{1/2}+\varepsilon+\frac{2^q}{4n\delta^2}\qquad(n\geq n_0),
\end{aligned}
$$

where we used $\mathbb{E}|Z_s-\mathbb{E}(Z_s)|\leq\operatorname{Var}(Z_s)^{1/2}$. This proves {eq}`eq-convergence-of-the-averages`.

*Conclusion.* By {eq}`eq-averages-of-invariant-functions` and {eq}`eq-convergence-of-the-averages` there are constants $g_l^*$ with
$g_l=g_l^*$ almost everywhere on $L$, for every $l\in\mathbb{Z}$. Let $d$ and $E$ be as in (2). For $x\in E$ we have $x\in L$, $S^dx\in L$,
and $g_{l+1}(S^dx)=g_l(x)$ by {eq}`eq-invariance-under-the-counting-extension`. Since $\mu(E)>0$, this gives $g_{l+1}^*=g_l^*$. So all
$g_l^*$ are equal to one number $g^*\in\{0,1\}$. Let $L_0$ be the null set of the $x\in L$ with $g_l(x)\neq g^*$ for some $l$. Every $x\in
X$ lies in a set $A_n$ with $n\geq0$, and the $n$-block that contains $0$ contains the start $t$ of a $0$-block, so $S^tx\in L$. If
$x\notin\bigcup_{t\in\mathbb{Z}}S^{-t}(L_0)$, then $g_l(x)=g_{l+c^{(t)}(x)}(S^tx)=g^*$ for every $l$. So $M$ is a null set if $g^*=0$, and
conull if $g^*=1$.
:::

(sec-kolmogorov-property-of-nested-blocks)=
## The Kolmogorov property

The random shift of an $n$-block moves all that lies in the block, and it is not visible from outside of the block. If the shifts $j$ and
$j+1$ both have positive probability, then a part of the randomness can be used to compare the block with its translate by one site.

:::{prf:lemma} Comparison of adjacent shifts
:label: lem-comparison-of-adjacent-shifts

Let nested-block data with the shift laws $\pi_n$ be given, let $K=K_T$ be the nested-block skew product of an automorphism $T$ of a
standard probability space $(I,\lambda)$, and let $m=\mu\otimes\lambda$. For $n\geq1$ let $d_n(j)=\min\{\pi_n(j),\pi_n(j+1)\}$ for $0\leq
j<n$, let $d_n(-1)=d_n(n)=0$, and let $a_n=\sum_{j=0}^{n-1}d_n(j)$. Let $W_n^-$ and $W_n^+$ be the functions on $X\times I$ with

$$
W_n^-(x,z)=\frac{d_n(F_n(x))}{\pi_n(F_n(x))},\qquad W_n^+(x,z)=\frac{d_n(F_n(x)-1)}{\pi_n(F_n(x))}
$$

if $x\in A_n$ and $\pi_n(F_n(x))>0$, and with the value $0$ at all other points. For $t\in\mathbb{Z}$ let $z^{(t)}$ be the second coordinate
of $K^t(x,z)$, as a function of $(x,z)$ with $x=(\rho,\omega)$.

1. Let $n>q\geq0$ and $p\geq0$ be integers. Let $f\colon X\times I\to[-1,1]$ be measurable for the $\sigma$-algebra $\mathcal{F}_{p,q}$ that
   is generated by the functions $\rho_j(t)$, $\omega(t)$, and $z^{(t)}$ with $|t|\leq p$ and $0\leq j\leq q$. Let $G\colon X\times
   I\to[-1,1]$ be measurable for the $\sigma$-algebra $\mathcal{G}_n$ that is generated by the functions $\rho_j(t)$, $\omega(t)$, and
   $z^{(t)}$ with $t\geq h_n$ and $j\geq0$. Then

   $$
     \Big|\int W_n^-\,G\,f\,dm-\int W_n^+\,G\,(f\circ K)\,dm\Big|\leq\frac{2(2p+1)}{h_n} .
   $$ (eq-comparison-of-adjacent-shifts)
1. We have $0\leq W_n^\pm\leq1$ and $0\leq a_n\leq1$. For each of the two signs the functions $V_n=W_n^\pm-a_n1_{A_n\times I}$ with $n\geq1$
   satisfy $\int V_n^2\,dm\leq a_n$ and $\int V_{n'}V_n\,dm=0$ for $n'\neq n$.
:::

:::{prf:proof}
(1) For $v\in(-h_n,0]$ let $G_v$ be the set of the $x\in X$ that have an $n$-block with the start $v$. These sets are disjoint, their union
is $A_n$, and $\mu(G_v)=\gamma_n/h_n\leq1/h_n$ by {prf:ref}`lem-conditional-law-of-a-block`(3). The integrands vanish outside $A_n\times I$
and have absolute values at most $1$. We show that, for all $v$ with

$$
v\leq-p\qquad\text{and}\qquad v+h_n\geq p+2,
$$ (eq-good-starts)

the integrals of the two integrands over $G_v\times I$ are equal. There are at most $p+(p+1)=2p+1$ other numbers $v\in(-h_n,0]$, so this
proves {eq}`eq-comparison-of-adjacent-shifts`.

Fix $v$ with {eq}`eq-good-starts`. On $G_v\times I$ let $(\tau,w)$ be the decorated tree of the block $B=[v,v+h_n)$, let
$F=\tau(\emptyset)=F_n$ be the root shift, let $\bar\tau=(\tau_i)_{0\leq i<N_n}$ be the family of the subtrees at the addresses of level
$n-1$, and let $\zeta$ be the label of $B$. By {prf:ref}`prop-labels-of-nested-blocks`(3) and
{prf:ref}`lem-places-in-a-nested-block-tree`(3), under $m(\cdot\mid G_v\times I)$ the variables $F$, $\bar\tau$, $w$, and $\zeta$ and the
exterior $\sigma$-algebra $\mathcal{E}_{\{v\}}$ are independent, $F$ has the law $\pi_n$, and $w$ has the law $\nu^{[0,h_n)}$.

The function $G$ is, on $G_v\times I$, measurable for the $\sigma$-algebra that is generated by $\mathcal{E}_{\{v\}}$ and $\zeta$. Indeed,
let $t\geq h_n$. Then $t\notin B$, because $v\leq0$. So the functions $\rho_j(t)$ and $\omega(t)$ are $\mathcal{E}_{\{v\}}$-measurable, and
so is the least level $j$ of a block that contains $t$. By {prf:ref}`prop-labels-of-nested-blocks`(2) the point $z^{(t)}$ is the label of
this block. For each value of $j$ it is equal to $T^k\zeta$ with an $\mathcal{E}_{\{v\}}$-measurable function $k$, by part (3) of that
proposition.

Next consider $f$ and $f\circ K$. By {prf:ref}`thm-doob-dynkin-lemma`(2) there is a measurable function $\hat f$ with values in $[-1,1]$
such that $f$ is the composition of $\hat f$ with the family of the functions $\rho_j(t)$, $\omega(t)$, $z^{(t)}$ for $|t|\leq p$ and $0\leq
j\leq q$. Since these functions, at the point $K(x,z)$, have the values that $\rho_j(t+1)$, $\omega(t+1)$, and $z^{(t+1)}$ have at the point
$(x,z)$, the function $f\circ K$ is the composition of $\hat f$ with the family of the functions $\rho_j(t+1)$, $\omega(t+1)$, $z^{(t+1)}$.
By {eq}`eq-good-starts` we have $t\in B$ and $t+1\in B$ for $|t|\leq p$. On $G_v\times I$ the values of these functions at a site $t\in B$
are given by $\tau$, $w$, and $\zeta$: the entries $\rho_j(t)$ with $j\leq q$ by {eq}`eq-records-of-a-tree`, the noise by
$\omega(t)=w(t-v)$, and $z^{(t)}$ as the label of the block of least level that contains $t$. This block is contained in $B$, and by
{prf:ref}`prop-labels-of-nested-blocks`(2) its label is $T^k\zeta$, where $k$ is the sum of the bits of its address in $B$. We insert these
expressions, which make sense for all $n$-trees $\tau$, all $w\in\Omega^{[0,h_n)}$, and all $\zeta\in I$, into $\hat f$, for the sites $t$
and for the sites $t+1$ with $|t|\leq p$. This gives measurable functions $\phi$ and $\psi$ with values in $[-1,1]$ such that on $G_v\times
I$

$$
f=\phi(F,\bar\tau,w,\zeta)\qquad\text{and}\qquad f\circ K=\psi(F,\bar\tau,w,\zeta).
$$

For $w\in\Omega^{[0,h_n)}$ let $w^+(s)=w(s-1)$ for $1\leq s<h_n$ and $w^+(0)=w(h_n-1)$. We claim that

$$
\phi(j,\bar\tau,w,\zeta)=\psi(j+1,\bar\tau,w^+,\zeta)\qquad(0\leq j<n).
$$ (eq-effect-of-an-adjacent-shift)

Let $\tau$ and $\tau'$ be the $n$-trees with the root shifts $j$ and $j+1$ and with the same family $\bar\tau$ of subtrees. By
{eq}`eq-starts-of-addresses` we have $\sigma_{\tau'}(\alpha)=\sigma_\tau(\alpha)+1$ for every address $\alpha$ of a level $<n$. So an
interval $J_\tau(\alpha)$ with such an address contains $t-v$ if and only if $J_{\tau'}(\alpha)$ contains $t+1-v$. Hence for $|t|\leq p$ the
entries of the levels $\leq q$ at the site $t$ that are given by $\tau$ are equal to those at the site $t+1$ that are given by $\tau'$. The
blocks of least level that contain $t$ and $t+1$, respectively, have the same address, which is $\emptyset$ if $t$ lies in no smaller block.
So their labels are equal. Finally $w^+(t+1-v)=w(t-v)$, since $1\leq t+1-v<h_n$. This proves {eq}`eq-effect-of-an-adjacent-shift`.

Let $\mathbb{E}_v$ be the expectation for $m(\cdot\mid G_v\times I)$, and for $0\leq j\leq n$ let

$$
I_j^-=\mathbb{E}_v\big(G\,\phi(j,\bar\tau,w,\zeta)\big),\qquad I_j^+=\mathbb{E}_v\big(G\,\psi(j,\bar\tau,w,\zeta)\big).
$$

Since $F$ is independent of $\bar\tau$, $w$, $\zeta$, and $G$, the integrals of $W_n^-Gf$ and of $W_n^+G(f\circ K)$ over $G_v\times I$ are

$$
\mu(G_v)\sum_{j=0}^{n-1}d_n(j)\,I_j^-\quad\text{and}\quad\mu(G_v)\sum_{j=1}^{n}d_n(j-1)\,I_j^+=\mu(G_v)\sum_{j=0}^{n-1}d_n(j)\,I_{j+1}^+ ,
$$

because $d_n(j)=0$ and $d_n(j-1)=0$ if $\pi_n(j)=0$. The map $w\mapsto w^+$ permutes the coordinates cyclically, so it preserves
$\nu^{[0,h_n)}$, and $w$ is independent of $\bar\tau$, $\zeta$, and $G$. So $I_{j+1}^+=\mathbb{E}_v(G\,\psi(j+1,\bar\tau,w^+,\zeta))=I_j^-$
by {eq}`eq-effect-of-an-adjacent-shift`. This proves (1).

(2) We have $0\leq d_n(j)\leq\pi_n(j)$ and $0\leq d_n(j)\leq\pi_n(j+1)$, so $0\leq W_n^\pm\leq1$ and $a_n\leq1$. Under $m(\cdot\mid
A_n\times I)$ the shift $F_n$ has the law $\pi_n$, so the expectation of $W_n^-$ is $\sum_{j=0}^{n}d_n(j)=a_n$, and that of $W_n^+$ is
$\sum_{j=0}^nd_n(j-1)=a_n$. Hence

$$
\int V_n^2\,dm=\gamma_n\Big(\int(W_n^\pm)^2\,dm(\cdot\mid A_n\times I)-a_n^2\Big)\leq\int W_n^\pm\,dm(\cdot\mid A_n\times I)=a_n .
$$

Let $n'<n$. The function $V_{n'}V_n$ vanishes outside $A_{n'}\times I$, and $A_{n'}\subseteq A_n$. Under $\mu(\cdot\mid A_{n'})$ the shifts
$F_{n'}$ and $F_n$ are independent and have the laws $\pi_{n'}$ and $\pi_n$, by {prf:ref}`prop-law-of-the-nested-block-shift`(1). On
$A_{n'}\times I$ the functions $V_{n'}$ and $V_n$ are functions of $F_{n'}$ and of $F_n$ with the expectations $0$. So $\int
V_{n'}V_n\,dm=0$.
:::

:::{prf:theorem} Kolmogorov property of nested-block skew products
:label: thm-nested-block-skew-products-are-kolmogorov

Let nested-block data with the shift laws $\pi_n$ be given, and let $K_T$ be the nested-block skew product of an automorphism $T$ of a
standard probability space $(I,\lambda)$.

1. The map $K_T$ is ergodic if and only if $T$ is.
1. Let $a_n=\sum_{j=0}^{n-1}\min\{\pi_n(j),\pi_n(j+1)\}$, and suppose that $\sum_{n\geq1}a_n=\infty$. This is so for the uniform shift laws,
   for which $a_n=n/(n+1)$. Then $K_T$ is a K-automorphism if and only if $T$ is ergodic.
:::

:::{prf:proof}
(1) This follows from {prf:ref}`lem-counting-extension-of-the-nested-block-shift`(1) and
{prf:ref}`thm-ergodicity-from-the-counting-extension`(3).

(2) A K-automorphism is ergodic by {prf:ref}`thm-kolmogorov-automorphisms-are-mixing`. So if $K_T$ is a K-automorphism, then $T$ is ergodic
by (1).

Conversely let $T$ be ergodic. Then $K=K_T$ is ergodic by (1). We use the notation of {prf:ref}`lem-comparison-of-adjacent-shifts`, with
$m=\mu\otimes\lambda$, and the observable

$$
Y\colon X\times I\to\prod_{j\geq0}\mathcal{R}_j\times\Omega\times I,\qquad Y(x,z)=\big((\rho_j(0))_{j\geq0},\omega(0),z\big),
$$

where $x=(\rho,\omega)$. Then $Y\circ K^t=((\rho_j(t))_{j\geq0},\omega(t),z^{(t)})$. So the maps $Y\circ K^t$ with $t\in\mathbb{Z}$ generate
the $\sigma$-algebra of $X\times I$. Let $E$ be a set that belongs, for every $n$, to the $\sigma$-algebra generated by the maps $Y\circ
K^t$ with $t\geq n$. By {prf:ref}`prop-kolmogorov-automorphisms-and-observables`(1) it suffices to show that $m(E)$ is $0$ or $1$.

Let $G=1_E$. This function is measurable for the $\sigma$-algebra $\mathcal{G}_n$ of {prf:ref}`lem-comparison-of-adjacent-shifts`(1), for
every $n$. Let $p,q\geq0$, and let $f$ be a function on $X\times I$ with values in $[-1,1]$ that is measurable for the $\sigma$-algebra
$\mathcal{F}_{p,q}$ of the same lemma. For $N>q$ let

$$
\Lambda_N=\sum_{q<n\leq N}a_n,\qquad U_N^\pm=\frac1{\Lambda_N}\sum_{q<n\leq N}W_n^\pm ,
$$

where $N$ is so large that $\Lambda_N>0$. By assumption $\Lambda_N\to\infty$. By {prf:ref}`lem-comparison-of-adjacent-shifts`(2), and since
$m(A_n\times I)=\gamma_n$, the norms in $L^2(m)$ satisfy

$$
\begin{aligned}
\|U_N^\pm-1\|_2&\leq\frac1{\Lambda_N}\Big\|\sum_{q<n\leq N}V_n\Big\|_2+\frac1{\Lambda_N}\sum_{q<n\leq N}a_n\|1_{A_n\times I}-1\|_2\\
&\leq\frac1{\Lambda_N^{1/2}}+\frac1{\Lambda_N}\sum_{n\geq1}(1-\gamma_n)^{1/2} .
\end{aligned}
$$

The last sum is finite by {prf:ref}`lem-sizes-of-nested-blocks`(2). So $U_N^\pm\to1$ in $L^2(m)$ for $N\to\infty$. We add the inequalities
{eq}`eq-comparison-of-adjacent-shifts` for $q<n\leq N$ and divide by $\Lambda_N$. This gives

$$
\Big|\int U_N^-\,G\,f\,dm-\int U_N^+\,G\,(f\circ K)\,dm\Big|\leq\frac{2(2p+1)}{\Lambda_N}\sum_{n\geq1}\frac1{h_n}.
$$

The sum is finite by {prf:ref}`lem-sizes-of-nested-blocks`(1). For $N\to\infty$ we obtain $\int Gf\,dm=\int G\,(f\circ K)\,dm$.

For a set $D\in\mathcal{F}_{p,q}$ and $f=1_D$ this says that $m(E\cap D)=m(E\cap K^{-1}(D))=m(K(E)\cap D)$. The $\sigma$-algebras
$\mathcal{F}_{p,q}$ increase with $p$ and $q$, so their union is an algebra of sets, and it generates the $\sigma$-algebra of $X\times I$.
By {prf:ref}`thm-uniqueness-of-measures` the finite measures $D\mapsto m(E\cap D)$ and $D\mapsto m(K(E)\cap D)$, which have the same total
mass $m(E)$, are equal. With $D=E$ and with $D=K(E)$ we see that $K(E)=E$ almost everywhere. So $E$ is almost invariant, and $m(E)$ is $0$
or $1$ because $K$ is ergodic.
:::

For a space $I$ that consists of one point the theorem says that the nested-block shift $S$ itself is a K-automorphism if
$\sum_na_n=\infty$.

(sec-entropy-of-nested-blocks)=
## Entropy

:::{prf:proposition} Entropy of nested-block skew products
:label: prop-entropy-of-nested-block-skew-products

For shift laws $\pi_n$ let $H(\pi_n)=\sum_{j=0}^n\varphi(\pi_n(j))$, where $\varphi(t)=-t\log t$ and $\varphi(0)=0$. For given nested-block
data let

$$
b_0=\sum_{n\geq1}\frac{\gamma_n}{h_n}H(\pi_n) .
$$

1. We have $H(\pi_n)\leq\log(n+1)$, with equality for the uniform law, and $0\leq b_0\leq2/h_0$.
1. Let $h_\nu\in[0,\infty]$ be the entropy of the two-sided Bernoulli shift with the base $(\Omega,\nu)$. For every automorphism $T$ of a
   standard probability space $(I,\lambda)$ the nested-block skew product $K_T$ has the entropy

   $$
     h_{\mu\otimes\lambda}(K_T)=b_0+h_\nu .
   $$

   In particular it does not depend on $T$, and it is equal to the entropy $h_\mu(S)$ of the nested-block shift.
1. Let shift laws $\pi_n$ and a number $a\in(0,\infty]$ be given. For every system of nested-block parameters with $h_0>2/a$, where
   $2/\infty=0$, there is a noise space such that, for all balanced bits, the nested-block skew product $K_T$ of every automorphism $T$ of a
   standard probability space has the entropy $a$. Such systems exist by {prf:ref}`lem-nested-block-parameters-exist`.
:::

:::{prf:proof}
(1) The first statement is {prf:ref}`thm-largest-entropy-of-a-partition`, and the uniform law has the entropy $\log(n+1)$. Since
$\log(n+1)\leq n$ and $h_n\geq2^nh_0$ by {prf:ref}`lem-sizes-of-nested-blocks`(1), we get $b_0\leq\sum_{n\geq1}n2^{-n}/h_0=2/h_0$.

(2) The cocycle $c$ at the point $(\rho,\omega)$ depends only on $\rho$. So the map $((\rho,\omega),z)\mapsto((\rho,z),\omega)$ is an
isomorphism from $K_T$ to the product of the nested-block skew product for the same data with a one-point noise space and of the Bernoulli
shift with the base $(\Omega,\nu)$. By {prf:ref}`thm-measure-entropy-of-products` and
{prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant` it suffices to show that $K_T$ has the entropy $b_0$ if $\Omega$ consists of one
point. This is assumed from now on, so decorated trees are trees. The last statement of (2) is the case of a one-point space $I$. Let
$K=K_T$ and $m=\mu\otimes\lambda$.

*Partitions.* For $q\geq0$ and a finite partition $\mathcal{P}$ of $I$, regarded as a map on $I$, let $\xi_{q,\mathcal{P}}$ be the finite
partition of $X\times I$ that is given by the map

$$
(x,z)\mapsto\big(\rho_0(0),\dots,\rho_q(0),\mathcal{P}_0^*(x,z),\dots,\mathcal{P}_q^*(x,z)\big),
$$

where $\mathcal{P}_j^*(x,z)=\mathcal{P}(z_j(x,z))$ is given by the label of the $j$-block that contains $0$ if $x\in A_j$, and
$\mathcal{P}_j^*(x,z)=\ast$ if $x\notin A_j$. By {prf:ref}`cor-standard-borel-real` there are finite partitions
$\mathcal{P}_0\leq\mathcal{P}_1\leq\cdots$ of $I$ whose atoms generate the $\sigma$-algebra of $I$. Let $\xi_q=\xi_{q,\mathcal{P}_q}$, and
let $\eta_q$ be the join of the partitions $K^{-t}\xi_q$ with $|t|\leq q$. Then $\eta_0\leq\eta_1\leq\cdots$. The $\sigma$-algebra
$\mathcal{B}$ that is generated by all these partitions is the $\sigma$-algebra of $X\times I$. Indeed, the functions $\rho_j(t)$ are
$\mathcal{B}$-measurable. For every $j$ the functions $\mathcal{P}_q(z_j)$ on $A_j\times I$ with $q\geq j$ are $\mathcal{B}$-measurable, so
$z_j$ is a $\mathcal{B}$-measurable map on $A_j\times I$. Since $z=T^{B_j(x)}z_j$ on $A_j\times I$, since $B_j$ is a function of $\rho$, and
since the sets $A_j$ increase to $X$, also $z$ is $\mathcal{B}$-measurable. We have $K^{-q}\eta_q=(\xi_q)^K_{2q+1}$ in the notation of
{prf:ref}`def-entropy-with-respect-to-a-partition`. So $h_m(K,\eta_q)=h_m(K,\xi_q)$ by
{prf:ref}`prop-rules-for-the-entropy-of-a-partition`(4) and (5), and {prf:ref}`cor-entropy-along-increasing-partitions` gives

$$
h_m(K)=\lim_{q\to\infty}h_m(K,\xi_q).
$$ (eq-entropy-by-records-and-labels)

*The entropy of one block.* By {prf:ref}`def-nested-block-tree`(4) and {prf:ref}`cor-entropy-of-independent-partitions` a random $n$-tree
with the law $P_n$ has the entropy

$$
H(P_n)=\sum_{\tau\in\mathcal{T}_n}\varphi(P_n(\{\tau\}))=\sum_{j=1}^nN_{j+1}\cdots N_n\,H(\pi_j).
$$

By {prf:ref}`lem-sizes-of-nested-blocks`(2) we have $N_{j+1}\cdots N_n/h_n=\theta_{j+1}\cdots\theta_n/h_j$ and
$\gamma_n\theta_{j+1}\cdots\theta_n=\gamma_j$. So

$$
\frac{\gamma_nH(P_n)}{h_n}=\sum_{j=1}^n\frac{\gamma_j}{h_j}H(\pi_j),\qquad\text{and}\qquad
\lim_{n\to\infty}\frac{\gamma_nH(P_n)}{h_n}=\lim_{n\to\infty}\frac{H(P_n)}{h_n}=b_0 .
$$ (eq-entropy-of-one-block)

Let $n\geq1$, and let $R\subseteq\mathbb{Z}$ be a finite set of sites. For $x\in X$ let $\chi_R(x)$ be the set of the starts of $n$-blocks
of $x$ that lie in $R$. Let $V\subseteq R$ be a nonempty set with $\mu(\chi_R=V)>0$. The event $\{\chi_R=V\}$ is contained in the set $G_V$
of {prf:ref}`lem-conditional-law-of-a-block`(3), for $q=n$, since the $n$-blocks of a point are disjoint, and it belongs to the exterior
$\sigma$-algebra $\mathcal{E}_V$. Indeed, for $x\in G_V$ a site $v'\in R\setminus V$ is the start of an $n$-block if and only if
$[v',v'+h_n)$ is disjoint from all blocks $[v,v+h_n)$ with $v\in V$ and the entries $\rho_n(t)$ with $t\in[v',v'+h_n)$ are those of a block.
So {prf:ref}`lem-conditional-law-of-a-block`(3) shows: under $\mu(\cdot\mid\chi_R=V)$ the trees of the $n$-blocks with the starts $v\in V$
are independent with the law $P_n$. We call this the independence of the trees.

*Lower bound.* Let $\mathcal{P}$ be the partition of $I$ into one atom, let $n\geq1$, let $\xi=\xi_{n,\mathcal{P}}$, and let $M\geq h_n$.
Let $R=[0,M-h_n+1)$, so that the $n$-blocks with starts in $R$ are the $n$-blocks that are contained in $[0,M)$. The partition $\xi^K_M$ is
given by the entries $\rho_j(t)$ with $j\leq n$ and $0\leq t<M$. They determine $\chi_R$ and, by {eq}`eq-records-of-a-tree`, the family
$\Theta$ of the trees of the blocks with starts in $\chi_R$. So by {prf:ref}`cor-entropy-of-refinements`,
{prf:ref}`thm-chain-rule-for-entropy`, {prf:ref}`thm-conditional-entropy-given-a-partition`, the independence of the trees, and
{prf:ref}`cor-entropy-of-independent-partitions`

$$
\begin{aligned}
H_m(\xi^K_M)&\geq H_\mu(\Theta\mid\chi_R)=\sum_V\mu(\chi_R=V)\,\#V\,H(P_n)\\
&=H(P_n)\sum_{v\in R}\mu(v\in\chi_R)=H(P_n)(M-h_n+1)\frac{\gamma_n}{h_n} .
\end{aligned}
$$

We divide by $M$ and let $M\to\infty$. By {prf:ref}`thm-entropy-of-a-partition-as-a-limit`, $h_m(K)\geq h_m(K,\xi)\geq\gamma_nH(P_n)/h_n$.
For $n\to\infty$ we get $h_m(K)\geq b_0$ by {eq}`eq-entropy-of-one-block`.

*Upper bound.* Let $q\geq0$, let $\mathcal{P}$ be a finite partition of $I$ with $g$ atoms, and let $\xi=\xi_{q,\mathcal{P}}$. Let $n>q$ and
$M\geq1$, and let $R=[-h_n+1,M)$, so that the $n$-blocks with starts in $R$ are those that meet $[0,M)$. For a block with the start
$v\in\chi_R(x)$ let $\tau^v$ be its tree and $\zeta^v$ its label at $(x,z)$. The partition $\xi^K_M$, given by the maps $\xi\circ K^t$ with
$0\leq t<M$, is refined by the join of $\chi_R$ with the partition $\Theta$ that is given by the trees $\tau^v$ and by the points
$\mathcal{P}(T^k\zeta^v)$ with $0\leq k\leq n$ and $v\in\chi_R$. Indeed, let $0\leq t<M$. If $t$ lies in no $n$-block, then it lies in no
$j$-block with $j\leq q$, and all entries of $\xi\circ K^t$ are blank. If $t$ lies in the $n$-block with the start $v$, then for $j\leq q$
the entry $\rho_j(t)$ is given by $\tau^v$, and if $t$ lies in a $j$-block, then the label of this block is $T^k\zeta^v$, where $k$ is the
sum of the $n-j$ bits of its address, by {prf:ref}`prop-labels-of-nested-blocks`(2); by part (1) of that proposition this label is the value
of $z_j$ at $K^t(x,z)$.

For $v\in R$ the event $v\in\chi_R$ has the probability $\delta_n=\gamma_n/h_n$, and $\chi_R$ is given by the $M+h_n-1$ indicator functions
of these events. So $H_\mu(\chi_R)\leq(M+h_n)(\varphi(\delta_n)+\varphi(1-\delta_n))$ by {prf:ref}`cor-subadditivity-of-entropy`. The starts
in $\chi_R$ have distances at least $h_n$, so there are at most $M/h_n+2$ of them. By the independence of the trees,
{prf:ref}`cor-subadditivity-of-entropy`, and {prf:ref}`thm-largest-entropy-of-a-partition`, the entropy of $\Theta$ under
$m(\cdot\mid\{\chi_R=V\}\times I)$ is at most $\#V\,(H(P_n)+(n+1)\log g)$. Hence

$$
\begin{aligned}
H_m(\xi^K_M)&\leq H_m(\chi_R)+H_m(\Theta\mid\chi_R)\\
&\leq(M+h_n)\big(\varphi(\delta_n)+\varphi(1-\delta_n)\big)+\Big(\frac M{h_n}+2\Big)\big(H(P_n)+(n+1)\log g\big).
\end{aligned}
$$

We divide by $M$ and let $M\to\infty$:

$$
h_m(K,\xi)\leq\varphi(\delta_n)+\varphi(1-\delta_n)+\frac{H(P_n)}{h_n}+\frac{(n+1)\log g}{h_n} .
$$

For $n\to\infty$ we have $\delta_n\to0$ and $(n+1)/h_n\to0$. So $h_m(K,\xi)\leq b_0$ by the continuity of $\varphi$ and
{eq}`eq-entropy-of-one-block`. With {eq}`eq-entropy-by-records-and-labels` we get $h_m(K)\leq b_0$.

(3) By (1) we have $b_0\leq2/h_0<a$. If $a=\infty$, let $\Omega=[0,1]$ with the Lebesgue measure; then $h_\nu=\infty$ by
{prf:ref}`cor-entropy-of-bernoulli-shifts-with-a-standard-borel-base`. Let $a<\infty$, and let $k\geq1$ be an integer with $\log k\geq
a-b_0$. For $s\in[0,1]$ let $\nu_s$ be the probability measure on $\{1,\dots,k\}$ with $\nu_s(1)=1-s+s/k$ and $\nu_s(l)=s/k$ for $l>1$. The
number $\sum_l\varphi(\nu_s(l))$ is a continuous function of $s$ with the value $0$ for $s=0$ and the value $\log k$ for $s=1$. So it has
the value $a-b_0$ for some $s$, and with the noise space $(\{1,\dots,k\},\nu_s)$ we have $h_\nu=a-b_0$ by the same corollary. In both cases
(2) gives the entropy $a$.
:::

(sec-nonuniform-block-shifts)=
## Other shift laws

If the shifts of the blocks are almost deterministic, then a set of entropy zero can be read off from the blocks, and the skew product is
not a K-automorphism.

:::{prf:theorem} Almost deterministic shifts
:label: thm-kolmogorov-property-for-nonuniform-block-shifts

Let nested-block data with the shift laws $\pi_n$ be given, and let $K_T$ be the nested-block skew product of an automorphism $T$ of a
standard probability space $(I,\lambda)$.

1. If $\sum_{n\geq1}\big(1-\max_{0\leq j\leq n}\pi_n(j)\big)<\infty$, then $K_T$ is not a K-automorphism.
1. Let $\pi_n(0)=1-\varepsilon_n$ and $\pi_n(1)=\varepsilon_n$ with $\varepsilon_n\in[0,1]$ for every $n\geq1$, and let $T$ be ergodic. Then
   $K_T$ is a K-automorphism if and only if $\sum_{n\geq1}\min\{\varepsilon_n,1-\varepsilon_n\}=\infty$.
:::

:::{prf:proof}
(1) For $n\geq1$ let $j_n$ be a number with $\pi_n(j_n)=\max_j\pi_n(j)$. For $n\geq0$ let $\tau_n^*$ be the $n$-tree with
$\tau_n^*(\alpha)=j_l$ for all addresses $\alpha$ of the levels $l\geq1$, and let $\Sigma_n\subseteq[0,h_n)$ be the set of the starts
$\sigma_{\tau_n^*}(\alpha)$ with $\alpha\in\mathcal{A}_{n,0}$. For $x\in X$ let $g_n(x)=1$ if $x\in A_n$ and $p_n(x)\in\Sigma_n$, and
$g_n(x)=0$ otherwise. So $g_n(x)=1$ means that $0$ becomes the start of a $0$-block if all shifts in the $n$-block that contains $0$ are
replaced by the numbers $j_l$. The set $\Sigma_n$ has $N_1\cdots N_n$ elements, and under $\mu(\cdot\mid A_n)$ the position $p_n$ is
uniformly distributed. So by {prf:ref}`lem-sizes-of-nested-blocks`(2)

$$
\mu(g_n=1)=\gamma_n\frac{N_1\cdots N_n}{h_n}=\frac{\gamma_n\theta_1\cdots\theta_n}{h_0}=\frac{\gamma_0}{h_0}\qquad(n\geq0).
$$ (eq-measure-of-the-reconstructed-starts)

*The functions $g_n$ stabilise.* Let $n\geq1$ and $x\in A_{n-1}$ with $F_n(x)=j_n$. Write $i=i_n(x)$. The start of the address $i$ of level
$n-1$ in $\tau_n^*$ is $j_n+iH_n+u_{n,i}=p_n(x)-p_{n-1}(x)$ by {eq}`eq-recursion-for-the-positions`, and the subtree of $\tau_n^*$ at $i$ is
$\tau_{n-1}^*$. So $p_n(x)$ lies in the interval of the address $i$ of $\tau_n^*$, and by {prf:ref}`lem-places-in-a-nested-block-tree`(1)
and (2) the elements of $\Sigma_n$ in this interval are the numbers $p_n(x)-p_{n-1}(x)+s$ with $s\in\Sigma_{n-1}$. Hence
$g_n(x)=g_{n-1}(x)$. Almost every $x$ lies in $A_{n-1}$ for all large $n$, and since $\mu(A_n\cap\{F_n\neq j_n\})\leq1-\pi_n(j_n)$,
{prf:ref}`thm-borel-cantelli` shows that $F_n(x)=j_n$ for all large $n$, for almost every $x$. So for almost every $x$ the sequence $g_n(x)$
is constant from some $n$ on. Let $D$ be the measurable set of the $x$ with $g_n(x)=1$ for all large $n$, and let
$\beta_n=\mu(\{g_n\neq1_D\})$. Then $\beta_n\to0$ for $n\to\infty$, and $\mu(D)=\gamma_0/h_0$ by
{eq}`eq-measure-of-the-reconstructed-starts`. In particular $0<\mu(D)<1$.

*The set $D$ has entropy zero.* We regard $g_n$ and $1_D$ as partitions of $X$ into two sets. Let $M\geq1$. For $0\leq t<M$ we have
$g_n(S^tx)=1$ if and only if $x$ has an $n$-block with a start $v$ such that $t-v\in\Sigma_n$. So the partition $(g_n)^S_M$ is a function of
the indicator functions of the events that $v$ is the start of an $n$-block, with $-h_n<v<M$. Each of these $M+h_n-1$ events has the
probability $\delta_n=\gamma_n/h_n$ by {prf:ref}`prop-law-of-the-nested-block-shift`(3). By {prf:ref}`cor-entropy-of-refinements` and
{prf:ref}`cor-subadditivity-of-entropy`, $H_\mu((g_n)^S_M)\leq(M+h_n)(\varphi(\delta_n)+\varphi(1-\delta_n))$, and so
$h_\mu(S,g_n)\leq\varphi(\delta_n)+\varphi(1-\delta_n)$ by {prf:ref}`thm-entropy-of-a-partition-as-a-limit`. By
{prf:ref}`cor-continuity-of-the-entropy-of-a-partition` and {prf:ref}`thm-fano-inequality`, with $N=2$,

$$
\begin{aligned}
h_\mu(S,1_D)&\leq h_\mu(S,g_n)+\max\{H_\mu(1_D\mid g_n),H_\mu(g_n\mid1_D)\}\\
&\leq\varphi(\delta_n)+\varphi(1-\delta_n)+\varphi(\beta_n)+\varphi(1-\beta_n).
\end{aligned}
$$

The right side tends to $0$ for $n\to\infty$, since $\delta_n\to0$ and $\beta_n\to0$. So $h_\mu(S,1_D)=0$.

The projection $X\times I\to X$ is a factor map from $K_T$ to $S$ ({prf:ref}`prop-skew-product-preserves-the-measure`(1)). By
{prf:ref}`thm-measure-entropy-of-factors`(1) the partition of $X\times I$ into $D\times I$ and its complement has the entropy $0$ with
respect to $K_T$, while $0<(\mu\otimes\lambda)(D\times I)<1$. So $K_T$ is not a K-automorphism by
{prf:ref}`thm-kolmogorov-automorphisms-and-the-pinsker-sigma-algebra`(1).

(2) Here $\min\{\pi_n(j),\pi_n(j+1)\}$ is $\min\{\varepsilon_n,1-\varepsilon_n\}$ for $j=0$ and $0$ for $1\leq j<n$. If the sum is infinite,
then $K_T$ is a K-automorphism by {prf:ref}`thm-nested-block-skew-products-are-kolmogorov`(2). We have
$1-\max_j\pi_n(j)=\min\{\varepsilon_n,1-\varepsilon_n\}$. So if the sum is finite, then $K_T$ is not a K-automorphism by (1).
:::

For example, the skew product of an ergodic automorphism is a K-automorphism for $\varepsilon_n=1/(n+1)$, but not for
$\varepsilon_n=1/(n+1)^2$. In (2) it is essential that the two shifts are adjacent. The next example shows that shifts with two values that
are equally likely do not suffice.

:::{prf:example} Shifts by even numbers
:label: ex-period-two-obstruction

Let a system of nested-block parameters be given for which $h_0$, all $H_n$, and all $u_{n,i}$ are even; it exists by
{prf:ref}`lem-nested-block-parameters-exist`. Let $\pi_1(0)=1$, and let $\pi_n(0)=\pi_n(2)=1/2$ for $n\geq2$. Then
$\sum_{n\geq1}(1-\max_j\pi_n(j))=\infty$, but for all balanced bits, every noise space, and every automorphism $T$ of a standard probability
space the nested-block skew product $K_T$ is not a K-automorphism.
:::

:::{prf:proof}
We have $1-\max_j\pi_n(j)=1/2$ for $n\geq2$, so the sum is infinite. By {prf:ref}`prop-law-of-the-nested-block-shift`(1) and the invariance
of $\mu$, for almost every $x\in X$ all blocks of $x$ have even shifts. Let $X_0$ be the set of these $x$; it is a measurable conull set,
and $S(X_0)=X_0$. By (H2) of {prf:ref}`def-block-hierarchy` the start of a child is the start of its parent plus an even number. So for
$x\in X_0$ the starts of all $0$-blocks in one $n$-block have the same parity. Any two $0$-blocks of $x$ lie in one $n$-block for some $n$,
by {prf:ref}`prop-rooted-codes-of-block-hierarchies`(3). So the starts of all $0$-blocks of $x$ have the same parity. Let $P$ be the
measurable set of the $x\in X_0$ for which it is even. The start $v$ of a block of $x$ becomes the start $v-1$ of a block of $Sx$. So
$S(P)=X_0\setminus P$ and $S^2(P)=P$, and therefore $\mu(P)=1/2$. For $R=P\times I$ and $k\geq0$ we get $K_T^{-2k}(R)=R$, so

$$
(\mu\otimes\lambda)\big(R\cap K_T^{-2k}(R)\big)=\frac12\neq\frac14=(\mu\otimes\lambda)(R)^2 .
$$

So $K_T$ is not mixing ({prf:ref}`def-mixing-action`), and by {prf:ref}`thm-kolmogorov-automorphisms-are-mixing` it is not a K-automorphism.
:::

In this example the numbers $a_n$ of {prf:ref}`thm-nested-block-skew-products-are-kolmogorov`(2) are $0$.

% history

Ornstein and Shields constructed in 1973 an uncountable family of K-automorphisms with the same entropy, no two of which are isomorphic (pp.
63 and 66, and Theorems 1 and 2, p. 75 of {cite}`OrnsteinShields1973`). Their maps are shifts of sequences that are built from nested
blocks. A block of level $n$ contains $2^n$ blocks of level $n-1$ in positions that are fixed relative to each other, but the whole row of
these smaller blocks is moved by a uniformly distributed random number of sites, since the block begins with a string of random length and
ends with a string of the complementary length (pp. 65–67 of {cite}`OrnsteinShields1973`). A block is independent of all that lies outside
it (Lemma 2, p. 73 of {cite}`OrnsteinShields1973`). The proof of the Kolmogorov property uses the random strings of a high level to show
that the past has almost no influence on the smaller blocks in the future (pp. 75–78 of {cite}`OrnsteinShields1973`). The uniform shift laws
and {prf:ref}`lem-conditional-law-of-a-block` correspond to these ideas.

Rudolph constructed in 1979 a map with minimal self-joinings from nested blocks without random strings. The gaps between the smaller blocks
are given there by a fixed sequence of numbers that behaves like a random one, and its existence is shown by choosing the numbers at random
and estimating the probability of failure (Section II, pp. 98–104 of {cite}`Rudolph1979`). The numbers $u_{n,i}$ and the proof of
{prf:ref}`lem-nested-block-parameters-exist` belong to this circle of ideas. Hoffman combined the two constructions in 1999. The blocks of
his maps begin with random strings as those of Ornstein and Shields, and most of the gaps are given by sequences like those of Rudolph (pp.
4264–4265 of {cite}`Hoffman1999`). He showed that the resulting maps are K-automorphisms (Lemma 2.3, p. 4266 of {cite}`Hoffman1999`), and he
used maps that are built from them and from permutations of the coordinates to construct K-automorphisms with prescribed properties, for
example two that are weakly isomorphic but not isomorphic, and one without roots (p. 4263 of {cite}`Hoffman1999`).

The construction of this page, with the integer cocycle and an arbitrary automorphism in the fibre, is due to Lupini, in a preprint of 2026
that has not been refereed (Sections 2–4 of {cite}`LupiniKolmogorov2026`). It is based on Hoffman's construction, with an arbitrary
automorphism in the place of a permutation (Section 1 of {cite}`LupiniKolmogorov2026`). The preprint proves the ergodicity of the counting
extension (Lemma 3 of {cite}`LupiniKolmogorov2026`), the Kolmogorov property for ergodic automorphisms and uniform shift laws (Lemma 4 of
{cite}`LupiniKolmogorov2026`), the entropy formula (Proposition 10 of {cite}`LupiniKolmogorov2026`), and the criteria for other shift laws,
with the example of shifts by even numbers (Section 9 of {cite}`LupiniKolmogorov2026`). Its main theorem uses the construction to reduce
isomorphism and the existence of factor maps between ergodic automorphisms, by a continuous map, to the same relations between
K-automorphisms of any prescribed positive entropy (Theorem 1 of {cite}`LupiniKolmogorov2026`).

The page differs from the preprint in some points. Shift laws, bits, and noise are arbitrary from the beginning. The stationary law is
constructed from the codes of {prf:ref}`prop-rooted-codes-of-block-hierarchies`, where the preprint takes a limit of finite blocks that are
placed at random. The Kolmogorov property is proved for uniform and for other shift laws by one argument, the comparison of adjacent shifts
that the preprint uses for its Theorem 13, while the preprint has for uniform shift laws a separate proof with averages over long intervals
(proof of Lemma 4 of {cite}`LupiniKolmogorov2026`). The entropy is computed also for automorphisms that are not ergodic.
