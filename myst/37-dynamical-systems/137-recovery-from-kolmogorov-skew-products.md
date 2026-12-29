(sec-recovery-from-kolmogorov-skew-products)=
# Recovery of an automorphism from a Kolmogorov skew product

A nested-block skew product turns an ergodic automorphism of a probability space into a K-automorphism, and the original automorphism can be
recovered from it: a factor map between two K-automorphisms that are made with the same data determines a factor map between the original
automorphisms.

For fixed data let $K_T$ be the skew product that is made from $T$. In general $T$ is not a factor of $K_T$, so it cannot be found by
looking at factors. For example, for irrational $\alpha$ let $T_\alpha$ be the rotation of the circle by $\alpha$ full turns. It has the
entropy $0$, while a factor of a K-automorphism has positive entropy unless it is trivial. Nevertheless, for irrational $\alpha$ and
$\beta$, the maps $K_{T_\alpha}$ and $K_{T_\beta}$ are isomorphic only if $T_\alpha$ and $T_\beta$ are, that is, only if $\beta-\alpha$ or
$\beta+\alpha$ is an integer. The trace of $T$ in $K_T$ is the rule by which a label changes from a block to the smaller blocks in it. To
read it off, one shows that a factor map moves all large blocks only a little, whatever else it does.

This page contains, as its main results, the statement that a factor map between two nested-block skew products with the same parameters
aligns their blocks at all large levels ({prf:ref}`prop-factor-maps-align-nested-blocks`); the theorem that, if the bits are the same as
well, it determines a factor map between the automorphisms in the fibres, in a way that respects compositions
({prf:ref}`thm-recovered-factor-map`); the resulting continuous homomorphism from the centraliser of $K_T$ onto that of $T$
({prf:ref}`cor-centralisers-of-nested-block-skew-products`); and the theorem that, for every $a\in(0,\infty]$, isomorphism and the existence
of factor maps between ergodic automorphisms can be reduced, by a topological embedding with closed image, to the same relations between
K-automorphisms of the entropy $a$ ({prf:ref}`thm-kolmogorov-reduction-of-ergodic-automorphisms`).

It also contains the marker, which records the smallest blocks ({prf:ref}`def-marker-of-a-block-hierarchy`); the lemma that the markers of
two displaced blocks differ at many sites ({prf:ref}`lem-separation-of-displaced-block-words`), with its consequence for the places at which
a given word can be read ({prf:ref}`lem-close-positions-of-a-word`); the children of two displaced blocks
({prf:ref}`lem-children-of-displaced-blocks`) and the estimate that rules out all displaced blocks at once
({prf:ref}`lem-displaced-blocks-rarely-match`); the notation for two sets of data ({prf:ref}`def-pair-of-nested-block-data`); the labels
along an orbit ({prf:ref}`lem-labels-along-an-orbit`); the difference between the cocycles that belong to a point and to its image
({prf:ref}`lem-balanced-block-assignments`); the effect of an exchange of the bits $0$ and $1$, which replaces $T$ by $T^{-1}$
({prf:ref}`prop-complemented-block-assignments`); the statement that $T\mapsto K_T$ is a topological embedding
({prf:ref}`prop-nested-block-map-is-an-embedding`); and the example of the rotations ({prf:ref}`ex-rotations-in-kolmogorov-automorphisms`).

**Conventions.** The conventions and the notation are those of [](#sec-nested-block-cocycles). In particular $\mathbb{N}=\{0,1,2,\dots\}$,
$[a,b)$ is the set of the integers $t$ with $a\leq t<b$, and a standard probability space may have atoms. For nested-block data
({prf:ref}`def-nested-block-parameters`) we use the numbers $e_n=2^{-n-20}$, $D_0=1$, $D_n=2h_{n-1}$, $H_n=h_{n-1}+s_n$, and $h_n=N_nH_n+n$,
the numbers $u_{n,i}$, the balanced bits $b_n$, the nested-block shift $S$ on $(X,\mu)$ ({prf:ref}`def-nested-block-shift`), the set $A_n$
of the points for which $0$ lies in an $n$-block, and, on $A_n$, the position $p_n$ of $0$ in this block and the shift $F_n$ of this block;
its start is the site $-p_n$. On $A_{n-1}$ the index of the child of this block that contains $0$ is $i_n$. The sums of bits $B_n$ and the
cocycle $c$ are those of {prf:ref}`def-nested-block-cocycle`, $K_T$ is the nested-block skew product of $T$
({prf:ref}`def-nested-block-skew-product`), and $z_n(x,z)=T^{-B_n(x)}z$ for all $x\in X$, $z\in I$, and $n\geq0$. For $x\in A_n$ this is the
label of the $n$-block that contains $0$ ({prf:ref}`prop-labels-of-nested-blocks`(1)). An automorphism of a probability space is a bijection
of the space onto itself that is measurable together with its inverse and preserves the measure, as on [](#sec-cocycles-and-skew-products).
The elements of the Polish group $\operatorname{Aut}(X,\mu)$ are classes of automorphisms for equality almost everywhere
({prf:ref}`def-automorphism-group-of-a-probability-space` and {prf:ref}`prop-automorphisms-are-given-by-borel-isomorphisms`). A statement
holds *for all large* $n$ if it holds for all $n\geq n_0$, where $n_0$ may depend on the point that is considered.

(sec-markers-of-displaced-blocks)=
## The marker and displaced blocks

Of the inequalities in {prf:ref}`def-nested-block-parameters` we use the following ones, for $n\geq1$:

$$
\begin{gathered}
s_n+n\leq e_nh_{n-1},\qquad N_n\geq100\,e_n^{-3},\\
(2h_n+1)(n+1)\exp(-e_nN_n/10)\leq2^{-n},
\end{gathered}
$$ (eq-recalled-parameter-inequalities)

and, for every integer $k\neq0$ and every integer $v$,

$$
\#\big\{i:0\leq i<N_n,\ 0\leq i+k<N_n,\ |u_{n,i+k}-u_{n,i}-v|\leq D_{n-1}\big\}\leq e_n^2N_n .
$$ (eq-recalled-spread)

They imply that $h_n\geq N_nh_{n-1}$, hence that

$$
D_n\leq h_n\quad(n\geq0),\qquad\frac{e_nh_n}{h_{n-1}}\geq e_nN_n\geq100\,e_n^{-2}\quad(n\geq1).
$$ (eq-recalled-consequences)

:::{prf:definition} Markers and close positions
:label: def-marker-of-a-block-hierarchy

Let a system of nested-block parameters be given, and let $\Sigma=[0,h_0)\cup\{\ast\}$, a set with $h_0+1$ elements.

1. The *marker* of a block hierarchy $\rho\in\mathcal{H}$ is $Q(\rho)=p_0(\rho)$ if $0$ lies in a $0$-block of $\rho$, and $Q(\rho)=\ast$
   otherwise. For a point $x=(\rho,\omega)$ of the space of a nested-block shift let $Q(x)=Q(\rho)$.
1. Let $n\geq0$ and $\tau\in\mathcal{T}_n$. The *marker word* of the $n$-tree $\tau$ is the function $W_\tau\colon[0,h_n)\to\Sigma$ with
   $W_\tau(s)=s-\sigma_\tau(\alpha)$ if $s\in J_\tau(\alpha)$ for an address $\alpha\in\mathcal{A}_{n,0}$, and $W_\tau(s)=\ast$ if there is
   no such address. There is at most one such address, since the intervals $J_\tau(\alpha)$ with $\alpha\in\mathcal{A}_{n,0}$ are disjoint
   ({prf:ref}`lem-places-in-a-nested-block-tree`(2)). By {prf:ref}`prop-rooted-codes-of-block-hierarchies`(2), if $[v,v+h_n)$ is an
   $n$-block of $\rho$ with the tree $\tau$, then

   $$
     Q(S^{v+s}\rho)=W_\tau(s)\qquad(0\leq s<h_n).
   $$ (eq-marker-along-a-block)
1. Let $n\geq0$, and let $W\colon[0,h_n)\to\Sigma$ be a function. An integer $r$ is a *close position* for $W$ if $|r|\leq\frac35h_n$ and
   there is a $\tau\in\mathcal{T}_n$ such that $W(s)\neq W_\tau(s-r)$ for at most $h_n/100$ elements $s$ of $[0,h_n)\cap[r,r+h_n)$.
:::

If $r$ is a close position for the word that a point shows in an interval of length $h_n$, then the point looks there, up to few errors, as
if an $n$-block started $r$ sites after the start of the interval. The next lemma says that two different $n$-blocks cannot be confused in
this way, unless one is a small displacement of the other one.

:::{prf:lemma} Separation of displaced blocks
:label: lem-separation-of-displaced-block-words

Let a system of nested-block parameters be given, let $n\geq0$, let $\tau,\tau'\in\mathcal{T}_n$, and let $d$ be an integer with $|d|\geq
D_n$. Let $V\subseteq[0,h_n)\cap[d,d+h_n)$ be an interval of integers with at least $h_n/4$ elements. Then $W_\tau(t)\neq W_{\tau'}(t-d)$
for at least $h_n/5$ elements $t$ of $V$.
:::

:::{prf:proof}
For $n=0$ we have $W_\tau(t)=t\neq t-d=W_{\tau'}(t-d)$ for all $t\in V$. Let $n\geq1$. We estimate the number of the *agreements*, that is,
of the $t\in V$ with $W_\tau(t)=W_{\tau'}(t-d)$. By {prf:ref}`lem-places-in-a-nested-block-tree`(2) there are
$h_n(1-\theta_1\cdots\theta_n)$ sites $t\in[0,h_n)$ with $W_\tau(t)=\ast$. Since $0\leq1-\theta_j\leq e_j$ by
{prf:ref}`lem-sizes-of-nested-blocks`(2), and since $1-\prod_j(1-x_j)\leq\sum_jx_j$ for numbers $x_j\in[0,1]$, there are at most
$h_n\sum_{j=1}^ne_j$ such sites.

Let $t$ be an agreement with $W_\tau(t)\neq\ast$. There are addresses $\alpha,\alpha'\in\mathcal{A}_{n,0}$ with $t\in J_\tau(\alpha)$ and
$t-d\in J_{\tau'}(\alpha')$, and $t-\sigma_\tau(\alpha)=t-d-\sigma_{\tau'}(\alpha')$. For $0\leq j\leq n$ let
$\alpha_j,\alpha_j'\in\mathcal{A}_{n,j}$ be the initial segments of $\alpha$ and $\alpha'$, and let

$$
d_j=d+\sigma_{\tau'}(\alpha_j')-\sigma_\tau(\alpha_j).
$$

Then $d_n=d$ and $d_0=0$. Since $|d_n|\geq D_n$ and $|d_0|<D_0$, there is a least $j\in\{1,\dots,n\}$ with $|d_j|\geq D_j$, and
$|d_{j-1}|<D_{j-1}$. Let $\alpha_{j-1}=\alpha_ji$ and $\alpha_{j-1}'=\alpha_j'i'$, and put $k=i'-i$, $f=\tau(\alpha_j)$, and
$f'=\tau'(\alpha_j')$. By the definition of the starts

$$
d_{j-1}=(d_j+f'-f)+kH_j+u_{j,i+k}-u_{j,i}.
$$ (eq-difference-of-the-starts-of-children)

*For given $\alpha_j$ and $\alpha_j'$ there are at most two possible values of $k$, and $k\neq0$.* We have $D_{j-1}\leq h_{j-1}$ by
{eq}`eq-recalled-consequences` and $|u_{j,i+k}-u_{j,i}|\leq s_j$, so $|(d_j+f'-f)+kH_j|<h_{j-1}+s_j=H_j$. For a given value of $d_j+f'-f$
this holds for at most two integers $k$. For $k=0$ it does not hold, because

$$
|d_j+f'-f|\geq D_j-j=2h_{j-1}-j>h_{j-1}+s_j=H_j
$$

by {eq}`eq-recalled-parameter-inequalities`.

*The number of agreements.* Fix $j$, $\alpha_j$, and $\alpha_j'$, and one of the possible values of $k$. By
{eq}`eq-difference-of-the-starts-of-children` and $|d_{j-1}|<D_{j-1}$ the index $i$ satisfies the condition in {eq}`eq-recalled-spread`, for
$j$ in place of $n$ and with $v=-(d_j+f'-f)-kH_j$. So there are at most $e_j^2N_j$ such $i$. The site $t$ lies in $J_\tau(\alpha_ji)$, which
has $h_{j-1}$ elements. Hence at most $2e_j^2N_jh_{j-1}\leq2e_j^2h_j$ agreements $t$ belong to given $j$, $\alpha_j$, and $\alpha_j'$. For
these addresses the intervals $J_\tau(\alpha_j)$ and $d+J_{\tau'}(\alpha_j')$ have the element $t$ in common. For a fixed $j$ each of the
two trees has at most $h_n/h_j$ disjoint intervals of this kind, all with $h_j$ elements, and one interval with $h_j$ elements meets at most
two of the disjoint intervals with $h_j$ elements that belong to the other tree. So at most $2h_n/h_j$ pairs $(\alpha_j,\alpha_j')$ occur,
and at most $4e_j^2h_n$ agreements belong to $j$. Altogether the number of agreements in $V$ is at most

$$
h_n\sum_{j=1}^n(e_j+4e_j^2)\leq h_n\big(2^{-20}+4\cdot2^{-40}\big)<\frac{h_n}{100}.
$$

Since $V$ has at least $h_n/4$ elements, at least $h_n/4-h_n/100>h_n/5$ of them are not agreements.
:::

:::{prf:lemma} Close positions of a word
:label: lem-close-positions-of-a-word

Let a system of nested-block parameters be given, let $n\geq0$, and let $W\colon[0,h_n)\to\Sigma$ be a function, where
$\Sigma=[0,h_0)\cup\{\ast\}$. There are at most $12$ integers $v_1,v_2,\dots$ such that every close position $r$ for $W$ satisfies
$|r-v_l|<D_n$ for some $l$.
:::

:::{prf:proof}
Divide the real interval $[-\frac35h_n,\frac35h_n]$ into $12$ intervals of the length $h_n/10$. It is enough to show that two close
positions $r\leq r'$ in the same one of these intervals satisfy $r'-r<D_n$: then we choose one close position in each of the intervals that
contain one.

Let $V=[0,h_n)\cap[r,r+h_n)\cap[r',r'+h_n)$. This is the set of the integers $s$ with $\max\{0,r'\}\leq s<h_n+\min\{0,r\}$. If $r<0<r'$,
then $V$ has $h_n-(r'-r)\geq\frac9{10}h_n$ elements, and otherwise at least $h_n-\frac35h_n=\frac25h_n$ elements. Let $\tau$ and $\tau'$ be
trees as in the definition of a close position, for $r$ and for $r'$. If $W(s)=W_\tau(s-r)$ and $W(s)=W_{\tau'}(s-r')$, then
$W_\tau(s-r)=W_{\tau'}(s-r')$. So $W_\tau(s-r)\neq W_{\tau'}(s-r')$ for at most $h_n/50$ elements $s$ of $V$. With $d=r'-r$ and $t=s-r$ this
says that $W_\tau(t)\neq W_{\tau'}(t-d)$ for at most $h_n/50$ elements $t$ of the interval $-r+V\subseteq[0,h_n)\cap[d,d+h_n)$, which has at
least $h_n/4$ elements. By {prf:ref}`lem-separation-of-displaced-block-words`, $|d|<D_n$.
:::

(sec-alignment-of-nested-blocks)=
## Alignment of the blocks

Consider an $n$-block of a point $x$ and an $n$-block of the image $y$ of $(x,z)$ under a factor map, both containing $0$. We want to show
that they lie almost at the same place. If they are displaced, then the children of the first block are displaced against those of the
second one by many different amounts, because the numbers $u_{n,i}$ are spread out.

:::{prf:lemma} Children of two displaced blocks
:label: lem-children-of-displaced-blocks

Let a system of nested-block parameters be given, let $n\geq1$ and $h=h_{n-1}$, let $f,f'\in\{0,\dots,n\}$, and let $d$ be an integer with

$$
|d+f'-f|>\tfrac35h\qquad\text{and}\qquad\kappa=h_n-|d|\geq e_nh_n .
$$

For $0\leq i<N_n$ let $J_i=[a_i,a_i+h)$ and $J_i'=[a_i',a_i'+h)$ with

$$
a_i=f+iH_n+u_{n,i},\qquad a_i'=d+f'+iH_n+u_{n,i}.
$$

Let $\mathcal{I}$ be the set of the indices $i$ with $J_i\subseteq[d,d+h_n)$, and let $M$ be the number of its elements.

1. The interval $[0,h_n)\cap[d,d+h_n)$ has $\kappa$ elements, and $Mh\geq\frac{19}{20}\kappa$ and $M\geq\frac{19}{20}e_nN_n$.
1. For $i\in\mathcal{I}$ let $j(i)$ be the least index $j$ for which the number of elements of $J_i\cap J_j'$ is largest, and let
   $r_i=a_{j(i)}'-a_i$. Then $j(i)\neq i$, the set $J_i\cap J_{j(i)}'$ has at least $\frac25h$ elements, and $|r_i|\leq\frac35h$.
1. For every integer $v$ there are at most $2e_n^2N_n$ indices $i\in\mathcal{I}$ with $|r_i-v|\leq D_{n-1}$.
:::

:::{prf:proof}
By {prf:ref}`lem-sizes-of-nested-blocks`(3) the intervals $J_i$ are disjoint subsets of $[0,h_n)$ in the order of $i$. We call the maximal
nonempty intervals in $[0,h_n)\setminus\bigcup_iJ_i$ the gaps between them. By the same lemma and {eq}`eq-recalled-parameter-inequalities` a
gap has at most $2(s_n+n)\leq2e_nh$ elements. The intervals $J_i'$ and their gaps in $[d,d+h_n)$ have the same properties.

(1) Since $\kappa>0$, we have $|d|<h_n$, and $O=[0,h_n)\cap[d,d+h_n)$ is an interval with $\kappa$ elements. The indices $i\in\mathcal{I}$
are those with $J_i\subseteq O$. An interval $J_i$ that meets $O$ without being contained in $O$ contains the first or the last element of
$O$, so there are at most two of them. Between two consecutive gaps that meet $O$ there is an interval $J_i\subseteq O$, so at most $M+1$
gaps meet $O$. Hence

$$
\kappa\leq Mh+2h+2(M+1)e_nh=(1+2e_n)Mh+2(1+e_n)h .
$$

By {eq}`eq-recalled-consequences`, $\kappa/h\geq e_nh_n/h\geq100e_n^{-2}\geq100$, so $2(1+e_n)h\leq3h\leq\frac3{100}\kappa$. Since
$1+2e_n\leq\frac{101}{100}$, we get $Mh\geq\frac{97}{101}\kappa\geq\frac{19}{20}\kappa$. Therefore
$M\geq\frac{19}{20}e_nh_n/h\geq\frac{19}{20}e_nN_n$.

(2) Let $i\in\mathcal{I}$. The interval $J_i\subseteq[d,d+h_n)$ has $h$ elements. If it met two gaps of the second family, it would contain
an interval $J_j'$ that lies between them and at least two other elements. If it met three of the disjoint intervals $J_j'$, it would
contain the middle one and at least two other elements. Both are impossible. So at least $h-2e_nh$ elements of $J_i$ lie in the union of at
most two of the intervals $J_j'$, and one of these contains at least $\frac12(1-2e_n)h\geq\frac25h$ elements of $J_i$. In particular
$J_i\cap J_{j(i)}'$ is not empty. It has $h-|r_i|$ elements, so $|r_i|\leq\frac35h$. If $j(i)=i$, then $r_i=d+f'-f$, which contradicts the
assumption on $d$.

(3) Let $i\in\mathcal{I}$ and $k=j(i)-i$. By (2), $k\neq0$. We have

$$
r_i=(d+f'-f)+kH_n+u_{n,i+k}-u_{n,i}
$$ (eq-displacement-of-the-chosen-child)

and $|r_i|<h$, so $|(d+f'-f)+kH_n|<h+s_n=H_n$. This holds for at most two integers $k$. For each of them and for a given $v$ the condition
$|r_i-v|\leq D_{n-1}$ is the condition in {eq}`eq-recalled-spread` with $v-(d+f'-f)-kH_n$ in place of $v$, and at most $e_n^2N_n$ indices
satisfy it.
:::

The next lemma concerns one skew product and one level $n$. A finite function $P$ of the blocks of a fixed level $q$ gives a word along
every child of the $n$-block that contains $0$. If $P$ is a good approximation of the marker of the image under a factor map, then these
words show where the blocks of the image are. The lemma says that, outside a set of small probability, no displaced $n$-block at all can be
seen in this way. The place of the displaced block may depend on the point in an arbitrary manner.

:::{prf:lemma} Displaced blocks rarely match
:label: lem-displaced-blocks-rarely-match

Let nested-block data be given, let $T$ be an automorphism of a standard probability space $(I,\lambda)$, and let $m=\mu\otimes\lambda$. Let
$q\geq0$, and let $P\colon X\times I\to\Sigma$, with $\Sigma=[0,h_0)\cup\{\ast\}$, be measurable for the $\sigma$-algebra $\sigma(D_q)$ of
{prf:ref}`prop-labels-of-nested-blocks`(5). Let $n>q$ and $h=h_{n-1}$. For $(x,z)\in A_n\times I$ and $0\leq i<N_n$ let

$$
a_i=F_n(x)+iH_n+u_{n,i},\qquad W_i(s)=P\big(K_T^{a_i-p_n(x)+s}(x,z)\big)\quad(0\leq s<h).
$$

So $W_i\colon[0,h)\to\Sigma$ is the word that $P$ gives along the $i$th child of the $n$-block of $x$ that contains $0$. A pair $(d,f')$ of
integers with $0\leq f'\leq n$, $|d+f'-F_n(x)|>\frac35h$, and $h_n-|d|\geq e_nh_n$ *matches* $(x,z)$ if, for the set $\mathcal{I}$ and the
integers $r_i$ of {prf:ref}`lem-children-of-displaced-blocks` with $f=F_n(x)$, the integer $r_i$ is a close position for $W_i$, in the sense
of {prf:ref}`def-marker-of-a-block-hierarchy`(3) with $n-1$ in place of $n$, for at least half of the indices $i\in\mathcal{I}$. The set of
the points of $A_n\times I$ that are matched by at least one such pair has at most the measure $2^{-n}$ for $m(\cdot\mid A_n\times I)$.
:::

:::{prf:proof}
*The words are independent.* By {prf:ref}`thm-doob-dynkin-lemma`(2) there is a measurable function $g$ with $P=g\circ D_q$. For
$\beta=(i_{n-1},\dots,i_{q+1})\in\mathcal{A}_{n-1,q}$ let $|\beta|=b_{n-1}(i_{n-1})+\dots+b_{q+1}(i_{q+1})$. For a decorated $(n-1)$-tree
$\mathbf{t}=(\tau,w)$, $\zeta\in I$, and $0\leq s<h$ let

$$
G(\mathbf{t},\zeta)(s)=g\big(s-\sigma_\tau(\beta),\,\mathbf{t}_\beta,\,T^{|\beta|}\zeta\big)\quad\text{if }s\in J_\tau(\beta),\
\beta\in\mathcal{A}_{n-1,q},
$$

where $\mathbf{t}_\beta$ is the decorated subtree at $\beta$, and $G(\mathbf{t},\zeta)(s)=g(\ast)$ if there is no such $\beta$. So $G$ is a
measurable map with values in the finite set $\Sigma^{[0,h)}$. Let $(x,z)\in A_n\times I$, let $\mathbf{t}_i=(\tau_i,w_i)$ be the decorated
tree of the $i$th child $[a_i-p_n(x),a_i-p_n(x)+h)$, and let $z_n$ be the label $z_n(x,z)$ of the $n$-block. We claim that

$$
W_i=G\big(\mathbf{t}_i,T^{b_n(i)}z_n\big).
$$ (eq-words-of-the-children)

Let $t=a_i-p_n(x)+s$ with $0\leq s<h$. By {prf:ref}`prop-rooted-codes-of-block-hierarchies`(2) the $q$-blocks of $x$ that meet the $i$th
child are the intervals $a_i-p_n(x)+J_{\tau_i}(\beta)$ with $\beta\in\mathcal{A}_{n-1,q}$. If $t$ lies in none of them, then $S^tx\notin
A_q$, and both sides have the value $g(\ast)$ at $s$. If $t$ lies in the one with the address $\beta$, then the position of $0$ in this
$q$-block, seen from $S^tx$, is $s-\sigma_{\tau_i}(\beta)$, and its decorated tree is $(\mathbf{t}_i)_\beta$. By
{prf:ref}`prop-labels-of-nested-blocks`(2) the $i$th child has the label $T^{b_n(i)}z_n$, and the $q$-block has the label
$T^{|\beta|}T^{b_n(i)}z_n$ at $(x,z)$. By {prf:ref}`prop-labels-of-nested-blocks`(1) this is also its label at $K_T^t(x,z)$. This proves
{eq}`eq-words-of-the-children`.

Whether $(d,f')$ matches $(x,z)$ depends only on $F_n(x)$ and on the words $W_i$, hence on $F_n$, $z_n$, and the trees $\mathbf{t}_i$. By
{prf:ref}`prop-labels-of-nested-blocks`(4), under $m(\cdot\mid A_n\times I)$ the variables $F_n$, $z_n$, and
$\mathbf{t}_0,\dots,\mathbf{t}_{N_n-1}$ are independent, and the decorated trees $\mathbf{t}_i$ have the same law $Q_{n-1}$. By
{prf:ref}`thm-tonelli` it is enough to prove the following: for all $f\in\{0,\dots,n\}$ and $\zeta\in I$, if
$\mathbf{t}_0,\dots,\mathbf{t}_{N_n-1}$ are independent with the law $Q_{n-1}$, then with a probability of at least $1-2^{-n}$ there is no
matching pair for $F_n=f$ and for the words $W_i=G(\mathbf{t}_i,T^{b_n(i)}\zeta)$. Let $f$ and $\zeta$ be fixed from now on. The words $W_i$
are independent, and the law of $W_i$ is one of two probability measures $\varrho_0$ and $\varrho_1$ on $\Sigma^{[0,h)}$, according to the
value of $b_n(i)$.

*One pair.* Fix a pair $(d,f')$ with $0\leq f'\leq n$, $|d+f'-f|>\frac35h$, and $h_n-|d|\geq e_nh_n$. Then $\mathcal{I}$, its number $M$ of
elements, and the integers $r_i$ are fixed. For a word $W\colon[0,h)\to\Sigma$ and $i\in\mathcal{I}$ let $\chi_i(W)=1$ if $r_i$ is a close
position for $W$, and $\chi_i(W)=0$ otherwise. By {prf:ref}`lem-close-positions-of-a-word` the close positions for $W$ lie at a distance
less than $D_{n-1}$ from at most $12$ integers. So {prf:ref}`lem-children-of-displaced-blocks`(3) gives

$$
\sum_{i\in\mathcal{I}}\chi_i(W)\leq12\cdot2e_n^2N_n=24e_n^2N_n\qquad\text{for every word }W .
$$

Let $Z=\sum_{i\in\mathcal{I}}\chi_i(W_i)$. Then

$$
\mathbb{E}(Z)=\sum_{b\in\{0,1\}}\int\sum_{\substack{i\in\mathcal{I}\\b_n(i)=b}}\chi_i(W)\,d\varrho_b(W)\leq48e_n^2N_n\leq\frac M{10},
$$

because $M\geq\frac{19}{20}e_nN_n$ and $e_n\leq2^{-21}$. The variable $Z$ is a function of the $M$ independent variables $W_i$ with
$i\in\mathcal{I}$, and it changes by at most $1$ if one of them changes. By {prf:ref}`thm-bounded-differences-inequality`, with $M$
constants $c_k=1$ and $r=\frac25M$, the probability that $(d,f')$ matches is

$$
\begin{aligned}
\mathbb{P}\big(Z\geq\tfrac12M\big)&\leq\mathbb{P}\big(Z-\mathbb{E}(Z)\geq\tfrac25M\big)\leq\exp\Big(-\frac{2(\frac25M)^2}M\Big)\\
&=\exp\big(-\tfrac8{25}M\big)\leq\exp\big(-\tfrac1{10}e_nN_n\big).
\end{aligned}
$$

*All pairs.* We have $|d|\leq h_n$, so there are at most $(2h_n+1)(n+1)$ pairs. By the last inequality in
{eq}`eq-recalled-parameter-inequalities` the probability that one of them matches is at most $2^{-n}$.
:::

:::{prf:definition} Common parameters and common bits
:label: def-pair-of-nested-block-data

Two nested-block data have *common parameters* if they have the same system of nested-block parameters. They have *common bits* if, in
addition, they have the same balanced bits. In both cases the shift laws and the noise spaces of the data may be different. The objects that
belong to the second data are denoted with a prime. So $S'$ is the nested-block shift of the second data on its space $(X',\mu')$, $A_n'$ is
the set of the $y\in X'$ for which $0$ lies in an $n$-block, $B_n'$ is the sum of bits, $c'$ is the nested-block cocycle, $K_U'$ is the
nested-block skew product of an automorphism $U$ of a standard probability space $(I',\lambda')$, and $z_n'(y,w)=U^{-B_n'(y)}w$ for
$(y,w)\in X'\times I'$ and $n\geq0$. The position $p_n$, the shift $F_n$, the index $i_n$, and the marker $Q$ are functions of a block
hierarchy, which depend only on the parameters, and they are denoted with the same letters on $X$ and on $X'$.
:::

:::{prf:proposition} Factor maps align the blocks
:label: prop-factor-maps-align-nested-blocks

Let two nested-block data with common parameters be given, let $T$ be an ergodic automorphism of a standard probability space $(I,\lambda)$,
and let $U$ be an automorphism of a standard probability space $(I',\lambda')$. Let $J$ be a factor map from $K_T$ to $K_U'$. For almost
every $(x,z)\in X\times I$ the point $(y,w)=J(x,z)$ has the following property: for all large $n$ we have $x\in A_{n-1}$, $y\in A_{n-1}'$,

$$
\begin{gathered}
|p_n(x)-p_n(y)|<D_n,\qquad i_n(x)=i_n(y),\\
\big|(p_n(x)-F_n(x))-(p_n(y)-F_n(y))\big|\leq\tfrac35h_{n-1}.
\end{gathered}
$$
:::

:::{prf:proof}
Write $K=K_T$, $K'=K_U'$, $m=\mu\otimes\lambda$, and $m'=\mu'\otimes\lambda'$. For a point $\xi=(x,z)$ of $X\times I$ we write
$J(\xi)=(y,w)$. Let $\Sigma=[0,h_0)\cup\{\ast\}$, and let $Q'(y,w)=Q(y)$ be the marker of the first coordinate, as a function on $X'\times
I'$.

*Approximation of the marker of the image.* The map $Q'\circ J\colon X\times I\to\Sigma$ is measurable. By
{prf:ref}`prop-labels-of-nested-blocks`(5) there are $q\geq0$ and a $\sigma(D_q)$-measurable map $P\colon X\times I\to\Sigma$ such that the
set $\Lambda=\{\xi:P(\xi)\neq Q'(J(\xi))\}$ has the measure $m(\Lambda)<10^{-4}$.

*The exceptional null sets.* For almost every $\xi=(x,z)$ the following statements hold.

- (i) $J(K^t\xi)=K'^tJ(\xi)$ for all $t\in\mathbb{Z}$.
- (ii) There is a number $k_0$ such that for all $k\geq k_0$ at most $2\cdot10^{-4}k$ of the integers $t\in[0,k)$ satisfy
  $K^t\xi\in\Lambda$, and at most $2\cdot10^{-4}k$ of them satisfy $K^{-t}\xi\in\Lambda$.
- (iii) For all large $n$ we have $x\in A_n$, $y\in A_n'$, $p_n(x)\geq e_nh_n$, and $p_n(y)\geq e_nh_n$.
- (iv) For all large $n$ no pair $(d,f')$ matches $\xi$ in the sense of {prf:ref}`lem-displaced-blocks-rarely-match`, for the map $P$.

Indeed, (i) follows from {prf:ref}`cor-factor-maps-of-maps-and-actions`(2). The map $K$ is ergodic by
{prf:ref}`thm-nested-block-skew-products-are-kolmogorov`(1), so for almost every $\xi$ the frequency of the visits of $K^t\xi$ to $\Lambda$
for $t\in[0,k)$ converges to $m(\Lambda)$ by {prf:ref}`thm-birkhoff-theorem-for-ergodic-maps`, and by
{prf:ref}`prop-averages-in-both-directions` the frequency of the visits of $K^{-t}\xi$ has the same limit. This gives (ii). By
{prf:ref}`prop-law-of-the-nested-block-shift`(1) and {prf:ref}`lem-sizes-of-nested-blocks`(2) the probability that $x\notin A_n$ or
$p_n(x)<e_nh_n$ is at most

$$
(1-\gamma_n)+\frac{e_nh_n+1}{h_n}\leq2^{-n-20}+e_n+\frac1{h_n},
$$

and these numbers have a finite sum by {prf:ref}`lem-sizes-of-nested-blocks`(1). The same bound holds for $y$, because $J$ preserves the
measure and the law of $p_n$ on $A_n'$ does not depend on the shift laws and the noise. So (iii) follows from
{prf:ref}`thm-borel-cantelli`(1), and (iv) follows from the same theorem and from {prf:ref}`lem-displaced-blocks-rarely-match`.

*Alignment of the blocks.* Let $\xi$ be a point with (i)–(iv), and let $n>q$ be so large that (iii) and (iv) hold for $n$. Put $h=h_{n-1}$,
$d=p_n(x)-p_n(y)$, $f=F_n(x)$, and $f'=F_n(y)$. If we count the sites from the start $-p_n(x)$ of the $n$-block of $x$ that contains $0$,
then this block is $[0,h_n)$, and the $n$-block of $y$ that contains $0$ is $[d,d+h_n)$. The intersection of the two blocks contains the
site $0$ and all sites $t$ with $-\min\{p_n(x),p_n(y)\}\leq t\leq0$. So it has $\kappa=h_n-|d|\geq e_nh_n$ elements. We apply (ii) to the
set of the sites $t\geq0$ of the intersection and to the set of its sites $t\leq0$; if one of these sets has fewer than $k_0$ elements, then
it contributes fewer than $k_0$ sites. So at most

$$
2k_0+1+2\cdot10^{-4}\kappa
$$ (eq-errors-on-the-overlap)

sites $t$ of the intersection satisfy $K^t\xi\in\Lambda$. By {eq}`eq-recalled-consequences` we have $\kappa\geq100e_n^{-2}$, so for all
large $n$ this number is less than $10^{-3}\kappa$.

Suppose that $|d+f'-f|>\frac35h$. Then $(d,f')$ is one of the pairs of {prf:ref}`lem-displaced-blocks-rarely-match`. We use the notation of
{prf:ref}`lem-children-of-displaced-blocks`. By (iv) there are more than $M/2$ indices $i\in\mathcal{I}$ for which $r_i$ is not a close
position for $W_i$. Let $i$ be one of them, and let $j=j(i)$. The interval $J_j'$ is the $j$th child of the $n$-block of $y$, if the sites
are counted as above. Let $\tau'\in\mathcal{T}_{n-1}$ be the tree of this child. For $s\in[0,h)\cap[r_i,r_i+h)$ let
$t=a_i-p_n(x)+s=a_j'-p_n(x)+(s-r_i)$. By (i) and {eq}`eq-marker-along-a-block`,

$$
P(K^t\xi)=W_i(s),\qquad Q'(J(K^t\xi))=Q'(K'^tJ(\xi))=W_{\tau'}(s-r_i).
$$

Since $|r_i|\leq\frac35h$ and $r_i$ is not a close position for $W_i$, the two values are different for more than $h/100$ elements $s$. So
more than $h/100$ sites $t$ of the child with the index $i$ satisfy $K^t\xi\in\Lambda$. The children with indices in $\mathcal{I}$ are
disjoint and lie in the intersection of the two $n$-blocks. So more than

$$
\frac M2\cdot\frac h{100}=\frac{Mh}{200}\geq\frac{19}{4000}\kappa>4\cdot10^{-3}\kappa
$$

sites $t$ of the intersection satisfy $K^t\xi\in\Lambda$. For all large $n$ this contradicts the bound $10^{-3}\kappa$. Hence
$|d+f'-f|\leq\frac35h$ for all large $n$. This is the last inequality of the proposition, and by {eq}`eq-recalled-parameter-inequalities` it
gives $|d|\leq\frac35h+n<2h=D_n$.

*Equality of the indices.* Let $n\geq2$ be so large that these inequalities hold for $n$ and for $n-1$ and that $x\in A_{n-1}$ and $y\in
A_{n-1}'$. Let $i=i_n(x)$ and $j=i_n(y)$. By the recursion for the positions in {prf:ref}`prop-rooted-codes-of-block-hierarchies`(4),

$$
p_{n-1}(x)-p_{n-1}(y)=\big(d+f'-f\big)+(j-i)H_n+u_{n,j}-u_{n,i}.
$$

If $j\neq i$, then the absolute value of the right side is at least $H_n-s_n-\frac35h=\frac25h_{n-1}$. The left side is less than
$D_{n-1}=2h_{n-2}\leq2h_{n-1}/N_{n-1}<\frac25h_{n-1}$ in absolute value. This is a contradiction, so $i=j$.
:::

(sec-recovered-factor-map)=
## The factor map between the fibres

For all large $n$ the points $x$ and $y$ of {prf:ref}`prop-factor-maps-align-nested-blocks` lie in children with the same index. If the two
data have the same bits, then the sums of bits of $x$ and $y$ grow in the same way, and the labels of their large blocks can be compared.

:::{prf:lemma} Labels along an orbit
:label: lem-labels-along-an-orbit

Let nested-block data be given, let $T$ be an automorphism of a standard probability space $(I,\lambda)$, and for $n\geq0$ let
$z_n(x,z)=T^{-B_n(x)}z$ for $(x,z)\in X\times I$.

1. The map $z_n\colon X\times I\to I$ preserves the measure: the image of $\mu\otimes\lambda$ under $z_n$ is $\lambda$.
1. Let $x\in X$, $z\in I$, and $t\in\mathbb{Z}$. For all $n$ such that $0$ and $t$ lie in one $n$-block of $x$, and hence for all large $n$,
   we have $z_n(K_T^t(x,z))=z_n(x,z)$.
:::

:::{prf:proof}
(1) The function $B_n$ is measurable, and for every $x$ the map $z\mapsto T^{-B_n(x)}z$ preserves $\lambda$. So the claim follows from
{prf:ref}`thm-tonelli`.

(2) If $0$ and $t$ lie in one $n$-block of $x$, then $c^{(t)}(x)=B_n(S^tx)-B_n(x)$ by {prf:ref}`prop-values-of-the-nested-block-cocycle`. By
{prf:ref}`prop-skew-product-preserves-the-measure`(4), $K_T^t(x,z)=(S^tx,T^{c^{(t)}(x)}z)$, so
$z_n(K_T^t(x,z))=T^{-B_n(S^tx)+c^{(t)}(x)}z=T^{-B_n(x)}z$. By {prf:ref}`prop-rooted-codes-of-block-hierarchies`(3) the sites $0$ and $t$ lie
in one $n$-block of $x$ for all large $n$.
:::

:::{prf:lemma} Common bits and the transfer function
:label: lem-balanced-block-assignments

Let two nested-block data with common bits be given; the bits may be arbitrary balanced bits. Let $T$ be an ergodic automorphism of a
standard probability space $(I,\lambda)$, let $U$ be an automorphism of a standard probability space $(I',\lambda')$, and let $J$ be a
factor map from $K_T$ to $K_U'$. We write $(y,w)=J(x,z)$.

1. For almost every $(x,z)\in X\times I$ the sequence of the integers $B_n'(y)-B_n(x)$ is constant from some $n$ on. Let $C_J(x,z)$ be its
   limit, and let $C_J(x,z)=0$ if the sequence is not eventually constant. The function $C_J\colon X\times I\to\mathbb{Z}$ is measurable. It
   is the *transfer function* of $J$.
1. For almost every $(x,z)$ we have $c'(y)-c(x)=C_J(K_T(x,z))-C_J(x,z)$.
:::

:::{prf:proof}
(1) Let $(x,z)$ be a point with the property in {prf:ref}`prop-factor-maps-align-nested-blocks`, and let $n$ be large. Since $x\in A_{n-1}$
and $y\in A_{n-1}'$, the definition of the sums of bits gives

$$
B_n(x)-B_{n-1}(x)=b_n(i_n(x))=b_n(i_n(y))=B_n'(y)-B_{n-1}'(y),
$$

because the data have the same bits. So $B_n'(y)-B_n(x)=B_{n-1}'(y)-B_{n-1}(x)$ for all large $n$. The functions $(x,z)\mapsto
B_n'(y)-B_n(x)$ are measurable, and so are the set on which they are eventually constant and the limit on this set.

(2) For almost every $\xi=(x,z)$ the statement (1) holds at $\xi$ and at $K_T\xi$, and $J(K_T\xi)=K_U'J(\xi)$. The first coordinates of
$K_T\xi$ and of $J(K_T\xi)$ are $Sx$ and $S'y$. So for all large $n$

$$
C_J(K_T\xi)-C_J(\xi)=\big(B_n'(S'y)-B_n'(y)\big)-\big(B_n(Sx)-B_n(x)\big),
$$

and by {prf:ref}`prop-values-of-the-nested-block-cocycle`, with $t=1$, the right side is $c'(y)-c(x)$ for all large $n$.
:::

:::{prf:theorem} Recovery of a factor map
:label: thm-recovered-factor-map

Let two nested-block data with common bits be given, let $T$ be an ergodic automorphism of a standard probability space $(I,\lambda)$, and
let $U$ be an automorphism of a standard probability space $(I',\lambda')$. For $n\geq0$ let $z_n(x,z)=T^{-B_n(x)}z$ on $X\times I$ and
$z_n'(y,w)=U^{-B_n'(y)}w$ on $X'\times I'$; these are the functions of {prf:ref}`lem-labels-along-an-orbit` for the two data.

1. For every factor map $J$ from $K_T$ to $K_U'$ there is a measurable map $\psi_J\colon I\to I'$ such that, for almost every $(x,z)\in
   X\times I$ and for all large $n$,

   $$
     z_n'\big(J(x,z)\big)=\psi_J\big(z_n(x,z)\big).
   $$ (eq-recovered-map-and-labels)

   Any two measurable maps with this property are equal almost everywhere. The map $\psi_J$ is a factor map from $T$ to $U$; in particular
   $U$ is ergodic. If $C_J$ is the transfer function of $J$ ({prf:ref}`lem-balanced-block-assignments`), then for almost every $(x,z)$, with
   $(y,w)=J(x,z)$,

   $$
     U^{-l-C_J(x,z)}w=\psi_J\big(T^{-l}z\big)\qquad\text{for all }l\in\mathbb{Z}.
   $$ (eq-recovered-map-and-transfer-function)
1. Let third nested-block data be given that have common bits with the other two, let $V$ be an automorphism of a standard probability
   space, let $K_V''$ be its nested-block skew product for the third data, and let $H$ be a factor map from $K_U'$ to $K_V''$. Then
   $\psi_{H\circ J}=\psi_H\circ\psi_J$ almost everywhere. If $J^{-}$ is a factor map from $K_U'$ to $K_T$ with $J^{-}(J(\xi))=\xi$ for
   almost every $\xi$ and $J(J^{-}(\eta))=\eta$ for almost every $\eta$, then $\psi_{J^{-}}(\psi_J(z))=z$ for almost every $z\in I$ and
   $\psi_J(\psi_{J^{-}}(w))=w$ for almost every $w\in I'$. So $T$ and $U$ are isomorphic modulo null sets if $K_T$ and $K_U'$ are.
1. Let the two data be equal. For every factor map $\psi$ from $T$ to $U$ the map $\mathrm{id}_X\times\psi$, which sends $(x,z)$ to
   $(x,\psi(z))$, is a factor map from $K_T$ to $K_U$, and $\psi_{\mathrm{id}_X\times\psi}=\psi$ almost everywhere. For $t\in\mathbb{Z}$ the
   power $K_T^t$ is a factor map from $K_T$ to $K_T$, and $\psi_{K_T^t}$ is the identity almost everywhere.
1. Let the two data be equal. Then $U$ is a factor of $T$ if and only if $K_U$ is a factor of $K_T$, and $T$ and $U$ are isomorphic modulo
   null sets if and only if $K_T$ and $K_U$ are.
:::

:::{prf:proof}
Let $m=\mu\otimes\lambda$, and write $\xi=(x,z)$ and $J(\xi)=(y,w)$.

(1) *An invariant function.* Let $C=C_J$. On $X\times I\times\mathbb{Z}$, with the product of $m$ and the counting measure, consider the
automorphism $\widehat K$ and the measurable map $g$ into $I'$ with

$$
\widehat K(\xi,l)=(K_T\xi,l+c(x)),\qquad g(\xi,l)=U^{-l-C(\xi)}w .
$$

For almost every $\xi$ we have $J(K_T\xi)=K_U'J(\xi)=(S'y,U^{c'(y)}w)$. So by {prf:ref}`lem-balanced-block-assignments`(2), for almost every
$\xi$ and all $l$,

$$
g(\widehat K(\xi,l))=U^{-l-c(x)-C(K_T\xi)}U^{c'(y)}w=U^{-l-C(\xi)}w=g(\xi,l).
$$

*Its values depend only on $T^{-l}z$.* The powers of $\widehat K$ form the action in {prf:ref}`cor-counting-extension-of-a-skew-product`(1)
for the groups $G=\Gamma=\mathbb{Z}$, the action of $G$ on $X$ by the powers of $S$, the strict cocycle $(t,x)\mapsto c^{(t)}(x)$
({prf:ref}`prop-cocycles-of-one-automorphism`(2)), and the action of $\Gamma$ on $I$ by the powers of $T$. The counting extension of the
action on $X$ is ergodic by {prf:ref}`lem-counting-extension-of-the-nested-block-shift`(1) and {prf:ref}`thm-one-ergodic-element`. For every
measurable set $D'\subseteq I'$ the set $g^{-1}(D')$ is almost invariant under the powers of $\widehat K$. So by
{prf:ref}`cor-counting-extension-of-a-skew-product`(2) there is a measurable set $D\subseteq I$ such that, for almost every $(x,z)$ and all
$l\in\mathbb{Z}$,

$$
g(x,z,l)\in D'\iff T^{-l}z\in D .
$$

By {prf:ref}`prop-countably-generated` there is a sequence $D_1',D_2',\dots$ of measurable subsets of $I'$ that separates the points of
$I'$. Let $D_1,D_2,\dots$ be the corresponding subsets of $I$. By {prf:ref}`prop-null-sets-in-products`(2), applied to the case $l=0$, there
is a point $x_0\in X$ such that for almost every $z\in I$ and all $k$ we have $g(x_0,z,0)\in D_k'$ if and only if $z\in D_k$. Let
$\psi(z)=g(x_0,z,0)$. This is a measurable map $\psi\colon I\to I'$, and $\psi(z)\in D_k'$ holds if and only if $z\in D_k$, for all $k$ and
all $z$ outside a null set $N$. For almost every $z$ no point $T^{-l}z$ with $l\in\mathbb{Z}$ belongs to $N$. So for almost every $(x,z)$
and all $l$ and $k$

$$
g(x,z,l)\in D_k'\iff T^{-l}z\in D_k\iff\psi(T^{-l}z)\in D_k'.
$$

Since the sets $D_k'$ separate points, $g(x,z,l)=\psi(T^{-l}z)$. This is {eq}`eq-recovered-map-and-transfer-function` for $\psi_J=\psi$.

*The labels.* For almost every $\xi$ we have $B_n'(y)=B_n(x)+C(\xi)$ for all large $n$. For such $n$ we put $l=B_n(x)$ in
{eq}`eq-recovered-map-and-transfer-function` and obtain

$$
z_n'(J(\xi))=U^{-B_n'(y)}w=U^{-B_n(x)-C(\xi)}w=\psi\big(T^{-B_n(x)}z\big)=\psi(z_n(\xi)).
$$

*Uniqueness.* Let $\psi$ and $\psi^{*}$ be measurable maps with {eq}`eq-recovered-map-and-labels`. The sets
$\{\xi:\psi(z_n(\xi))\neq\psi^{*}(z_n(\xi))\}$ have the measure $\lambda(\{\psi\neq\psi^{*}\})$ for every $n$ by
{prf:ref}`lem-labels-along-an-orbit`(1). Almost every $\xi$ belongs to only finitely many of them, so their measures tend to $0$. Hence
$\lambda(\{\psi\neq\psi^{*}\})=0$.

*Factor map.* For $l=0$ and $l=-1$ equation {eq}`eq-recovered-map-and-transfer-function` says that $U^{-C(\xi)}w=\psi(z)$ and
$U^{1-C(\xi)}w=\psi(Tz)$. So $\psi(Tz)=U\psi(z)$ for almost every $z$. Let $D'\subseteq I'$ be measurable. By
{prf:ref}`lem-labels-along-an-orbit`(1), for $T$ and for $U$, and since $J$ preserves the measure,

$$
\begin{aligned}
\lambda(\psi^{-1}(D'))&=m\big(\{\xi:\psi(z_n(\xi))\in D'\}\big),\\
\lambda'(D')&=m\big(\{\xi:z_n'(J(\xi))\in D'\}\big)
\end{aligned}
$$

for every $n$. By {eq}`eq-recovered-map-and-labels` the difference of the two measures tends to $0$ for $n\to\infty$. So
$\lambda(\psi^{-1}(D'))=\lambda'(D')$, and $\psi$ is a factor map from $T$ to $U$. Then $U$ is ergodic by
{prf:ref}`prop-factors-of-ergodic-maps`(1).

(2) By (1) the automorphism $U$ is ergodic, so $\psi_H$ is defined, and $H\circ J$ is a factor map from $K_T$ to $K_V''$. For almost every
$\eta\in X'\times I'$ we have $z_n''(H(\eta))=\psi_H(z_n'(\eta))$ for all large $n$. Since $J$ preserves the measure, this holds for
$\eta=J(\xi)$ for almost every $\xi$. So for almost every $\xi$ and all large $n$

$$
z_n''\big(H(J(\xi))\big)=\psi_H\big(z_n'(J(\xi))\big)=\psi_H\big(\psi_J(z_n(\xi))\big),
$$

and the uniqueness in (1) gives $\psi_{H\circ J}=\psi_H\circ\psi_J$. By {eq}`eq-recovered-map-and-labels` the class of $\psi_J$ depends only
on the class of $J$, and for the identity of $X\times I$ the identity of $I$ has the property {eq}`eq-recovered-map-and-labels`. So
$\psi_{J^{-}}\circ\psi_J=\psi_{J^{-}\circ J}$ and $\psi_J\circ\psi_{J^{-}}=\psi_{J\circ J^{-}}$ are equal to the identity almost everywhere.
If $K_T$ and $K_U'$ are isomorphic modulo null sets, then there are $J$ and $J^{-}$ of this kind by
{prf:ref}`thm-isomorphism-by-almost-inverse-maps`; that $J^{-}$ is a factor map from $K_U'$ to $K_T$ follows from

$$
J^{-}(K_U'\eta)=J^{-}\big(K_U'J(J^{-}(\eta))\big)=J^{-}\big(J(K_TJ^{-}(\eta))\big)=K_TJ^{-}(\eta)
$$

for almost every $\eta$. By the same theorem $\psi_J$ gives an isomorphism from $T$ to $U$.

(3) By {prf:ref}`prop-factor-maps-of-skew-products`(2) the map $J=\mathrm{id}_X\times\psi$ is a factor map from $K_T$ to $K_U$. By
{prf:ref}`cor-factor-maps-of-maps-and-actions`(2), for almost every $z$ we have $U^k\psi(z)=\psi(T^kz)$ for all $k\in\mathbb{Z}$. So for
almost every $\xi=(x,z)$ and all $n$

$$
z_n(J(\xi))=U^{-B_n(x)}\psi(z)=\psi\big(T^{-B_n(x)}z\big)=\psi(z_n(\xi)),
$$

where $z_n$ on the left side is the function for $U$. By the uniqueness in (1), $\psi_J=\psi$. The power $K_T^t$ preserves $m$ and commutes
with $K_T$. By {prf:ref}`lem-labels-along-an-orbit`(2), $z_n(K_T^t\xi)=z_n(\xi)$ for all large $n$, so the identity of $I$ has the property
{eq}`eq-recovered-map-and-labels` for $J=K_T^t$.

(4) If $\psi$ is a factor map from $T$ to $U$, then $\mathrm{id}_X\times\psi$ is one from $K_T$ to $K_U$ by (3), and if $T$ and $U$ are
isomorphic modulo null sets, then so are $K_T$ and $K_U$ by {prf:ref}`prop-factor-maps-of-skew-products`(2). The converse statements are (1)
and (2).
:::

The proof shows how $T$ is found in $K_T$. The function $(x,z,l)\mapsto T^{-l}z$ on the extension $X\times I\times\mathbb{Z}$ of $K_T$
generates the invariant sets of this extension, up to null sets, and the translation of the third coordinate by $-1$ acts on it as $T$. In
general $T$ is not a factor of $K_T$ itself. For example, if $T$ has the entropy $0$ and $\lambda$ is not concentrated at one point, then
$T$ is not a factor of any K-automorphism ({prf:ref}`cor-factors-of-kolmogorov-automorphisms`(1)).

The two data in {prf:ref}`thm-recovered-factor-map` may have different shift laws and different noise, but their bits must be the same. If
all bits are exchanged, then $K_T$ becomes the skew product of $T^{-1}$.

:::{prf:proposition} Exchange of the bits
:label: prop-complemented-block-assignments

Let nested-block data with the balanced bits $b_n$ be given, and consider also the data with the balanced bits $1-b_n$ and with the same
parameters, shift laws, and noise space. The two data have the same nested-block shift $S$ on $(X,\mu)$. Let $c$ and $\bar c$ be their
cocycles, and for an automorphism $T$ let $K_T$ and $\overline K_T$ be their nested-block skew products. For $x\in X$ let $r(x)$ be the
least level of a block of $x$ that contains $0$.

1. For every $x\in X$ we have $c(x)+\bar c(x)=r(x)-r(Sx)$. For every automorphism $T$ of a standard probability space $(I,\lambda)$ the map
   $\Theta(x,z)=(x,T^{r(x)}z)$ is an isomorphism modulo null sets from $K_T$ to $\overline K_{T^{-1}}$.
1. Let $T$ be an ergodic automorphism and $U$ an automorphism of standard probability spaces. Then $K_T$ and $\overline K_U$ are isomorphic
   modulo null sets if and only if $U$ and $T^{-1}$ are, and $\overline K_U$ is a factor of $K_T$ if and only if $U$ is a factor of
   $T^{-1}$.
1. Let $(I,\lambda)$ be a standard probability space whose measure is atomless. There is an ergodic automorphism $T$ of $(I,\lambda)$ such
   that $K_T$ and $\overline K_T$ are not isomorphic modulo null sets.
:::

:::{prf:proof}
(1) The definition of the nested-block shift does not use the bits. Let $\overline B_n$ be the sums of the bits $1-b_n$. For $n\geq r(x)$

$$
\overline B_n(x)=\sum_{j=r(x)+1}^n\big(1-b_j(i_j(x))\big)=n-r(x)-B_n(x).
$$

Let $0$ and $1$ lie in one $n$-block of $x$. Then $n\geq r(x)$ and $n\geq r(Sx)$, and by {prf:ref}`prop-values-of-the-nested-block-cocycle`

$$
\begin{aligned}
\bar c(x)&=\overline B_n(Sx)-\overline B_n(x)\\
&=r(x)-r(Sx)-\big(B_n(Sx)-B_n(x)\big)=r(x)-r(Sx)-c(x).
\end{aligned}
$$

The second statement is {prf:ref}`prop-cohomologous-functions-give-isomorphic-skew-products`(3) with $f=c$, $f'=\bar c$, and the function
$r$ in the place of $b$.

(2) The automorphism $T^{-1}$ is ergodic, because $T$ and $T^{-1}$ have the same almost invariant sets. By (1), $K_T$ can be replaced by
$\overline K_{T^{-1}}$ in both statements. So they follow from {prf:ref}`thm-recovered-factor-map`(4) for the data with the bits $1-b_n$.

(3) Let $t$ be the set of the finite sequences in $\mathbb{N}$ that are empty or have at most $s_0+1$ terms, where $s_0$ is the first term.
It is a tree on $\mathbb{N}$ of unbounded height, since it contains sequences of every finite length, and it has no infinite branch. By
{prf:ref}`thm-tree-of-ergodic-automorphisms`(1) there is an ergodic automorphism $T$ of $(I,\lambda)$ that is not isomorphic to $T^{-1}$. By
(2), with $U=T$, the maps $K_T$ and $\overline K_T$ are not isomorphic.
:::

(sec-centralisers-of-nested-block-skew-products)=
## Centralisers

The *centraliser* of an automorphism $T$ of a standard probability space $(Y,\nu)$ is the group
$C(T)=\{\eta\in\operatorname{Aut}(Y,\nu):\eta T=T\eta\}$. It is a closed subgroup of $\operatorname{Aut}(Y,\nu)$, and so it is a Polish
group ({prf:ref}`prop-centralisers-are-closed`(1)). The elements of $C(T)$ are the classes, for equality almost everywhere, of the factor
maps from $T$ to $T$ that are invertible modulo null sets.

:::{prf:corollary} Centralisers of nested-block skew products
:label: cor-centralisers-of-nested-block-skew-products

Let nested-block data be given, let $T$ be an ergodic automorphism of a standard probability space $(I,\lambda)$, and let
$C(T)\subseteq\operatorname{Aut}(I,\lambda)$ and $C(K_T)\subseteq\operatorname{Aut}(X\times I,\mu\otimes\lambda)$ be the centralisers of $T$
and of $K_T$, which are Polish groups.

1. For $J\in C(K_T)$ the map $\psi_J$ of {prf:ref}`thm-recovered-factor-map` is an element of $C(T)$, and $J\mapsto\psi_J$ is a continuous
   and surjective homomorphism $C(K_T)\to C(T)$. It maps $K_T$ to the identity.
1. The map $\psi\mapsto\mathrm{id}_X\times\psi$ is a continuous homomorphism $C(T)\to C(K_T)$ with a closed image, and
   $\psi_{\mathrm{id}_X\times\psi}=\psi$ for every $\psi\in C(T)$.
1. Let $N$ be the kernel of the homomorphism in (1). It is a closed normal subgroup of $C(K_T)$ that contains all limits of powers of $K_T$,
   and $(R,\psi)\mapsto R\circ(\mathrm{id}_X\times\psi)$ is a homeomorphism from $N\times C(T)$ onto $C(K_T)$. In particular, if $T$ is not
   the identity almost everywhere, then $\mathrm{id}_X\times T$ commutes with $K_T$ and is not a limit of powers of $K_T$ in the weak
   topology.
:::

:::{prf:proof}
(1) An element $J$ of $C(K_T)$ and its inverse are factor maps from $K_T$ to $K_T$. So $\psi_J$ is an element of
$\operatorname{Aut}(I,\lambda)$ with the inverse $\psi_{J^{-1}}$ by {prf:ref}`thm-recovered-factor-map`(2), it commutes with $T$, and
$\psi_{HJ}=\psi_H\psi_J$ for $H,J\in C(K_T)$. The map is surjective, and $\psi_{K_T}$ is the identity, by
{prf:ref}`thm-recovered-factor-map`(3).

For the continuity let $m=\mu\otimes\lambda$, let $D,E\subseteq I$ be measurable, and for $n\geq0$ let

$$
\begin{aligned}
\alpha_n(J)&=m\big(J^{-1}(\{z_n\in D\})\cap\{z_n\in E\}\big)\\
&=m\big(\{\xi:z_n(J(\xi))\in D,\ z_n(\xi)\in E\}\big).
\end{aligned}
$$

The map $J\mapsto J^{-1}(M)$ from $C(K_T)$ to $\mathrm{MALG}_m$ is continuous for every measurable set $M\subseteq X\times I$
({prf:ref}`prop-convergence-of-automorphisms`), and the intersection and the measure are continuous on $\mathrm{MALG}_m$
({prf:ref}`prop-properties-of-the-measure-algebra`(1)). So $\alpha_n$ is a continuous function on $C(K_T)$. For almost every $\xi$ we have
$z_n(J(\xi))=\psi_J(z_n(\xi))$ for all large $n$, and $z_n$ preserves the measure by {prf:ref}`lem-labels-along-an-orbit`(1). Therefore

$$
\lim_{n\to\infty}\alpha_n(J)=\lim_{n\to\infty}m\big(\{\xi:\psi_J(z_n(\xi))\in D,\ z_n(\xi)\in E\}\big)=\lambda\big(\psi_J^{-1}(D)\cap E\big).
$$

So $J\mapsto\lambda(\psi_J^{-1}(D)\cap E)=\lambda(\psi_J(E)\cap D)$ is a Borel function on $C(K_T)$.

Let $\mathcal{D}$ be a countable family of measurable sets that is dense in $\mathrm{MALG}_\lambda$; it exists by
{prf:ref}`prop-properties-of-the-measure-algebra`(1). By condition (d) of {prf:ref}`prop-convergence-of-automorphisms`, for the sets of
$\mathcal{D}$, the weak topology of $\operatorname{Aut}(I,\lambda)$ is the coarsest topology for which the countably many functions
$\eta\mapsto\lambda(\eta(E)\cap D)$ with $D,E\in\mathcal{D}$ are continuous. So every open subset of $\operatorname{Aut}(I,\lambda)$ is a
countable union of finite intersections of preimages of open intervals under these functions, and its preimage under $J\mapsto\psi_J$ is a
Borel set. Hence $J\mapsto\psi_J$ is a Borel homomorphism between Polish groups, and it is continuous by
{prf:ref}`thm-automatic-continuity`.

(2) By {prf:ref}`thm-recovered-factor-map`(3) the map $\mathrm{id}_X\times\psi$ belongs to $C(K_T)$ for $\psi\in C(T)$, and
$\psi_{\mathrm{id}_X\times\psi}=\psi$. The map $\eta\mapsto\mathrm{id}_X\times\eta$ is an isomorphism of topological groups from
$\operatorname{Aut}(I,\lambda)$ onto a closed subgroup of $\operatorname{Aut}(X\times I,m)$
({prf:ref}`prop-automorphisms-of-a-product-with-a-fixed-factor`(1)), and it maps the closed set $C(T)$ onto a closed set.

(3) By (1) the kernel $N$ is a closed normal subgroup that contains the powers of $K_T$, so it contains their limits. The map
$(R,\psi)\mapsto R\circ(\mathrm{id}_X\times\psi)$ is continuous, and by (1) and (2)
$J\mapsto(J\circ(\mathrm{id}_X\times\psi_J)^{-1},\psi_J)$ is a continuous inverse of it. If $T$ is not the identity, then
$\psi_{\mathrm{id}_X\times T}=T$ shows that $\mathrm{id}_X\times T\notin N$.
:::

(sec-reduction-to-kolmogorov-automorphisms)=
## Reduction to K-automorphisms

The dependence of $K_T$ on $T$ is continuous, and $T$ can also be read off from $K_T$ in a much more elementary way than in
{prf:ref}`thm-recovered-factor-map`, if the coordinates of the space $X\times I$ are known: there is a power of $K_T$ that acts on a part of
$X\times I$ as $T$ in the second coordinate.

:::{prf:proposition} The nested-block skew product as an embedding
:label: prop-nested-block-map-is-an-embedding

Let nested-block data be given, and let $(I,\lambda)$ be a standard probability space. The map $T\mapsto K_T$ is well defined on classes of
automorphisms for equality almost everywhere, and it is a homeomorphism from $\operatorname{Aut}(I,\lambda)$ onto a closed subset of
$\operatorname{Aut}(X\times I,\mu\otimes\lambda)$. It restricts to a homeomorphism from the space $\operatorname{Erg}(I,\lambda)$ of the
ergodic automorphisms onto a closed subset of the space $\operatorname{Erg}(X\times I,\mu\otimes\lambda)$.
:::

:::{prf:proof}
Let $m=\mu\otimes\lambda$. Every element of $\operatorname{Aut}(I,\lambda)$ is given by an automorphism
({prf:ref}`prop-automorphisms-are-given-by-borel-isomorphisms`). If $T$ and $T_1$ are equal almost everywhere, then so are $T^l$ and $T_1^l$
for every $l\in\mathbb{Z}$, and $K_T=K_{T_1}$ almost everywhere by {prf:ref}`prop-null-sets-in-products`(1). All spaces in the proposition
are metrizable by {prf:ref}`thm-automorphism-group-is-polish`(1), so it is enough to consider sequences. If $T_k\to T$ in
$\operatorname{Aut}(I,\lambda)$, then $\lambda(T_k(B)\mathbin{\triangle}T(B))\to0$ for every measurable set $B\subseteq I$
({prf:ref}`prop-convergence-of-automorphisms`), and $m(K_{T_k}(E)\mathbin{\triangle}K_T(E))\to0$ for every measurable set $E\subseteq
X\times I$ by {prf:ref}`prop-continuity-of-skew-products-in-the-fibre-map`(3). So $K_{T_k}\to K_T$, and the map is continuous.

By {prf:ref}`lem-counting-extension-of-the-nested-block-shift`(2) there are an integer $d\neq0$ and a measurable set $E\subseteq X$ with
$\mu(E)>0$ and $c^{(d)}(x)=1$ for all $x\in E$. Since $K_T^d(x,z)=(S^dx,T^{c^{(d)}(x)}z)$, we have for every measurable set $D\subseteq I$

$$
K_T^d(E\times D)=S^d(E)\times T(D),\qquad K_T^{-d}\big(S^d(E)\times D\big)=E\times T^{-1}(D).
$$ (eq-power-that-acts-as-the-fibre-map)

The measure of $S^d(E)$ is $\mu(E)$. So for all $T,U\in\operatorname{Aut}(I,\lambda)$

$$
\begin{aligned}
m\big(K_T^d(E\times D)\mathbin{\triangle}K_U^d(E\times D)\big)&=\mu(E)\,\lambda\big(T(D)\mathbin{\triangle}U(D)\big),\\
m\big(K_T^{-d}(S^d(E)\times D)\mathbin{\triangle}K_U^{-d}(S^d(E)\times D)\big)&=\mu(E)\,\lambda\big(T^{-1}(D)\mathbin{\triangle}U^{-1}(D)\big).
\end{aligned}
$$ (eq-distances-in-the-fibre)

If $K_T=K_U$ almost everywhere, then $T(D)=U(D)$ almost everywhere for every $D$, and $T=U$ almost everywhere, since these sets determine
the elements of $\operatorname{Aut}(I,\lambda)$ ({prf:ref}`thm-automorphism-group-is-polish`(3)). So the map is injective.

Now let $(T_k)$ be a sequence in $\operatorname{Aut}(I,\lambda)$ such that $(K_{T_k})$ converges in $\operatorname{Aut}(X\times I,m)$. Then
$(K_{T_k}^d)$ and $(K_{T_k}^{-d})$ converge as well, since $\operatorname{Aut}(X\times I,m)$ is a topological group. By
{eq}`eq-distances-in-the-fibre` the sequences $(T_k(D))$ and $(T_k^{-1}(D))$ are Cauchy sequences in $\mathrm{MALG}_\lambda$ for every
measurable set $D\subseteq I$. By {prf:ref}`prop-cauchy-criterion-for-automorphisms` the sequence $(T_k)$ converges to some
$T\in\operatorname{Aut}(I,\lambda)$, and then $K_{T_k}\to K_T$. This shows that the image is closed. If the limit of $(K_{T_k})$ is
$K_{T'}$, then $K_{T'}=K_T$, so $T'=T$ and $T_k\to T'$. Hence the inverse map is continuous on the image.

By {prf:ref}`thm-nested-block-skew-products-are-kolmogorov`(1), $K_T$ is ergodic if and only if $T$ is. So the image of
$\operatorname{Erg}(I,\lambda)$ is the intersection of the closed image of $\operatorname{Aut}(I,\lambda)$ with $\operatorname{Erg}(X\times
I,m)$.
:::

:::{prf:theorem} Reduction of ergodic automorphisms to K-automorphisms
:label: thm-kolmogorov-reduction-of-ergodic-automorphisms

Let $(I,\lambda)$ be a standard probability space whose measure is atomless, and let $a\in(0,\infty]$. There is a map
$\Phi\colon\operatorname{Aut}(I,\lambda)\to\operatorname{Aut}(I,\lambda)$ with the following properties.

1. The map $\Phi$ is a homeomorphism from $\operatorname{Aut}(I,\lambda)$ onto a closed subset of $\operatorname{Aut}(I,\lambda)$. For every
   $T$ the automorphism $\Phi(T)$ has the entropy $a$, and it is ergodic if and only if $T$ is. So $\Phi$ restricts to a homeomorphism from
   the Polish space $\operatorname{Erg}(I,\lambda)$ of the ergodic automorphisms onto a closed subset of $\operatorname{Erg}(I,\lambda)$.
1. If $T$ is ergodic, then $\Phi(T)$ is a K-automorphism.
1. Let $T$ be ergodic, and let $U\in\operatorname{Aut}(I,\lambda)$. Then $\Phi(T)$ and $\Phi(U)$ are isomorphic modulo null sets if and only
   if $T$ and $U$ are, and $\Phi(U)$ is a factor of $\Phi(T)$ if and only if $U$ is a factor of $T$.
1. Let $T$ be ergodic. There are a continuous surjective homomorphism $C(\Phi(T))\to C(T)$ between the centralisers in
   $\operatorname{Aut}(I,\lambda)$, which maps $\Phi(T)$ to the identity, and a continuous homomorphism $C(T)\to C(\Phi(T))$ such that the
   composition $C(T)\to C(\Phi(T))\to C(T)$ is the identity.
:::

:::{prf:proof}
*The definition of* $\Phi$. By {prf:ref}`lem-nested-block-parameters-exist` there is a system of nested-block parameters with $h_0>2/a$,
where $2/\infty=0$. We take the uniform shift laws and the bits by halves, and by {prf:ref}`prop-entropy-of-nested-block-skew-products`(3)
there is a noise space such that $K_T$ has the entropy $a$ for every $T\in\operatorname{Aut}(I,\lambda)$. Let $S$ on $(X,\mu)$ be the
nested-block shift for these data. The measure $m=\mu\otimes\lambda$ is atomless by {prf:ref}`prop-atoms-of-measures`(3), since
$m(\{(x,z)\})\leq\lambda(\{z\})=0$ for all $(x,z)$; standard Borel spaces are countably separated by {prf:ref}`prop-countably-generated`. By
{prf:ref}`thm-atomless-measures-on-standard-borel-spaces` and {prf:ref}`thm-isomorphism-by-almost-inverse-maps` there is an isomorphism
$R\in\operatorname{Iso}\big((X\times I,m),(I,\lambda)\big)$. Let $\Phi(T)=RK_TR^{-1}$. By {prf:ref}`prop-conjugation-of-automorphisms`(1)
the map $\eta\mapsto R\eta R^{-1}$ is an isomorphism of topological groups from $\operatorname{Aut}(X\times I,m)$ onto
$\operatorname{Aut}(I,\lambda)$, and by item (2) of the same proposition $\Phi(T)$ and $K_T$ are isomorphic modulo null sets.

(1) The first statement follows from {prf:ref}`prop-nested-block-map-is-an-embedding`. The entropy and ergodicity are invariant under
isomorphism modulo null sets ({prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant` and {prf:ref}`prop-ergodicity-under-isomorphism`).
So $\Phi(T)$ has the entropy $a$, and by {prf:ref}`thm-nested-block-skew-products-are-kolmogorov`(1) it is ergodic if and only if $T$ is.
Hence $\Phi(\operatorname{Erg}(I,\lambda))=\Phi(\operatorname{Aut}(I,\lambda))\cap\operatorname{Erg}(I,\lambda)$.

(2) By {prf:ref}`thm-nested-block-skew-products-are-kolmogorov`(2) the map $K_T$ is a K-automorphism, and so is $\Phi(T)$ by
{prf:ref}`cor-factors-of-kolmogorov-automorphisms`(3); measures on standard Borel spaces are separable by
{prf:ref}`prop-properties-of-the-measure-algebra`(1).

(3) This is {prf:ref}`thm-recovered-factor-map`(4), because $\Phi(T)$ and $K_T$ are isomorphic modulo null sets, and so are $\Phi(U)$ and
$K_U$. For factors we use that isomorphic maps are factors of each other, by {prf:ref}`thm-isomorphism-by-almost-inverse-maps`, and that
compositions of factor maps are factor maps, by {prf:ref}`prop-rules-for-factor-maps`(1).

(4) The map $\eta\mapsto R\eta R^{-1}$ restricts to an isomorphism of topological groups from $C(K_T)$ onto $C(\Phi(T))$ that maps $K_T$ to
$\Phi(T)$. So (4) follows from {prf:ref}`cor-centralisers-of-nested-block-skew-products`(1) and (2).
:::

By {prf:ref}`thm-kolmogorov-reduction-of-ergodic-automorphisms`(3) the problem of deciding whether two K-automorphisms of a given positive
entropy are isomorphic is at least as difficult as the same problem for all ergodic automorphisms. The consequences for the complexity of
these relations are the subject of [](#sec-conjugacy-of-kolmogorov-automorphisms). The images $\Phi(T)$ all have the same entropy, so this
number says nothing about $T$.

:::{prf:example} Rotations of the circle in K-automorphisms
:label: ex-rotations-in-kolmogorov-automorphisms

Let $\lambda$ be the Haar measure on $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ with $\lambda(\mathbb{T})=1$, and for $\alpha\in\mathbb{R}$ let
$T_\alpha(u)=u+\alpha$. Let nested-block data with the uniform shift laws be given.

1. If $\alpha$ is irrational, then $K_{T_\alpha}$ is a K-automorphism, and $T_\alpha$ is not a factor of it. The maps $K_{T_\alpha}$ with
   irrational $\alpha$ have the same entropy.
1. If $\alpha$ and $\beta$ are irrational, then $K_{T_\alpha}$ and $K_{T_\beta}$ are isomorphic modulo null sets if and only if
   $\beta-\alpha$ or $\beta+\alpha$ is an integer. In particular there are uncountably many of these K-automorphisms no two of which are
   isomorphic.
1. If $\alpha$ is irrational and $\beta\in\mathbb{R}\setminus\mathbb{Z}$, then $\mathrm{id}_X\times T_\beta$ commutes with $K_{T_\alpha}$,
   and it is not a limit of powers of $K_{T_\alpha}$ in the weak topology.
:::

:::{prf:proof}
Let $\alpha$ be irrational. We apply {prf:ref}`lem-rotations-of-compact-abelian-groups` to the group $\mathbb{T}$ and to the homomorphisms
$\chi_k(u)=e^{2\pi iku}$ with $k\in\mathbb{Z}$. Since $e^{2\pi ik\alpha}\neq1$ for $k\neq0$, the map $T_\alpha$ is an ergodic automorphism
of $(\mathbb{T},\lambda)$ with discrete spectrum, and its eigenvalues are the numbers $e^{2\pi ik\alpha}$ with $k\in\mathbb{Z}$.

(1) By {prf:ref}`thm-nested-block-skew-products-are-kolmogorov`(2) the map $K_{T_\alpha}$ is a K-automorphism, and its entropy does not
depend on $\alpha$ by {prf:ref}`prop-entropy-of-nested-block-skew-products`(2). The entropy of $T_\alpha$ is $0$
({prf:ref}`ex-entropy-of-affine-circle-maps`), so $T_\alpha$ is not a factor of a K-automorphism by
{prf:ref}`cor-factors-of-kolmogorov-automorphisms`(1).

(2) By {prf:ref}`thm-recovered-factor-map`(4) the maps $K_{T_\alpha}$ and $K_{T_\beta}$ are isomorphic if and only if $T_\alpha$ and
$T_\beta$ are. By {prf:ref}`thm-halmos-von-neumann`(3) this is the case if and only if $e^{2\pi i\alpha}$ and $e^{2\pi i\beta}$ generate the
same subgroup of $\{z\in\mathbb{C}:|z|=1\}$. The group that $e^{2\pi i\alpha}$ generates is infinite and cyclic, and its only generators are
$e^{2\pi i\alpha}$ and $e^{-2\pi i\alpha}$. So the condition is that $\beta-\alpha$ or $\beta+\alpha$ is an integer. For a given $\alpha$
only countably many $\beta$ satisfy it, and there are uncountably many irrational numbers.

(3) The map $T_\beta$ commutes with $T_\alpha$ and is not the identity almost everywhere. By
{prf:ref}`cor-centralisers-of-nested-block-skew-products` the map $\mathrm{id}_X\times T_\beta$ belongs to $C(K_{T_\alpha})$, and the
continuous homomorphism $J\mapsto\psi_J$ maps it to $T_\beta$ and all limits of powers of $K_{T_\alpha}$ to the identity.
:::

% history

Rudolph's paper of 1979 on minimal self-joinings contains a map that is built from nested blocks with gaps of varying lengths. The lengths
come from a fixed sequence that behaves like a random one, so that two displaced blocks show their smaller blocks in all relative positions
with almost the same frequency (Section II, pp. 98–104 of {cite}`Rudolph1979`). From this map and the permutations of coordinates he
obtained a family of maps of entropy zero in which isomorphism is reduced to the conjugacy of permutations, as Hoffman describes it (p. 4263
of {cite}`Hoffman1999`). Ornstein and Shields had constructed in 1973 uncountably many K-automorphisms of the same entropy no two of which
are isomorphic, with random strings at the ends of the blocks (Theorems 1 and 2, p. 75, and Theorem 3, p. 82 of
{cite}`OrnsteinShields1973`).

Hoffman combined the two methods in 1999. For every permutation $\pi$ of a finite or countable set all of whose cycles are finite he defined
a K-automorphism $S_\pi$ (Corollary 2.1, p. 4266 of {cite}`Hoffman1999`), and he proved that $S_\pi$ and $S_{\pi'}$ are isomorphic if and
only if $\pi$ and $\pi'$ are conjugate (Theorem 4.1, p. 4271 of {cite}`Hoffman1999`). The proof approximates an isomorphism by a finite code
and shows that the blocks of each coordinate of the image eventually line up with those of one coordinate of the point (Lemmas 4.1–4.3, pp.
4269–4271 of {cite}`Hoffman1999`). {prf:ref}`prop-factor-maps-align-nested-blocks` is the corresponding statement for the maps of this page.

The results of this page are due to Lupini, in a preprint of 2026 that has not been refereed. An arbitrary ergodic automorphism, with an
integer cocycle as the exponent, takes there the place of the permutation (Section 1 of {cite}`LupiniKolmogorov2026`). The preprint proves
the separation of displaced blocks (Lemma 5 of {cite}`LupiniKolmogorov2026`), the alignment under arbitrary factor maps by an estimate for
all displaced positions at once (Proposition 6 of {cite}`LupiniKolmogorov2026`), the recovery of the factor map with its behaviour under
compositions (Proposition 7 of {cite}`LupiniKolmogorov2026`), the homomorphism between the centralisers (Corollary 8 of
{cite}`LupiniKolmogorov2026`), the embedding (Proposition 9 of {cite}`LupiniKolmogorov2026`), and the main theorem (Theorem 1 of
{cite}`LupiniKolmogorov2026`). The exchange of the bits, with the remark that the bits must be common to the two systems, is also there
(Section 6 of {cite}`LupiniKolmogorov2026`). It uses that some ergodic automorphisms are not isomorphic to their inverses, which is taken,
there as here, from a theorem of Foreman, Rudolph, and Weiss of 2011 (Theorem 7, pp. 1538–1539 of {cite}`ForemanRudolphWeiss2011`).

The page differs from the preprint in some points. The alignment and the recovery are stated for two sets of data with different shift laws
and different noise, and for arbitrary standard probability spaces in the fibre. The preprint proves them for uniform shift laws, and the
recovery for the same noise. It remarks that the proof of the alignment allows different noise (Section 6 of {cite}`LupiniKolmogorov2026`),
and that other shift laws can be used (Section 9 of {cite}`LupiniKolmogorov2026`). The recovered map is characterised by the labels of the
large blocks, in equation {eq}`eq-recovered-map-and-labels`, and this gives its uniqueness, the invariance of the measure, and the rule for
compositions. The preprint derives the invariance of the measure from the ergodicity of $U$, and the rule for compositions from the lifts of
the factor maps to the extensions by $\mathbb{Z}$ (proof of Proposition 7 of {cite}`LupiniKolmogorov2026`).
