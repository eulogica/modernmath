(sec-covering-widths-haar-summing-transforms)=
# Covering widths of Haar summing transforms

One weighted summing transform of each Haar basis on a finite binary tree gives, by
concatenation in a $c_0$-sum or an $\ell^p$-sum ($1\leq p<\infty$), a block basis whose
critical ideal is a P-ideal. Each member is covered up to a finite set with a witness
bound independent of tree depth, leaf probabilities, weights and inner exponents. One transform needs at most two vectors over the real field and
one over the complex field, and two real vectors are needed already for the supremum norm on uniform
trees, although another basis of the same spaces with the same critical ideal needs only one. The real
bound is {prf:ref}`thm-haar-width-two-barrier`, with a quantitative form in
{prf:ref}`cor-haar-width-two-costs`; its proof replaces every summable family of functions by two
real functions with the same pointwise norms and the same norms of Haar coefficients
({prf:ref}`lem-planar-haar-compression`), and {prf:ref}`thm-strict-first-covering-width` shows that
one vector does not suffice. For exponents in a compact subinterval of $(1,\infty)$ Burkholder's
inequality ({prf:ref}`thm-burkholder-haar`) makes Haar bases uniformly unconditional, and every
fixed number of transforms needs one vector ({prf:ref}`cor-haar-compact-exponents-width-one`).
For all exponents, Haar coefficients that interact along a graph with a tree decomposition into bags
of bounded size, or along bags whose Gram matrices have bounded rank, are compressed into a bounded number of
functions by gluing Gram matrices along a tree ({prf:ref}`lem-rank-bounded-gram-gluing`
and {prf:ref}`lem-haar-gram-compression`), and the covering width is then bounded
({prf:ref}`thm-haar-interaction-p` and {prf:ref}`cor-lattice-haar-width`); over the real
field a bound on the Gram dimension of a graph suffices ({prf:ref}`lem-augmented-gram-compression`),
and forbidden minors give such bounds ({prf:ref}`prop-gram-dimension-minors` and
{prf:ref}`cor-gram-minor-width`). For Haar bases in depth-first order, every upper triangular
change of basis whose inverse has bandwidth $d\geq2$ needs at most $3d-2$ vectors, and two summing
transforms at most four ({prf:ref}`thm-rank-sensitive-haar`); on eight leaves the costs of covers by
two and by three vectors differ ({prf:ref}`prop-eight-leaf-cost-gap`). Finally, remainders that
differ by uniformly bounded operators give the same levels of covering width
({prf:ref}`lem-bounded-remainder-perturbation`), so that any numbers of further transforms, unbounded
over the blocks, can keep the gap between one and two vectors
({prf:ref}`cor-many-transforms-first-gap`).

On this page $\mathbb{N}=\{1,2,\dots\}$, $|B|$ is the number of elements of a finite set $B$, and
the conventions and notation of Pages [](#sec-ideal-schauder-bases) and [](#sec-width-bounds-block-bases)
are used: Banach spaces are real or complex, with scalar field $\mathbb{F}$; error ideals, covering,
and the global covering width levels $\mathcal{G}_m$ are as in {prf:ref}`def-error-ideal`, and
critical ideals as in {prf:ref}`def-ideal-schauder-basis`; $\ell^p$-sums and $c_0$-sums of
finite-dimensional spaces, with the maps $\pi_k$ and $\iota_k$, are as in
{prf:ref}`def-lp-sums-finite-dimensional`; block bases, the index set $\Lambda$ of pairs $(k,r)$
identified with $\mathbb{N}$, the sections $A_k$, the local remainders $R_{k,r}$, the numbers
$b_{k,r}$, and the block endpoints are as in {prf:ref}`def-block-basis`, with
$R_{k,0}=\mathrm{id}_{E_k}$; the local covering costs $c_{m,k}$ and $\theta_{m,k}$ and the levels
$\mathcal{C}_m$ are as in {prf:ref}`def-block-covering-costs`; normalised Banach sequence
lattices $E$, the $E$-sums $(\bigoplus_kE_k)_E$, and the levels $\mathcal{C}^E_m$ are as in
{prf:ref}`def-outer-lattice-sum`, and order-preserving interleavings and their concatenation as in
{prf:ref}`def-order-preserving-interleaving`; weighted summing transforms and scalar contraction
constants are as in {prf:ref}`def-weighted-summing-transform`
and {prf:ref}`def-scalar-contraction-constant`. The remainders of an ordered basis $(e_1,\dots,e_D)$ of a
finite-dimensional space $V$, with dual functionals $e_s^*$, are the maps
$R_r=\mathrm{id}_V-\sum_{s\leq r}e_s^*(\cdot)e_s$ for $0\leq r\leq D$, so that $R_0=\mathrm{id}_V$ and
$R_D=0$. Ideals, P-ideals, and the topology of power sets are as in
{prf:ref}`def-ideal-countable-set`, $\mathrm{Fin}$ is as in {prf:ref}`def-fin-ideals`, and
isomorphisms and direct sums of ideals are as in {prf:ref}`def-ideal-isomorphism`. The
definitions and results of [](#sec-ideals-natural-numbers) are stated for ideals on
$\{0,1,2,\dots\}$; through the bijection $n\mapsto n-1$, and through bijections onto the index sets
used here, they are applied without further comment. For a countable set $I$, $\ell^2(I;\mathbb{F})$ is
the space of families $x=(x_\alpha)_{\alpha\in I}$ of scalars with
$|x|=(\sum_\alpha|x_\alpha|^2)^{1/2}<\infty$, with $\langle x,y\rangle=\sum_\alpha x_\alpha\overline{y_\alpha}$;
this series converges absolutely and $|\langle x,y\rangle|\leq|x||y|$, by
{prf:ref}`thm-hoelder-sums` applied to its finite partial sums, and $\mathbb{F}^n$ is
$\ell^2(\{1,\dots,n\};\mathbb{F})$. The *Gram matrix* of a finite family $(x_u)_{u\in B}$ in
$\ell^2(I;\mathbb{F})$ is the matrix $(\langle x_{u'},x_u\rangle)_{u,u'\in B}$ indexed by $B$.

This page contains:

- [](#sec-hst-haar-systems): finite binary trees, Haar systems and their bases, and the means
  over the partitions that the bases define;
- [](#sec-hst-width-two): the first width gap, planar compression of Haar coefficients,
  and width two for one summing transform;
- [](#sec-hst-burkholder): Burkholder's inequality and width one for exponents in a compact
  interval;
- [](#sec-hst-graphs): tree decompositions, minors, tree-width, and the Gram dimension of
  a graph;
- [](#sec-hst-gram): gluing Gram matrices, and joint compression of Haar coefficients;
- [](#sec-hst-interaction): bounded interaction, banded changes of depth-first Haar bases,
  an exact gap on eight leaves, outer lattices, and forbidden minors;
- [](#sec-hst-perturbation): bounded perturbations of the remainders and further summing
  transforms.

(sec-hst-haar-systems)=
## Haar systems on finite binary trees

:::{prf:definition} Finite binary trees and Haar systems
:label: def-haar-system

A *finite binary tree* is a finite set $\mathcal{T}$ of finite words in the letters $+$ and $-$
that contains the empty word $\varnothing$ and every prefix of each of its words, and that contains,
with each of its words $v$, either both words $v{+}$ and $v{-}$ or neither. Its elements are its
*nodes*; a node $v$ is *internal* if $v{+}\in\mathcal{T}$, and a *leaf* otherwise; and
$v{+}$ and $v{-}$ are the *left* and the *right child* of an internal node $v$. Let $\Omega$ be
the set of leaves, and for a node $v$ let $\Omega_v$ be the set of leaves of which $v$ is a prefix.
An order of the internal nodes is *parent-before-child* if every internal node comes after its
proper prefixes. The *depth-first order* puts $v$ before $w$ if $v$ is a proper prefix of $w$, or
if $v=x{+}y$ and $w=x{-}z$ for some words $x$, $y$, and $z$; it is parent-before-child.

A *probability* on $\mathcal{T}$ is a function $p\colon\Omega\to(0,1]$ with
$\sum_{\omega\in\Omega}p(\omega)=1$; put $P(S)=\sum_{\omega\in S}p(\omega)$ for $S\subseteq\Omega$. For a
function $F$ on $\Omega$ with values in a real or complex vector space, the *mean* of $F$ at a node
$v$ is

$$
m_v(F)=\frac1{P(\Omega_v)}\sum_{\omega\in\Omega_v}p(\omega)F(\omega).
$$

A *Haar function* at an internal node $v$ is a real function $h$ on $\Omega$ that vanishes outside
$\Omega_v$, is constant on $\Omega_{v+}$ and on $\Omega_{v-}$, with values $h(v{+})$ and $h(v{-})$
there, is not identically $0$, and has $m_v(h)=0$. Since
$P(\Omega_{v+})h(v{+})+P(\Omega_{v-})h(v{-})=0$, the numbers $h(v{+})$ and $h(v{-})$ are not $0$ and
have opposite signs. A *Haar system* is a choice of a Haar function $h_v$ at every internal node
$v$, and the *Haar coefficient* of $F$ at an internal node $v$ is then

$$
c_v(F)=\frac{m_{v+}(F)-m_{v-}(F)}{h_v(v{+})-h_v(v{-})}.
$$

Means and Haar coefficients of a function with values in $\mathbb{F}^n$ or in $\ell^2(I;\mathbb{F})$
are computed in each coordinate. If $v_2,\dots,v_D$ are the internal nodes, listed in a
parent-before-child order, the *Haar basis* in this order is $(u_1,\dots,u_D)$ with $u_1=1$, the
constant function, and $u_j=h_{v_j}$ for $2\leq j\leq D$.

For $1\leq q\leq\infty$ let $L^q(\mathcal{T},p;\mathbb{F})$ be the space of functions
$f\colon\Omega\to\mathbb{F}$ with the norm $\|f\|_q=(\sum_\omega p(\omega)|f(\omega)|^q)^{1/q}$ if
$q<\infty$ and $\|f\|_\infty=\max_\omega|f(\omega)|$. For finite $q$ the triangle inequality follows from {prf:ref}`thm-minkowski-sums`
applied to the numbers $p(\omega)^{1/q}f(\omega)$. For these exponents $\|f\|_q^q=\int|f|^q\,dP$ for the probability
measure $P$ on the set of all subsets of $\Omega$ ({prf:ref}`ex-finite-probability-spaces`). A
*Haar block* with exponent $q$ is such a space with a Haar system and the Haar basis for a
parent-before-child order of the internal nodes.
:::

:::{prf:lemma} Haar bases and means over partitions
:label: lem-haar-basis-averages

Let $\mathcal{T}$ be a finite binary tree with a probability $p$ and a Haar system $(h_v)$, let
$v_2,\dots,v_D$ be its internal nodes in a parent-before-child order, and let $(u_1,\dots,u_D)$ be the
Haar basis in this order. For $1\leq r\leq D$ let $\pi_r$ be the family of the sets $\Omega_w$ for the
nodes $w\notin\{v_2,\dots,v_r\}$ whose proper prefixes all lie in $\{v_2,\dots,v_r\}$.

1. $\pi_r$ is a partition of $\Omega$ into $r$ nonempty sets. For $r<D$, $\pi_{r+1}$ arises from $\pi_r$ by
   replacing $\Omega_{v_{r+1}}$ with $\Omega_{v_{r+1}+}$ and $\Omega_{v_{r+1}-}$, and the two new cells are disjoint. The partition $\pi_D$ consists of
   the singletons; in particular $D=|\Omega|$.
2. $(u_1,\dots,u_D)$ is a basis of the space of functions $\Omega\to\mathbb{F}$, with dual
   functionals $u_1^*=m_\varnothing$ and $u_j^*=c_{v_j}$ for $2\leq j\leq D$. Its partial sums
   $Q_r=\sum_{j\leq r}u_j^*(\cdot)u_j$ satisfy $Q_0=0$ and, for $1\leq r\leq D$, $Q_rf=m_w(f)$ on every
   set $\Omega_w$ of $\pi_r$.
3. For $1\leq r\leq D$, let $\mathcal{G}_r$ be the $\sigma$-algebra of the unions of sets of $\pi_r$.
   Then $Q_rf=\mathbb{E}(f\mid\mathcal{G}_r)$ for the probability measure $P$ and every
   $f\colon\Omega\to\mathbb{F}$. If $1\leq q\leq\infty$ and $0\leq r\leq D$, then $\|Q_rf\|_q\leq\|f\|_q$
   and $\|f-Q_rf\|_q\leq2\|f\|_q$.
4. For every function $F$ on $\Omega$ with values in a real or complex vector space, every internal
   node $v$, and $z\in\{v{+},v{-}\}$,

   $$
     m_z(F)=m_v(F)+h_v(z)c_v(F).\tag{MR}
   $$
:::

:::{prf:proof}
(4) Put $a=P(\Omega_{v+})/P(\Omega_v)$. As $\Omega_v$ is the disjoint union of $\Omega_{v+}$ and
$\Omega_{v-}$, $m_v(F)=am_{v+}(F)+(1-a)m_{v-}(F)$, and $m_v(h_v)=0$ gives
$ah_v(v{+})+(1-a)h_v(v{-})=0$. Hence

$$
\begin{aligned}
m_{v+}(F)-m_v(F)&=(1-a)\bigl(m_{v+}(F)-m_{v-}(F)\bigr)\\
&=(1-a)\bigl(h_v(v{+})-h_v(v{-})\bigr)c_v(F)=h_v(v{+})c_v(F),
\end{aligned}
$$

and in the same way $m_{v-}(F)-m_v(F)=-a(h_v(v{+})-h_v(v{-}))c_v(F)=h_v(v{-})c_v(F)$.

(1) Put $S_r=\{v_2,\dots,v_r\}$, and call a node $w\notin S_r$ whose proper prefixes all lie in $S_r$
a frontier node for $r$. Every node $w$ is a prefix of a leaf, obtained by following left children,
so $\Omega_w\neq\varnothing$; and two different frontier nodes are not prefixes of one another, so
their sets $\Omega_w$ are disjoint. For $r=1$ the only frontier node is $\varnothing$, and
$\pi_1=\{\Omega\}$. Let $1\leq r<D$. The proper prefixes of $v_{r+1}$ are internal nodes that precede
it, so they lie in $S_r$, and $v_{r+1}$ is a frontier node for $r$. A frontier node $w$ for $r+1$ of
which $v_{r+1}$ is not a proper prefix is a frontier node for $r$ other than $v_{r+1}$, and
conversely, since no frontier node for $r$ has the node $v_{r+1}\notin S_r$ as a proper prefix. If
$v_{r+1}$ is a proper prefix of $w$, then $w$ has a prefix $v_{r+1}{\pm}$, which is a leaf or an
internal node after $v_{r+1}$, so it is not in $S_{r+1}$ and is $w$ itself. So $\pi_{r+1}$ arises from
$\pi_r$ by replacing $\Omega_{v_{r+1}}$ with the two sets $\Omega_{v_{r+1}\pm}$, whose disjoint union it
is, and by induction $\pi_r$ is a partition of $\Omega$ into $r$ nonempty sets. The frontier nodes for
$D$ are the nodes outside $S_D$, the leaves, since all proper prefixes of a node are internal; so
$\pi_D=\{\{\omega\}:\omega\in\Omega\}$ and $D=|\Omega|$.

(2) Let $W_r$ be the space of the functions that are constant on every set of $\pi_r$; by (1) it has
dimension $r$. If $2\leq j\leq r$ and $\Omega_w\in\pi_r$, then $w$ is not a prefix of $v_j$, since
$w\notin S_r$ and the proper prefixes of $v_j$ lie in $S_r$; so either $v_j$ is a proper prefix of $w$
and $\Omega_w$ lies in $\Omega_{v_j+}$ or in $\Omega_{v_j-}$, where $h_{v_j}$ is constant, or $\Omega_w$
and $\Omega_{v_j}$ are disjoint and $h_{v_j}=0$ on $\Omega_w$. Hence $u_1,\dots,u_r\in W_r$. The
function $u_{r+1}$, when $r<D$, is not constant on the set $\Omega_{v_{r+1}}$ of $\pi_r$, since
$h_{v_{r+1}}(v_{r+1}{+})\neq h_{v_{r+1}}(v_{r+1}{-})$, so $u_{r+1}\notin W_r$. By induction on $r$, the
functions $u_1,\dots,u_r$ are linearly independent and span $W_r$, and for $r=D$ they form a basis of
the space of all functions, which is $W_D$.

If $j>r$ and $\Omega_w\in\pi_r$, then $v_j\notin S_r$ is not a proper prefix of $w$; if $w$ is a prefix
of $v_j$, then $\Omega_{v_j}\subseteq\Omega_w$ and
$\sum_{\omega\in\Omega_w}p(\omega)u_j(\omega)=P(\Omega_{v_j})m_{v_j}(h_{v_j})=0$, and otherwise $u_j=0$ on
$\Omega_w$. So the functions $u_j$ with $j>r$ have mean $0$ on every set of $\pi_r$. For
$f=\sum_j\lambda_ju_j$, the function $\sum_{j\leq r}\lambda_ju_j$ lies in $W_r$ and has the same means
as $f$ on the sets of $\pi_r$, so it equals $m_w(f)$ on each $\Omega_w\in\pi_r$; this function is $Q_rf$.
For $r=1$ this gives $\lambda_1=m_\varnothing(f)$. For $2\leq j\leq D$ and $v=v_j$, the set $\Omega_v$
lies in $\pi_{j-1}$ and $\Omega_{v\pm}$ in $\pi_j$, so $\lambda_jh_v(v{\pm})=Q_jf-Q_{j-1}f=m_{v\pm}(f)-m_v(f)$
on $\Omega_{v\pm}$; subtracting the two equations gives $\lambda_j=c_v(f)$.

(3) The sets of $\pi_r$ have positive probability. By {prf:ref}`ex-conditional-expectations`(1)
and part (2) of this lemma, $\mathbb{E}(f\mid\mathcal{G}_r)=Q_rf$, almost everywhere and so everywhere, as
every leaf has positive probability. {prf:ref}`cor-contraction-in-lebesgue-spaces` gives $\|Q_rf\|_q\leq\|f\|_q$, and
$\|f-Q_rf\|_q\leq\|f\|_q+\|Q_rf\|_q\leq2\|f\|_q$. For $r=0$ both are clear.
:::

(sec-hst-width-two)=
## The first width gap and planar compression

:::{prf:theorem} One vector does not always suffice
:label: thm-strict-first-covering-width

For each integer $L\geq1$ let $\mathcal{T}_L$ be the finite binary tree of all words of length at most $L$, with the
probability $2^{-L}$ at every leaf and the Haar system $h_v=1_{\Omega_{v+}}-1_{\Omega_{v-}}$, let
$D=2^L$, and let $(u_1,\dots,u_D)$ be its Haar basis in a parent-before-child order, in the real space
$L^\infty(\mathcal{T}_L,p;\mathbb{R})$. Let $(a_1,\dots,a_D)$ be the weighted summing transform of
$(u_j)$ with the weights $t_1=1$ and $t_{r+1}=\|t_1u_1+\dots+t_ru_r\|_\infty/L$ for $1\leq r<D$, and let
$R_r$ be its remainders.

1. If $\|R_rf\|_\infty\geq1$ for $1\leq r<D$, then $\|f\|_\infty\geq1/3$. If $L\geq64$, there are
   $f^1,f^2$ with $\|f^j\|_\infty\leq4/\sqrt{L}$ and $\max_j\|R_rf^j\|_\infty>1$ for $1\leq r<D$.
2. Let $L_k=64\cdot2^k$, let $E_k=L^\infty(\mathcal{T}_{L_k},p_k;\mathbb{R})$ with the basis
   $(a_{k,r})_r$ of (1) for $L=L_k$, and let $X$ be $(\bigoplus_kE_k)_{c_0}$, which is isometric to
   $c_0$, or $(\bigoplus_kE_k)_{\ell^2}$, which is reflexive. The block basis of the bases $(a_{k,r})$
   has the critical ideal

   $$
     \mathcal{C}=\{A\subseteq\Lambda:A\text{ contains only finitely many block endpoints}\},
   $$

   and $\mathcal{C}_1\subsetneq\mathcal{C}_2=\mathcal{C}$. The ideal $\mathcal{C}$ is isomorphic to
   $\mathrm{Fin}\oplus\mathcal{P}(\mathbb{N})$, in the sense of {prf:ref}`def-ideal-isomorphism`.
3. Let $E_k^{\mathbb{C}}=L^\infty(\mathcal{T}_{L_k},p_k;\mathbb{C})$. In the $c_0$-sum or the
   $\ell^2$-sum of the complex spaces $E_k^{\mathbb{C}}$, the block basis of the same bases $(a_{k,r})$
   has the critical ideal $\mathcal{C}$, and its levels satisfy $\mathcal{C}^{\mathbb{C}}_1=\mathcal{C}$.
4. For every $L$ let $(e_1,\dots,e_D)$ be the indicator functions of the leaves of $\mathcal{T}_L$, in
   any order, and let $(a'_r)$ be the weighted summing transform of $(e_j)$ with the weights $1$ and
   $t_j=1/L$ for $j\geq2$. In each of the spaces $X$ of (2), the block basis of the bases $(a'_{k,r})$
   has the same critical ideal $\mathcal{C}$, and its levels satisfy $\mathcal{C}_1=\mathcal{C}$.
:::

:::{prf:proof}
(1) The functions $u_j$ are linearly independent ({prf:ref}`lem-haar-basis-averages`(2)), so by
induction $t_1u_1+\dots+t_ru_r\neq0$ and $t_{r+1}>0$; thus $a_r\neq0$ and $\|a_r/t_{r+1}\|_\infty=L$. Let
$v_2,\dots,v_D$ be the internal nodes in the chosen order. As $u^*_{r+1}=c_{v_{r+1}}$
({prf:ref}`lem-haar-basis-averages`(2)), (HW) of {prf:ref}`lem-finite-summing-transform` reads

$$
R_rf=f-Q_rf+c_{v_{r+1}}(f)\,\frac{a_r}{t_{r+1}}\qquad(1\leq r<D).
$$

Here $h_v(v{\pm})=\pm1$, so that $m_{v\pm}(F)=m_v(F)\pm c_v(F)$ by (MR), which is
{prf:ref}`lem-haar-basis-averages`(4); and every node of length less than $L$ is internal.

Let $f$ be as in the first assertion and put $t=\|f\|_\infty$; we may suppose that $t<1/2$. By this
formula and {prf:ref}`lem-haar-basis-averages`(3), $1\leq\|R_rf\|_\infty\leq2t+L|c_{v_{r+1}}(f)|$, so
$|c_v(f)|\geq(1-2t)/L$ at every internal node $v$. As the scalars are real, the nodes
$w_0=\varnothing$ and $w_{i+1}$, the child $z$ of $w_i$ with $m_z(f)=m_{w_i}(f)+|c_{w_i}(f)|$, for
$i<L$, end at a leaf $w_L$ with $f(w_L)=m_{w_L}(f)\geq m_\varnothing(f)+(1-2t)$; choosing at each step
the child with $m_z(f)=m_{w_i}(f)-|c_{w_i}(f)|$ gives a leaf $w'_L$ with
$f(w'_L)\leq m_\varnothing(f)-(1-2t)$. Hence $2t\geq f(w_L)-f(w'_L)\geq2(1-2t)$, and $t\geq1/3$.

For the second assertion put $a=4/L$. Choose $V_v\in\mathbb{R}^2$ for the nodes $v$: $V_\varnothing=0$,
and for an internal node $v$ choose a unit vector $w_v$ with $\langle V_v,w_v\rangle=0$ and put
$V_{v\pm}=V_v\pm aw_v$. Then $|V_{v\pm}|^2=|V_v|^2+a^2$, so $|V_v|=a\sqrt{|v|}$, where $|v|$ is the
length of $v$. Let $f=(f^1,f^2)$ be the function with $f(\omega)=V_\omega$ at the leaves. As the
children of a node have equal probabilities, $m_v(f)=\frac12(m_{v+}(f)+m_{v-}(f))$, and induction from
the leaves gives $m_v(f)=V_v$ for every node $v$. So
$(c_v(f^1),c_v(f^2))=c_v(f)=\frac12(V_{v+}-V_{v-})=aw_v$, and some $j$ has $|c_v(f^j)|\geq a/\sqrt2$;
moreover $\|f^j\|_\infty\leq\max_\omega|V_\omega|=a\sqrt{L}=4/\sqrt{L}$. For $1\leq r<D$ and such a $j$
for $v=v_{r+1}$, the same formula and {prf:ref}`lem-haar-basis-averages`(3) give

$$
\|R_rf^j\|_\infty\geq L\frac{a}{\sqrt2}-2a\sqrt{L}=2\sqrt2-\frac{8}{\sqrt{L}}\geq2\sqrt2-1>1
\qquad(L\geq64).
$$

(2) Each $E_k$ is the space of real functions on a finite set with the maximum norm. Listing the
leaves of $\mathcal{T}_{L_1}$, then those of $\mathcal{T}_{L_2}$, and so on, the map that sends $x$ to the
sequence of the values of $x_1,x_2,\dots$ is a linear isometry of the $c_0$-sum onto $c_0$, since
$\|x_k\|_\infty\to0$ if and only if the sequence of the values tends to $0$. The $\ell^2$-sum is
reflexive by {prf:ref}`lem-reflexive-sums`(2). Let $d_k=2^{L_k}$, $B_k=\{1,\dots,d_k-1\}$, and
$U=\{(k,r):r<d_k\}$, the set of the pairs that are not block endpoints. By (1), in the $c_0$ case
$\theta_{1,k}(B_k)\geq1/3$ and $\theta_{2,k}(B_k)\leq4/\sqrt{L_k}\to0$; in the $\ell^2$ case
$\theta_{1,k}(B_k)\geq1/9$ and $\theta_{2,k}(B_k)\leq2\cdot16/L_k=2^{-k-1}$. So $U\in\mathcal{C}_2$ and
$U\notin\mathcal{C}_1$. By {prf:ref}`thm-block-critical-ideals`, $\mathcal{C}$ is generated by
$\mathrm{Fin}$ and the local error sets $\{(k,r):\|R_{k,r}x_k\|\geq\varepsilon\}$, none of which contains
a block endpoint, as $R_{k,d_k}=0$; so every member of $\mathcal{C}$ contains only finitely many block
endpoints. Conversely, such a set lies in $F\cup U$ for a finite set $F$, so it lies in
$\mathcal{C}_2$, which is $\mathcal{G}_2$ of the block basis by {prf:ref}`lem-global-local-covering`
and so is closed under subsets and finite changes ({prf:ref}`lem-global-width-levels`(1)); and
$\mathcal{C}_2\subseteq\mathcal{C}$ by {prf:ref}`lem-global-local-covering`. Hence
$\mathcal{C}_1\subsetneq\mathcal{C}_2=\mathcal{C}$, with $\mathcal{C}$ as stated. A bijection $g$ of
$(\{0\}\times\mathbb{N})\cup(\{1\}\times\mathbb{N})$ onto $\Lambda$ with $g(0,k)=(k,d_k)$, mapping
$\{1\}\times\mathbb{N}$ onto the infinite set $U$, satisfies
$g^{-1}[A]\in\mathrm{Fin}\oplus\mathcal{P}(\mathbb{N})$ if and only if $\{k:(k,d_k)\in A\}$ is finite,
that is, if and only if $A\in\mathcal{C}$.

(3) For real functions $x$ and $y$ on $\Omega$, $\max\{|x(\omega)|,|y(\omega)|\}\leq|x(\omega)+iy(\omega)|
\leq|x(\omega)|+|y(\omega)|$, so the norm of $E_k^{\mathbb{C}}$ satisfies {eq}`eq-complex-norm`, and
$E_k^{\mathbb{C}}$ with the vectors $a_{k,r}$ is the complexification of
{prf:ref}`prop-width-calculus`(3). That proposition gives $\mathcal{C}^{\mathbb{C}}=\mathcal{C}$ and
$\mathcal{C}^{\mathbb{C}}_1=\mathcal{C}_2=\mathcal{C}$.

(4) The partial sums of $(e_j)$ are the maps $f\mapsto\sum_{j\leq r}f(\omega_j)e_j$, where $\omega_j$ is
the leaf of $e_j$. For $g=L^{-1}\sum_je_j$ and $1\leq r<D$, {prf:ref}`lem-finite-summing-transform`
gives

$$
R'_rg=\frac1L\sum_{j>r}e_j+\frac{1/L}{1/L}\Bigl(e_1+\frac1L\sum_{j=2}^re_j\Bigr)
=e_1+\frac1L\sum_{j=2}^De_j,
$$

of norm $1$, while $\|g\|_\infty=1/L$. So $\theta_{1,k}(B_k)\leq1/L_k$ in the $c_0$ case and
$\theta_{1,k}(B_k)\leq1/L_k^2$ in the $\ell^2$ case, and $U\in\mathcal{C}_1$. The argument of (2), with
$\mathcal{C}_1$ in place of $\mathcal{C}_2$, shows that the critical ideal is $\mathcal{C}$ and equals
$\mathcal{C}_1$.
:::

By parts (2) and (4), two block bases of the same space with the same critical ideal can have least
covering widths two and one: the least covering width depends on the basis, and not only on its
critical ideal. The critical ideal of {prf:ref}`thm-strict-first-covering-width` is a P-ideal;
compare {prf:ref}`thm-hilbert-non-p-critical`, a block basis whose critical ideal is not a P-ideal.

:::{prf:example} Unbounded dimensions and the summable description
:label: ex-haar-unbounded-dimensions

In the $\ell^2$-sum of {prf:ref}`thm-strict-first-covering-width`(2), the numbers $b_{k,r}$ of the
block basis satisfy $b_{k,r}\leq L_k+2$, and the set $U$ of the pairs $(k,r)$ that are not block
endpoints lies in $\mathcal{C}$, although

$$
\sum_{(k,r)\in U}b_{k,r}^{-2}\geq\sum_k\frac{2^{L_k}-1}{(L_k+2)^2}=\infty.
$$

So the description of the critical ideal in {prf:ref}`thm-block-critical-ideals`(2), which assumes
that the dimensions are bounded, does not hold for these blocks.
:::

:::{prf:proof}
Let $L=L_k$, and let $v_2,\dots,v_D$ be the internal nodes of $\mathcal{T}_L$ in the chosen order. Here
$|c_v(f)|=\frac12|m_{v+}(f)-m_{v-}(f)|\leq\|f\|_\infty$, and $\|a_r/t_{r+1}\|_\infty=L$ by the choice of the
weights. So (HW) of {prf:ref}`lem-finite-summing-transform`, with $u^*_{r+1}=c_{v_{r+1}}$, and
{prf:ref}`lem-haar-basis-averages`(3) give $\|R_rf\|_\infty\leq(2+L)\|f\|_\infty$ for $1\leq r<D$, while
$R_0=\mathrm{id}$ and $R_D=0$. Hence $b_{k,r}\leq L_k+2$. The set
$U$ lies in $\mathcal{C}$ by {prf:ref}`thm-strict-first-covering-width`(2), it has $2^{L_k}-1$ elements
in the $k$th block, and $2^{L_k}/(L_k+2)^2\to\infty$.
:::

:::{prf:lemma} Planar compression of Haar coefficients
:label: lem-planar-haar-compression

Let $\mathcal{T}$ be a finite binary tree with a probability $p$ and a Haar system, and let
$(f^\alpha)_{\alpha\in I}$ be a finite or infinite sequence of functions $\Omega\to\mathbb{F}$ with
$\sum_\alpha|f^\alpha(\omega)|^2<\infty$ for every $\omega\in\Omega$. Then there are real functions $g^1$
and $g^2$ on $\Omega$ with

$$
g^1(\omega)^2+g^2(\omega)^2=\sum_\alpha|f^\alpha(\omega)|^2,\qquad
c_v(g^1)^2+c_v(g^2)^2=\sum_\alpha|c_v(f^\alpha)|^2\tag{PC}
$$

for every leaf $\omega$ and every internal node $v$. If $1\leq q\leq\infty$, then
$\|g^j\|_q\leq\sum_\alpha\|f^\alpha\|_q$ for $j=1,2$. If $\mathbb{F}=\mathbb{C}$, the function
$h=g^1+ig^2$ satisfies $\|h\|_q\leq\sum_\alpha\|f^\alpha\|_q$ for $1\leq q\leq\infty$,
$|h(\omega)|^2=\sum_\alpha|f^\alpha(\omega)|^2$, and $|c_v(h)|^2=\sum_\alpha|c_v(f^\alpha)|^2$.
:::

:::{prf:proof}
Let $J=I$ if $\mathbb{F}=\mathbb{R}$ and $J=I\times\{1,2\}$ if $\mathbb{F}=\mathbb{C}$, and let
$F(\omega)\in\ell^2(J;\mathbb{R})$ be the family of the numbers $f^\alpha(\omega)$, respectively of their
real and imaginary parts, so that $|F(\omega)|^2=\sum_\alpha|f^\alpha(\omega)|^2$. Means and Haar
coefficients are computed in each coordinate, with real weights, so
$|c_v(F)|^2=\sum_\alpha|c_v(f^\alpha)|^2$. The inner product of $\ell^2(J;\mathbb{R})$ is bilinear and
symmetric, with $\langle x,x\rangle=|x|^2$ and $|\langle x,y\rangle|\leq|x||y|$. Put $V_v=m_v(F)$ and
$C_v=c_v(F)$.

Choose vectors $Q_v\in\mathbb{R}^2$ for the nodes $v$, by induction on the length of $v$, with
$|Q_v|=|V_v|$: let $Q_\varnothing$ be any vector of length $|V_\varnothing|$. If $Q_v$ is chosen and $v$
is internal, choose $w_v\in\mathbb{R}^2$ with $|w_v|=|C_v|$ and $\langle Q_v,w_v\rangle=\langle
V_v,C_v\rangle$: if $Q_v=0$, then $V_v=0$ and any vector of length $|C_v|$ will do; otherwise let
$e=Q_v/|Q_v|$, let $e'$ be a unit vector orthogonal to $e$, let $\lambda=\langle V_v,C_v\rangle/|Q_v|$,
so that $|\lambda|\leq|C_v|$, and put $w_v=\lambda e+(|C_v|^2-\lambda^2)^{1/2}e'$. For
$z\in\{v{+},v{-}\}$ put $Q_z=Q_v+h_v(z)w_v$. By (MR) ({prf:ref}`lem-haar-basis-averages`(4)),
$V_z=V_v+h_v(z)C_v$, and

$$
\begin{aligned}
|Q_z|^2&=|Q_v|^2+2h_v(z)\langle Q_v,w_v\rangle+h_v(z)^2|w_v|^2\\
&=|V_v|^2+2h_v(z)\langle V_v,C_v\rangle+h_v(z)^2|C_v|^2=|V_z|^2.
\end{aligned}
$$

Let $g=(g^1,g^2)$ be the function with $g(\omega)=Q_\omega$ at the leaves. Then $m_v(g)=Q_v$ for every
node $v$: this holds at the leaves, and if it holds at $v{+}$ and $v{-}$, then with
$a=P(\Omega_{v+})/P(\Omega_v)$,

$$
m_v(g)=aQ_{v+}+(1-a)Q_{v-}=Q_v+\bigl(ah_v(v{+})+(1-a)h_v(v{-})\bigr)w_v=Q_v,
$$

since $m_v(h_v)=0$. Hence $(c_v(g^1),c_v(g^2))=c_v(g)=(Q_{v+}-Q_{v-})/(h_v(v{+})-h_v(v{-}))=w_v$, and
$g^1(\omega)^2+g^2(\omega)^2=|Q_\omega|^2=|V_\omega|^2=|F(\omega)|^2$ and
$c_v(g^1)^2+c_v(g^2)^2=|w_v|^2=|C_v|^2$, which is (PC).

By (PC) and {prf:ref}`ex-sequence-spaces`,

$$
|g^j(\omega)|\leq\Bigl(\sum_\alpha|f^\alpha(\omega)|^2\Bigr)^{1/2}\leq\sum_\alpha|f^\alpha(\omega)|.
$$

The norm $\|\cdot\|_q$ is monotone in the absolute values. Taking maxima for $q=\infty$
and using the weights $p(\omega)^{1/q}$ for finite $q$ in
{prf:ref}`thm-minkowski-sums` we obtain $\|\sum_{\alpha\in I'}|f^\alpha|\|_q\leq\sum_{\alpha\in I'}\|f^\alpha\|_q$
for finite sets $I'\subseteq I$; as these functions increase to $\sum_\alpha|f^\alpha|$ at each of the
finitely many leaves, $\|g^j\|_q\leq\sum_\alpha\|f^\alpha\|_q$. If $\mathbb{F}=\mathbb{C}$, then
$|h(\omega)|^2=g^1(\omega)^2+g^2(\omega)^2=\sum_\alpha|f^\alpha(\omega)|^2$, so $|h|$ is at most
$\sum_\alpha|f^\alpha|$ at every leaf and, by the same argument, $\|h\|_q\leq\sum_\alpha\|f^\alpha\|_q$;
and $c_v(h)=c_v(g^1)+ic_v(g^2)$ with real $c_v(g^j)$, so $|c_v(h)|^2=c_v(g^1)^2+c_v(g^2)^2$.
:::

:::{prf:lemma} Local compression for one summing transform of a Haar basis
:label: lem-haar-remainder-compression

Let $E=L^q(\mathcal{T},p;\mathbb{F})$ be a Haar block, with $1\leq q\leq\infty$, Haar basis
$(u_1,\dots,u_D)$ for the order $v_2,\dots,v_D$ of the internal nodes, and partial sums $Q_r$ of the
Haar basis, and let $(a_1,\dots,a_D)$ be the weighted summing transform of $(u_j)$ with nonzero weights
$(t_j)$, with remainders $R_r$. Put $B_r=\mathrm{id}_E-Q_r$ and $T_r=R_r-B_r$ for $0\leq r\leq D$.
Then $\|B_r\|\leq2$, $T_0=T_D=0$, and $T_rf=c_{v_{r+1}}(f)a_r/t_{r+1}$ for $1\leq r<D$. Every finite or
infinite sequence $(f^\alpha)$ in $E$ with $\sum_\alpha\|f^\alpha\|_q<\infty$ admits real functions
$g^1,g^2\in E$ with

$$
\|g^j\|_q\leq\sum_\alpha\|f^\alpha\|_q,\qquad\|T_rf^\alpha\|_q\leq\|T_rg^1\|_q+\|T_rg^2\|_q
\qquad(0\leq r\leq D),
$$

for all $\alpha$,
and, if $\mathbb{F}=\mathbb{C}$, a function $h\in E$ with $\|h\|_q\leq\sum_\alpha\|f^\alpha\|_q$ and
$\|T_rf^\alpha\|_q\leq\|T_rh\|_q$ for all $r$ and $\alpha$. Consequently, for a sequence of such Haar
blocks $E_k$ and bases, the decompositions $R_{k,r}=B_{k,r}+T_{k,r}$ satisfy the hypotheses of
{prf:ref}`thm-lattice-compression-transfer` with $L=2$, $C=H=1$, and $m=2$, or $m=1$ if
$\mathbb{F}=\mathbb{C}$.
:::

:::{prf:proof}
By {prf:ref}`lem-haar-basis-averages`(3), $\|B_r\|\leq2$. As $R_0=\mathrm{id}_E=B_0$ and
$R_D=0=B_D$, $T_0=T_D=0$, and {prf:ref}`lem-finite-summing-transform`
and {prf:ref}`lem-haar-basis-averages`(2) give the formula for $T_r$. For every leaf $\omega$,
$|f(\omega)|\leq p(\omega)^{-1/q}\|f\|_q$ (with $p(\omega)^0=1$ if $q=\infty$), so
$\sum_\alpha|f^\alpha(\omega)|<\infty$ and, by {prf:ref}`ex-sequence-spaces`,
$\sum_\alpha|f^\alpha(\omega)|^2<\infty$. Let $g^1$, $g^2$, and $h$ be as in
{prf:ref}`lem-planar-haar-compression`; they satisfy the bounds on their norms. For $1\leq r<D$ and
$v=v_{r+1}$, (PC) gives

$$
|c_v(f^\alpha)|\leq\bigl(c_v(g^1)^2+c_v(g^2)^2\bigr)^{1/2}\leq|c_v(g^1)|+|c_v(g^2)|,\qquad
|c_v(f^\alpha)|\leq|c_v(h)|,
$$

so $\|T_rf^\alpha\|_q=|c_v(f^\alpha)|\,\|a_r/t_{r+1}\|_q$ is at most $\|T_rg^1\|_q+\|T_rg^2\|_q$, and at most
$\|T_rh\|_q$. For $r=0$ and $r=D$ the inequalities are trivial.
:::

:::{prf:theorem} One summing transform of Haar bases has covering width at most two
:label: thm-haar-width-two-barrier

For every $k$ let $E_k=L^{q_k}(\mathcal{T}_k,p_k;\mathbb{F})$ be a Haar block, with $1\leq q_k\leq\infty$
and Haar basis $(u_{k,1},\dots,u_{k,d_k})$, and let $(a_{k,r})_r$ be the weighted summing transform of
$(u_{k,j})_j$ with arbitrary nonzero weights. Let $X$ be $(\bigoplus_kE_k)_{\ell^p}$ for some
$1\leq p<\infty$, or $(\bigoplus_kE_k)_{c_0}$. Then the critical ideal $\mathcal{C}$ of the block basis
of the bases $(a_{k,r})$ is proper and an analytic P-ideal, with $\mathcal{C}=\mathcal{C}_2$ if
$\mathbb{F}=\mathbb{R}$ and $\mathcal{C}=\mathcal{C}_1$ if $\mathbb{F}=\mathbb{C}$; it is
$\boldsymbol{\Sigma}^0_2$ in the $\ell^p$ case and $\boldsymbol{\Pi}^0_3$ in the $c_0$ case. No bound on
the depths of the trees, the probabilities, the weights, or the exponents $q_k$ is assumed.
:::

:::{prf:proof}
By {prf:ref}`lem-outer-lattice-sum`(4), $\ell^p$ and $c_0$ are normalised Banach sequence lattices
and $X$ is the corresponding sum, whose block basis is the concatenation of the bases
({prf:ref}`lem-outer-lattice-sum`(3)). By {prf:ref}`lem-haar-remainder-compression`,
{prf:ref}`thm-lattice-compression-transfer` applies with $m=2$, respectively $m=1$. For the
concatenation it gives that $\mathcal{C}$ is proper and an analytic P-ideal equal to
$\mathcal{G}_m(\widehat{a})$, which is $\mathcal{C}_m$ by {prf:ref}`lem-global-local-covering`, and that
it is $\boldsymbol{\Pi}^0_3$. In the $\ell^p$ case it is $\boldsymbol{\Sigma}^0_2$ by
{prf:ref}`thm-block-critical-ideals`(1).
:::

Over the real field the bound two cannot be lowered: the blocks of
{prf:ref}`thm-strict-first-covering-width` have $\mathcal{C}_1\neq\mathcal{C}$. The local costs
of these blocks satisfy the following inequality.

:::{prf:corollary} Two vectors replace any number at a small cost
:label: cor-haar-width-two-costs

Let $E=L^q(\mathcal{T},p;\mathbb{F})$ be a Haar block, with $1\leq q\leq\infty$, and let $(a_r)$ be the
weighted summing transform of its Haar basis with nonzero weights, with remainders $R_r$. For $s\geq1$
and $B\subseteq\{1,\dots,D\}$ let $c_s(B)$ be the infimum of $\max_{i\leq s}\|v_i\|_q$ over
$v_1,\dots,v_s\in E$ with $\max_i\|R_rv_i\|_q\geq1$ for every $r\in B$, with $\inf\varnothing=\infty$;
this is the local covering cost of {prf:ref}`def-block-covering-costs` in a $c_0$-sum. If
$c_s(B)\leq1/(16(s+1))$, then

$$
c_2(B)\leq2s\,c_s(B)\quad\text{if }\mathbb{F}=\mathbb{R},\qquad
c_1(B)\leq2s\,c_s(B)\quad\text{if }\mathbb{F}=\mathbb{C}.\tag{HC}
$$
:::

:::{prf:proof}
If $B=\varnothing$, all costs vanish. Otherwise let $\varepsilon$ satisfy $c_s(B)<\varepsilon\leq1/(10(s+1))$, and let $v_1,\dots,v_s$ cover $B$ in
this sense with $\|v_i\|_q<\varepsilon$. With $B_r$ and $T_r$ as in
{prf:ref}`lem-haar-remainder-compression`, let $r\in B$; then $r<D$, as $R_D=0$, and for
$v=v_{r+1}$ and $\beta_r=\|a_r/t_{r+1}\|_q$,

$$
1\leq\max_i\|R_rv_i\|_q\leq2\varepsilon+\beta_r\max_i|c_v(v_i)|.
$$

Let $g^1$, $g^2$ and, over $\mathbb{C}$, $h$ be the functions of {prf:ref}`lem-planar-haar-compression` for the family
$(v_i)$; then $\|g^j\|_q\leq s\varepsilon$ and, in the complex case, $\|h\|_q\leq s\varepsilon$, and by (PC) some $j$ has
$|c_v(g^j)|\geq\max_i|c_v(v_i)|/\sqrt2$, while in the complex case $|c_v(h)|\geq\max_i|c_v(v_i)|$. As
$\|R_rg\|_q\geq\beta_r|c_v(g)|-\|B_rg\|_q$,

$$
\max_j\|R_rg^j\|_q\geq\frac{1-2\varepsilon}{\sqrt2}-2s\varepsilon
=\frac1{\sqrt2}-\varepsilon(\sqrt2+2s)>\frac1{\sqrt2}-\frac15>\frac12,
$$

since $\varepsilon(\sqrt2+2s)<2(s+1)\varepsilon\leq1/5$ and $1/\sqrt2>7/10$. In the complex case we also have
$\|R_rh\|_q\geq1-2\varepsilon-2s\varepsilon\geq4/5$. Thus $2g^1,2g^2$ cover $B$ over the reals,
and $2h$ covers $B$ over the complex field. Each new witness has norm at most
$2s\varepsilon$. Letting $\varepsilon$
decrease to $c_s(B)$, which is less than $1/(10(s+1))$, gives (HC).
:::

So in a $c_0$-sum of such blocks, if $\theta_{s,k_j}(B_j)\to0$ along a sequence of blocks, then
$\theta_{2,k_j}(B_j)\to0$, and $\theta_{1,k_j}(B_j)\to0$ over the complex field: there are no sets $B_j$
as in {prf:ref}`prop-c0-finite-obstruction`(1) for any $m\geq2$. The proof uses the means over the
subtrees and the single Haar coefficient in each remainder; compare
{prf:ref}`thm-hilbert-non-p-critical`, a block basis of an $\ell^2$-sum with
$\mathcal{C}_m\subsetneq\mathcal{C}_{m+1}$ for every $m$.

:::{prf:corollary} Interleavings of Haar summing transforms
:label: cor-interleaved-haar-p

Let the Haar blocks $E_k$, their bases $(a_{k,r})$, and $X$ be as in
{prf:ref}`thm-haar-width-two-barrier`, let $\widehat{a}$ be the biorthogonal system defined by an
order-preserving interleaving of the bases $(a_{k,r})$, and suppose that the error ideal $\mathcal{E}$
of its remainders is proper. Then $\widehat{a}$ is an ideal Schauder basis with continuous coordinates,
and its critical ideal $\mathcal{E}$ is an analytic P-ideal, with $\mathcal{E}=\mathcal{G}_2(\widehat{a})$
if $\mathbb{F}=\mathbb{R}$ and $\mathcal{E}=\mathcal{G}_1(\widehat{a})$ if $\mathbb{F}=\mathbb{C}$; it is
$\boldsymbol{\Sigma}^0_2$ in the $\ell^p$ case and $\boldsymbol{\Pi}^0_3$ in the $c_0$ case. The
dimensions $d_k$ need not be bounded.
:::

:::{prf:proof}
By {prf:ref}`lem-outer-lattice-sum`(4) and {prf:ref}`lem-haar-remainder-compression`,
{prf:ref}`thm-lattice-compression-transfer` applies with $m=2$, respectively $m=1$, and gives all
the assertions but the $\boldsymbol{\Sigma}^0_2$ bound, which {prf:ref}`cor-sum-compact` gives in
the $\ell^p$ case for every enumeration with a proper critical ideal.
:::

(sec-hst-burkholder)=
## Burkholder's inequality and compact ranges of exponents

:::{prf:theorem} Burkholder's inequality for differentially subordinate martingales
:label: thm-burkholder-haar

Let $(\Omega,\mathcal{F},P)$ be a probability space with a filtration $(\mathcal{F}_n)_{n\geq0}$, let
$1<p<\infty$, and put $p^*=\max\{p,p/(p-1)\}$. Let $(f_n)_{n\geq0}$ and $(g_n)_{n\geq0}$ be martingales
with values in $\mathbb{F}$, and put $d_0=f_0$, $e_0=g_0$, $d_n=f_n-f_{n-1}$, and $e_n=g_n-g_{n-1}$
for $n\geq1$. If $|e_n|\leq|d_n|$ almost surely for every $n\geq0$, then

$$
\sup_n\Bigl(\int|g_n|^p\,dP\Bigr)^{1/p}\leq(p^*-1)\sup_n\Bigl(\int|f_n|^p\,dP\Bigr)^{1/p},
$$

where the suprema may be infinite. This theorem is given here without proof.
:::

:::{prf:corollary} Haar blocks with exponents in a compact interval
:label: cor-haar-compact-exponents-width-one

Let $1<q_-\leq q_+<\infty$ and $K=\max\{q_+,q_-/(q_--1)\}-1$.

1. If $q_-\leq q\leq q_+$, every Haar basis of a Haar block $L^q(\mathcal{T},p;\mathbb{F})$ has the
   scalar contraction constant $K$.
2. Fix an integer $n\geq1$ independently of $k$. For every $k$ let $E_k=L^{q_k}(\mathcal{T}_k,p_k;\mathbb{F})$ be a Haar block with
   $q_-\leq q_k\leq q_+$ and Haar basis $(u_{k,j})_j$, and let $(e_{k,r})_r$ arise from
   $(u_{k,j})_j$ by $n$ successive weighted summing transforms, with arbitrary nonzero weights at
   every stage. Then the conclusions of {prf:ref}`thm-sparse-remainders-width-one` and
   {prf:ref}`cor-lattice-sparse-width-one` hold for the bases $(e_{k,r})$; in particular the
   critical ideal $\mathcal{C}$ of their block basis in an $\ell^p$-sum, $1\leq p<\infty$, or a
   $c_0$-sum satisfies $\mathcal{C}=\mathcal{C}_1$ and is an analytic P-ideal.

The finite binary trees, the probabilities, and the parent-before-child orders are arbitrary.
:::

:::{prf:proof}
(1) Let $q^*=\max\{q,q/(q-1)\}$. As $q\mapsto q$ increases and $q\mapsto q/(q-1)$ decreases on
$(1,\infty)$, $q^*-1\leq K$; and $K\geq q^*-1\geq1$. Let $(u_1,\dots,u_D)$ be a Haar basis of $L^q(\mathcal{T},p;\mathbb{F})$,
with partial sums $Q_r$, let $f=\sum_jc_ju_j$, and let $\lambda_j\in\mathbb{F}$ with $|\lambda_j|\leq1$; put
$g=\sum_j\lambda_jc_ju_j$. With $\pi_r$ as in {prf:ref}`lem-haar-basis-averages`, let $\mathcal{G}_r$ be
the $\sigma$-algebra of the unions of sets of $\pi_r$, and let $\mathcal{F}_n=\mathcal{G}_{\min\{n+1,D\}}$
for $n\geq0$, a filtration on the set of leaves with the probability measure $P$, as $\pi_{r+1}$ refines
$\pi_r$ ({prf:ref}`lem-haar-basis-averages`(1)). Put $f_n=Q_{\min\{n+1,D\}}f$ and
$g_n=Q_{\min\{n+1,D\}}g$. These functions are $\mathcal{F}_n$-measurable, being constant on the sets of
the partition, and by {prf:ref}`lem-haar-basis-averages`(3)
$\mathbb{E}(h\mid\mathcal{G}_r)=Q_rh$ for every $h$; as partial sums of a basis satisfy
$Q_sQ_t=Q_{\min\{s,t\}}$, $(f_n)$ and $(g_n)$ are martingales. Their differences are $d_0=c_1u_1$,
$d_n=c_{n+1}u_{n+1}$ for $1\leq n<D$, and $d_n=0$ for $n\geq D$, and $e_n=\lambda_{n+1}d_n$ for $n<D$ and
$e_n=0$ for $n\geq D$; so $|e_n|\leq|d_n|$ everywhere. By {prf:ref}`thm-burkholder-haar` with $p=q$,
and since $\|Q_rf\|_q\leq\|f\|_q$ ({prf:ref}`lem-haar-basis-averages`(3)) while $f_{D-1}=f$ and
$g_{D-1}=g$,

$$
\|g\|_q\leq\sup_n\|g_n\|_q\leq(q^*-1)\sup_n\|f_n\|_q=(q^*-1)\|f\|_q\leq K\|f\|_q,
$$

which is (UC).

(2) By (1), the bases $(u_{k,j})$ have the common scalar contraction constant $K$, and
{prf:ref}`cor-iterated-summing-width-one`, with $n$ transforms, gives the conclusions.
:::

For exponents in a compact subinterval of $(1,\infty)$, a fixed number of summing transforms therefore
needs one vector; at the exponent $\infty$ one transform already needs two real vectors
({prf:ref}`thm-strict-first-covering-width`).

(sec-hst-graphs)=
## Tree decompositions, minors, and the Gram dimension

:::{prf:definition} Trees of bags and tree decompositions
:label: def-tree-of-bags

Let $U$ be a finite set. A *tree of bags* of $U$ is a finite tree $S$ with a family
$(B_s)_{s\in V(S)}$ of subsets of $U$, the *bags*, such that for every $u\in U$ the set
$\{s:u\in B_s\}$ of the bags that contain $u$ is nonempty and connected in $S$. A *tree
decomposition* of a finite graph $G$ is a tree of bags of $V(G)$ in which both ends of every edge of $G$
lie in a common bag.
:::

:::{prf:definition} Minors, clique sums, and tree-width
:label: def-graph-minor

Let $G$ be a finite graph. The graphs $G-e$ and $G-v$, for an edge $e$ and a vertex $v$, arise by
*deleting* $e$ and $v$ ({prf:ref}`def-subgraph`). For an edge $e=vw$, the graph $G/e$ arises
by *contracting* $e$: its vertices are those of $G-\{v,w\}$ and a new vertex $x_e$, its edges are
those of $G-\{v,w\}$ and the edges $x_ey$ for the vertices $y\notin\{v,w\}$ adjacent to $v$ or to $w$. A
graph $H$ is a *minor* of $G$ if $H$ is isomorphic to a graph obtained from $G$ by successively
deleting and contracting edges and deleting vertices.

Let $G_1$ and $G_2$ be graphs such that $V(G_1)\cap V(G_2)$ is a clique in both. Their *clique sum*
is the graph with vertex set $V(G_1)\cup V(G_2)$ and set of edges $E(G_1)\cup E(G_2)$. The
*tree-width* $\mathrm{tw}(G)$ of $G$ is the least integer $k\geq0$ such that $G$ is a subgraph of a
graph obtained from complete graphs with $k+1$ vertices by successive clique sums. For $n\geq1$, $K_n$
is a complete graph with $n$ vertices, and $K_{2,2,2}$ is a complete multipartite graph with three
parts of two elements.
:::

:::{prf:definition} Gram dimension
:label: def-gram-dimension

Let $G$ be a finite graph with at least one vertex. Its *Gram dimension* $\mathrm{gd}(G)$ is the
least integer $k\geq1$ such that for every positive semidefinite matrix $X\in M_{V(G)}(\mathbb{R})$ there
is a positive semidefinite matrix $X'\in M_{V(G)}(\mathbb{R})$ of rank at most $k$ with $X'_{vv}=X_{vv}$
for every vertex $v$ and $X'_{vw}=X_{vw}$ for every edge $vw$.
:::

The least integer exists, since $X'=X$ has rank at most $|V(G)|$.

:::{prf:proposition} Gram dimension, tree-width, and forbidden minors
:label: prop-gram-dimension-minors

Let $G$ be a finite graph with at least one vertex.

1. $\mathrm{gd}(G)\leq\mathrm{tw}(G)+1$.
2. For $k\in\{1,2,3\}$, $\mathrm{gd}(G)\leq k$ if and only if $G$ has no minor $K_{k+1}$.
3. $\mathrm{gd}(G)\leq4$ if and only if $G$ has neither $K_5$ nor $K_{2,2,2}$ as a minor.

This proposition is given here without proof.
:::

(sec-hst-gram)=
## Gluing Gram matrices and joint compression

:::{prf:lemma} Gluing Gram matrices of bounded rank along a tree
:label: lem-rank-bounded-gram-gluing

Let $I$ be a countable set and let $(x_u)_{u\in B}$ be a finite family in $\ell^2(I;\mathbb{F})$.

1. The Gram matrix of $(x_u)_{u\in B}$ is positive semidefinite, and its rank is the dimension of
   the linear span of the vectors $x_u$.
2. Let $S$ with the bags $(B_s)$ be a tree of bags of a finite set $U$, let $x_u\in\ell^2(I;\mathbb{F})$
   for $u\in U$, and let $m\geq1$. If the Gram matrix of $(x_u)_{u\in B_s}$ has rank at most $m$ for every
   vertex $s$ of $S$, then there are vectors $y_u\in\mathbb{F}^m$, for $u\in U$, with

   $$
     \langle y_u,y_{u'}\rangle=\langle x_u,x_{u'}\rangle\qquad\text{whenever $u$ and $u'$ lie in a common bag.}
   $$

   In particular every linear relation $\sum_{u\in B_s}\lambda_ux_u=0$ within one bag also holds for the
   vectors $y_u$.
:::

:::{prf:proof}
(1) Let $G$ be the Gram matrix. Its entries satisfy $G_{u'u}=\langle x_u,x_{u'}\rangle=\overline{G_{uu'}}$,
and for $\lambda\in\mathbb{F}^B$,

$$
(G\lambda)_u=\Bigl\langle\sum_{u'}\lambda_{u'}x_{u'},x_u\Bigr\rangle,\qquad
\lambda^*G\lambda=\Bigl|\sum_u\lambda_ux_u\Bigr|^2\geq0 .
$$

So $G$ is positive semidefinite, and $G\lambda=0$ if and only if $\sum_u\lambda_ux_u=0$. By
{prf:ref}`thm-rank-nullity`, applied to $G$ and to the linear map $\lambda\mapsto\sum_u\lambda_ux_u$ of
$\mathbb{F}^B$ onto the span, both the rank of $G$ and the dimension of the span are $|B|$ minus the
dimension of this common kernel.

(2) First, each bag is realised in $\mathbb{F}^m$. By (1) and
{prf:ref}`thm-characterisations-of-positive-semidefinite-matrices`, applied with the set
$\{1,\dots,m\}$, whose size is at least the rank, the Gram matrix of $(x_u)_{u\in B_s}$ equals $M^*M$
for a matrix $M$ with rows indexed by $\{1,\dots,m\}$ and columns indexed by $B_s$; its columns
$z^s_u\in\mathbb{F}^m$ satisfy $\langle z^s_u,z^s_{u'}\rangle=\langle x_u,x_{u'}\rangle$ for
$u,u'\in B_s$.

Second, if $(z_u)_{u\in O}$ and $(y_u)_{u\in O}$ are finite families in $\mathbb{F}^m$ with
$\langle z_u,z_{u'}\rangle=\langle y_u,y_{u'}\rangle$ for all $u,u'\in O$, there is a linear map
$\Phi\colon\mathbb{F}^m\to\mathbb{F}^m$ preserving inner products with $\Phi z_u=y_u$ for $u\in O$.
Indeed, as $|\sum_u\mu_uy_u|^2=|\sum_u\mu_uz_u|^2$ for all scalars $\mu_u$, the map
$\Phi_0\colon\sum_u\lambda_uz_u\mapsto\sum_u\lambda_uy_u$ from the span $Z$ of the $z_u$ onto the span
$Y$ of the $y_u$ is well defined; it is linear and preserves inner products. A family $(e_1,\dots,e_j)$
with $\langle e_i,e_l\rangle=\delta_{il}$ is linearly independent, and if it lies in a subspace $W$ of
dimension greater than $j$, the linear map $w\mapsto(\langle w,e_i\rangle)_{i\leq j}$ from $W$ to
$\mathbb{F}^j$ has a nonzero kernel by {prf:ref}`thm-rank-nullity`, which contains a vector $e_{j+1}$
with $|e_{j+1}|=1$. Starting with the empty family, $Z$ thus has a basis $(e_1,\dots,e_k)$ of this kind;
the vectors $f_i=\Phi_0e_i$ form a family of the same kind that spans $Y$; and both extend in the same
way to bases $(e_i)_{i\leq m}$ and $(f_i)_{i\leq m}$ of $\mathbb{F}^m$ of this kind. The linear map
$\Phi$ with $\Phi e_i=f_i$ preserves inner products and agrees with $\Phi_0$ on $Z$.

Third, list the vertices of $S$ as $s_0,\dots,s_N$ such that every $s_i$ with $i\geq1$ has exactly one
neighbour $s_{\rho(i)}$ among $s_0,\dots,s_{i-1}$: if $N\geq1$, $S$ has a leaf, removing it leaves a
tree ({prf:ref}`prop-tree-leaves`), and the leaf is listed last. Then $\{s_0,\dots,s_i\}$ is
connected for every $i$. If $u\in B_{s_i}\cap B_{s_j}$ with $j<i$, then $u\in B_{s_{\rho(i)}}$: a
shortest walk from $s_j$ to $s_i$ through bags containing $u$ is a path in $S$, and so is a shortest walk
from $s_j$ to $s_i$ through $s_0,\dots,s_i$, whose last edge is $s_{\rho(i)}s_i$; by
{prf:ref}`thm-tree-characterisations` the two paths coincide.

Now choose the vectors $y_u$ for the labels of $B_{s_0}$, then for the new labels of $B_{s_1}$, and so
on, such that after step $i$ the required identity holds within $B_{s_0},\dots,B_{s_i}$. Put
$y_u=z^{s_0}_u$ for $u\in B_{s_0}$. At step $i\geq1$, the set $O$ of the labels of $B_{s_i}$ that lie in
earlier bags is contained in $B_{s_{\rho(i)}}$, so $\langle y_u,y_{u'}\rangle=\langle x_u,x_{u'}\rangle
=\langle z^{s_i}_u,z^{s_i}_{u'}\rangle$ for $u,u'\in O$. Let $\Phi$ be a map as above with
$\Phi z^{s_i}_u=y_u$ for $u\in O$, and put $y_u=\Phi z^{s_i}_u$ for the other labels $u$ of $B_{s_i}$.
Then $y_u=\Phi z^{s_i}_u$ for every $u\in B_{s_i}$, and the identity holds within $B_{s_i}$. As every
label lies in some bag, all labels are assigned. The last assertion holds because
$|\sum_{u\in B_s}\lambda_uy_u|^2$ and $|\sum_{u\in B_s}\lambda_ux_u|^2$ are the same expression in the
inner products of the labels of $B_s$.
:::

:::{prf:definition} Haar coefficient remainders, interaction graphs, and Haar bag systems
:label: def-haar-bag-system

Let $\mathcal{T}$ be a finite binary tree with a probability $p$ and a Haar system. Its *labels* are
distinct symbols $V_v$, for the nodes $v$, and $C_v$, for the internal nodes $v$. For a countable set $I$
and a function $F\colon\Omega\to\ell^2(I;\mathbb{F})$, the *label vectors* of $F$ are
$x_{V_v}=m_v(F)$ and $x_{C_v}=c_v(F)$ in $\ell^2(I;\mathbb{F})$. Let $\mathcal{J}$ be a family of sets of
internal nodes.

1. The *interaction graph* of $\mathcal{J}$ is the graph on the internal nodes in which every
   internal node other than $\varnothing$ is adjacent to its parent, and any two different elements of a
   set in $\mathcal{J}$ are adjacent. The *augmented graph* of $\mathcal{J}$ is the graph on the
   labels in which every set $\{V_v,C_v,V_z\}$, for an internal node $v$ and a child $z$ of $v$, and every
   set $\{C_v:v\in J\}$, for $J\in\mathcal{J}$, is a clique, and which has no other edges.
2. A *Haar bag system* for $\mathcal{J}$ is a tree of bags of the labels in which every set
   $\{V_v,C_v,V_z\}$, for an internal node $v$ and a child $z$ of $v$, lies in a bag, and the labels
   $C_v$ and $C_w$ lie in a common bag whenever $v$ and $w$ belong to a common set $J\in\mathcal{J}$. It
   has *rank at most $m$* if, for every countable set $I$ and every $F\colon\Omega\to\ell^2(I;\mathbb{F})$,
   the Gram matrix of the label vectors of $F$ in each bag has rank at most $m$.
3. Let $E=L^q(\mathcal{T},p;\mathbb{F})$ be a Haar block, with Haar basis for the order
   $v_2,\dots,v_D$ and partial sums $Q_r$. An ordered basis of $E$ has *Haar coefficient
   remainders* with the *windows* $J_r$, which are sets of internal nodes for $1\leq r<D$, if
   there are functions $b_{r,v}\in E$ such that its remainders satisfy

   $$
     R_rf=f-Q_rf+\sum_{v\in J_r}c_v(f)\,b_{r,v}\qquad(f\in E,\ 1\leq r<D).\tag{GR}
   $$

   The interaction graph, the augmented graph, and the Haar bag systems of the basis are those of
   $\mathcal{J}=\{J_r:1\leq r<D\}$. These graphs refer to the chosen windows, which need not be unique.
:::

By {prf:ref}`lem-haar-remainder-compression`, a weighted summing transform of a Haar basis has Haar
coefficient remainders with the windows $\{v_{r+1}\}$. For $D>1$ its interaction graph is the tree of the internal
nodes. For $D=1$ the interaction graph is empty.

:::{prf:lemma} Joint compression of Haar coefficients
:label: lem-haar-gram-compression

Let $\mathcal{T}$ be a finite binary tree with a probability $p$ and a Haar system, let $\mathcal{J}$ be a
family of sets of internal nodes, let $m\geq1$, let $I$ be a countable set, and let
$F\colon\Omega\to\ell^2(I;\mathbb{F})$, with label vectors $x_u$.

1. Suppose that $y_u\in\mathbb{F}^m$ satisfy $\langle y_u,y_{u'}\rangle=\langle x_u,x_{u'}\rangle$
   whenever $u=u'$, or $u,u'\in\{V_v,C_v,V_z\}$ for an internal node $v$ and a child $z$ of $v$, or
   $u=C_v$ and $u'=C_w$ with $v$ and $w$ in a common set $J\in\mathcal{J}$. Then the function
   $g\colon\Omega\to\mathbb{F}^m$ with $g(\omega)=y_{V_\omega}$ satisfies $m_v(g)=y_{V_v}$ and
   $c_v(g)=y_{C_v}$ for all nodes and internal nodes $v$, and

   $$
     |g(\omega)|=|F(\omega)|,\qquad\langle c_v(g),c_w(g)\rangle=\langle c_v(F),c_w(F)\rangle\tag{GC}
   $$

   for every leaf $\omega$ and all $v$ and $w$ that are equal or lie in a common set of $\mathcal{J}$.
2. Such vectors $y_u$ exist if the interaction graph of $\mathcal{J}$ has a tree decomposition with
   bags of at most $w$ elements and $m\geq\max\{3,2w\}$, or if $\mathcal{J}$ has a Haar bag system of
   rank at most $m$.
3. Suppose that vectors as in (1) exist for every countable $I$ and every $F$. Let $1\leq q\leq\infty$
   and let $(f^\alpha)_{\alpha\in I}$ be a finite or infinite sequence in $L^q(\mathcal{T},p;\mathbb{F})$
   with $\sum_\alpha\|f^\alpha\|_q<\infty$. Then there are $g^1,\dots,g^m\in L^q(\mathcal{T},p;\mathbb{F})$
   with $\|g^l\|_q\leq\sum_\alpha\|f^\alpha\|_q$ such that for every $J\in\mathcal{J}$, all functions
   $b_v\colon\Omega\to\mathbb{F}$ for $v\in J$, and $Tf=\sum_{v\in J}c_v(f)b_v$,

   $$
     \sum_\alpha|Tf^\alpha(\omega)|^2=\sum_{l\leq m}|Tg^l(\omega)|^2\quad(\omega\in\Omega),\tag{GD}
   $$

   and $\|Tf^\alpha\|_q\leq\sum_{l\leq m}\|Tg^l\|_q$ for all $\alpha$.
:::

:::{prf:proof}
(1) Put $Q_v=y_{V_v}$ and $D_v=y_{C_v}$. For an internal node $v$ and a child $z$, the number
$|Q_z-Q_v-h_v(z)D_v|^2$ is an expression in the inner products of the labels $V_v$, $C_v$, and $V_z$,
with real coefficients, as $h_v(z)$ is real; so it equals
$|m_z(F)-m_v(F)-h_v(z)c_v(F)|^2$, which is $0$ by (MR) ({prf:ref}`lem-haar-basis-averages`(4)). Hence
$Q_z=Q_v+h_v(z)D_v$. As in the proof of {prf:ref}`lem-planar-haar-compression`, induction from the
leaves gives $m_v(g)=Q_v$ for every node $v$, since $m_v(h_v)=0$, and then $c_v(g)=D_v$. Now
$|g(\omega)|^2=\langle y_{V_\omega},y_{V_\omega}\rangle=|m_\omega(F)|^2=|F(\omega)|^2$, and
$\langle c_v(g),c_w(g)\rangle=\langle D_v,D_w\rangle=\langle c_v(F),c_w(F)\rangle$ for the stated $v$
and $w$.

(2) Under the second hypothesis, {prf:ref}`lem-rank-bounded-gram-gluing`(2) gives the vectors. Under
the first, if $\mathcal{T}$ has no internal node, then $\Omega=\{\varnothing\}$ and the vector
$y_{V_\varnothing}=(|F(\varnothing)|,0,\dots,0)$ will do. Otherwise let $S$ with bags $(B_s)$ be the
tree decomposition, and form a tree $S'$ by adding, for every leaf $z\neq\varnothing$ of $\mathcal{T}$,
with parent $v$, a new vertex $t_z$ joined to one vertex $s$ with $v\in B_s$; give $s\in V(S)$ the bag
$B'_s=\{V_v,C_v:v\in B_s\}$ and $t_z$ the bag $\{V_v,C_v,V_z\}$. Adding a vertex joined to one vertex
keeps a graph a tree. The bags containing $V_v$ or $C_v$, for an internal node $v$, are those of the
vertices $s$ with $v\in B_s$, which form a nonempty connected set, and some vertices $t_z$ joined to
them; the label $V_z$ of a leaf $z\neq\varnothing$ lies only in the bag of $t_z$. If $z$ is an internal
child of $v$, then $vz$ is an edge of the interaction graph, so $v$ and $z$ lie in a common bag $B_s$ and
$\{V_v,C_v,V_z\}\subseteq B'_s$; and if $v$ and $w$ are different elements of a set in $\mathcal{J}$,
then $vw$ is an edge, and $C_v$ and $C_w$ lie in a common bag. So the bags $B'_s$ and those of the
$t_z$ form a Haar bag system for $\mathcal{J}$, each bag has at most $\max\{3,2w\}\leq m$ labels, and
its Gram matrices have rank at most $m$. {prf:ref}`lem-rank-bounded-gram-gluing`(2) gives the vectors.

(3) For every leaf $\omega$, $|f^\alpha(\omega)|\leq p(\omega)^{-1/q}\|f^\alpha\|_q$, so
$\sum_\alpha|f^\alpha(\omega)|<\infty$ and $F(\omega)=(f^\alpha(\omega))_\alpha$ lies in
$\ell^2(I;\mathbb{F})$ ({prf:ref}`ex-sequence-spaces`). Let $g$ be as in (1), and let $g^l$ be its
coordinates. Means and Haar coefficients are computed in each coordinate, so $c_v(F)$ is the family
$(c_v(f^\alpha))_\alpha$ and $c_v(g)=(c_v(g^l))_l$. For $J\in\mathcal{J}$ and $T$ as stated,

$$
\sum_\alpha|Tf^\alpha(\omega)|^2=\sum_{v,w\in J}b_v(\omega)\overline{b_w(\omega)}\,\langle c_v(F),c_w(F)\rangle,
$$

since every series $\sum_\alpha c_v(f^\alpha)\overline{c_w(f^\alpha)}$ converges absolutely, and in the
same way $\sum_l|Tg^l(\omega)|^2$ is the same expression in the numbers $\langle c_v(g),c_w(g)\rangle$;
so (GD) follows from (GC). Hence

$$
|Tf^\alpha(\omega)|\leq\Bigl(\sum_l|Tg^l(\omega)|^2\Bigr)^{1/2}\leq\sum_l|Tg^l(\omega)|,
$$

and
$\|Tf^\alpha\|_q\leq\sum_l\|Tg^l\|_q$ by taking maxima for $q=\infty$ and otherwise by {prf:ref}`thm-minkowski-sums`, as $\|\cdot\|_q$ is monotone in the
absolute values. Finally $|g^l(\omega)|\leq|g(\omega)|=|F(\omega)|\leq\sum_\alpha|f^\alpha(\omega)|$, and
$\|g^l\|_q\leq\sum_\alpha\|f^\alpha\|_q$ follows as in the proof of
{prf:ref}`lem-planar-haar-compression`.
:::

:::{prf:lemma} Compression from the Gram dimension of the augmented graph
:label: lem-augmented-gram-compression

Let $\mathbb{F}=\mathbb{R}$, let $\mathcal{T}$ be a finite binary tree with a probability and a Haar system,
let $\mathcal{J}$ be a family of sets of internal nodes, and suppose that the augmented graph $H$ of
$\mathcal{J}$ satisfies $\mathrm{gd}(H)\leq m$. Then for every countable set $I$ and every
$F\colon\Omega\to\ell^2(I;\mathbb{R})$ there are vectors $y_u\in\mathbb{R}^m$ as in
{prf:ref}`lem-haar-gram-compression`(1); so the conclusions of parts (1) and (3) of that lemma hold.
:::

:::{prf:proof}
The Gram matrix $X$ of the label vectors of $F$ is a real positive semidefinite matrix indexed by the
vertices of $H$ ({prf:ref}`lem-rank-bounded-gram-gluing`(1)). By {prf:ref}`def-gram-dimension` there
is a positive semidefinite matrix $X'$ of rank at most $m$ that agrees with $X$ on the diagonal and on
the edges of $H$, and by
{prf:ref}`thm-characterisations-of-positive-semidefinite-matrices`, applied with the set
$\{1,\dots,m\}$, $X'=M^{\mathsf T}M$ for a real matrix $M$ with $m$ rows. Its columns $y_u\in\mathbb{R}^m$
satisfy $\langle y_u,y_{u'}\rangle=X'_{uu'}$. As every set $\{V_v,C_v,V_z\}$ and every set
$\{C_v:v\in J\}$ is a clique of $H$, these vectors are as in {prf:ref}`lem-haar-gram-compression`(1).
:::

The augmented graph contains the labels of the means and of the leaves: a graph on the coefficients
alone does not record the relations (MR). For each real partial matrix on the augmented graph that admits a positive semidefinite
completion, there is such a completion of rank at most the Gram dimension. A Haar bag system needs a bound only for
the Gram matrices of label vectors, which satisfy the linear relations (MR); the two criteria are
complementary.

(sec-hst-interaction)=
## Bounded interaction and banded changes of basis

:::{prf:theorem} Bounded interaction bounds the covering width
:label: thm-haar-interaction-p

For every $k$ let $E_k=L^{q_k}(\mathcal{T}_k,p_k;\mathbb{F})$ be a Haar block, with $1\leq q_k\leq\infty$ and
partial sums $Q_{k,r}$ of its Haar basis, and let $(e_{k,r})_{r\leq d_k}$ be an ordered basis of $E_k$ with
Haar coefficient remainders. Let $m\geq1$, and suppose that for every $k$ the interaction graph of
$(e_{k,r})_r$ has a tree decomposition with bags of at most $w_k$ elements and $\max\{3,2w_k\}\leq m$, or
$(e_{k,r})_r$ has a Haar bag system of rank at most $m$, or $\mathbb{F}=\mathbb{R}$ and the augmented graph
$H_k$ of $(e_{k,r})_r$ satisfies $\mathrm{gd}(H_k)\leq m$.

1. The operators $B_{k,r}=\mathrm{id}_{E_k}-Q_{k,r}$ and $T_{k,r}=R_{k,r}-B_{k,r}$, for $0\leq r\leq d_k$,
   satisfy the hypotheses of {prf:ref}`thm-lattice-compression-transfer` with $L=2$, $C=H=1$, and
   this $m$.
2. For $s\geq1$ and $B\subseteq\{1,\dots,d_k\}$, let $c_{s,k}(B)$ be the local covering cost of
   {prf:ref}`def-block-covering-costs` in a $c_0$-sum: the infimum of $\max_{i\leq s}\|v_i\|$ over
   the vectors $v_1,\dots,v_s\in E_k$ with $\max_i\|R_{k,r}v_i\|\geq1$ for every $r\in B$. Then

   $$
     c_{s,k}(B)\leq\frac1{8m(s+1)}\quad\Longrightarrow\quad c_{m,k}(B)\leq2ms\,c_{s,k}(B).\tag{GW}
   $$
3. Let $X$ be $(\bigoplus_kE_k)_{\ell^p}$ for some $1\leq p<\infty$, or $(\bigoplus_kE_k)_{c_0}$. The
   critical ideal $\mathcal{C}$ of the block basis of the bases $(e_{k,r})$ is proper and an analytic
   P-ideal with $\mathcal{C}=\mathcal{C}_m$; it is $\boldsymbol{\Sigma}^0_2$ in the $\ell^p$ case and
   $\boldsymbol{\Pi}^0_3$ in the $c_0$ case.
4. In the same space, let $\widehat{a}$ be the biorthogonal system defined by an order-preserving
   interleaving of the bases $(e_{k,r})$, and suppose that the error ideal $\mathcal{E}$ of its remainders
   is proper. Then $\widehat{a}$ is an ideal Schauder basis with continuous coordinates, and
   $\mathcal{E}$ is an analytic P-ideal with $\mathcal{E}=\mathcal{G}_m(\widehat{a})$; it is
   $\boldsymbol{\Sigma}^0_2$ in the $\ell^p$ case and $\boldsymbol{\Pi}^0_3$ in the $c_0$ case.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-haar-basis-averages`(3), $\|B_{k,r}\|\leq2$. As $Q_{k,0}=0$ and
$Q_{k,d_k}$ is the identity, $T_{k,0}=0$ and $T_{k,d_k}=0$; and by (GR),
$T_{k,r}f=\sum_{v\in J_{k,r}}c_v(f)b_{k,r,v}$ for $1\leq r<d_k$. By
{prf:ref}`lem-haar-gram-compression`(2), or by {prf:ref}`lem-augmented-gram-compression`, part (3) of
{prf:ref}`lem-haar-gram-compression` applies to the family of the windows of the $k$th basis: every
finite or infinite sequence $(f^\alpha)$ in $E_k$ with $\sum_\alpha\|f^\alpha\|<\infty$ admits
$g^1,\dots,g^m$ with $\|g^l\|\leq\sum_\alpha\|f^\alpha\|$ and, by that part for $J=J_{k,r}$,
$\|T_{k,r}f^\alpha\|\leq\sum_l\|T_{k,r}g^l\|$ for $1\leq r<d_k$; for $r=0$ and $r=d_k$ this is trivial.

(2) If $B=\varnothing$ both costs are $0$. Otherwise let $\varepsilon$ satisfy
$c_{s,k}(B)<\varepsilon\leq1/(5m(s+1))$, and let $v_1,\dots,v_s$ with $\|v_i\|<\varepsilon$ satisfy
$\max_i\|R_{k,r}v_i\|\geq1$ for $r\in B$. Let $g^1,\dots,g^m$ be as in (1) for this family, so that
$\|g^l\|\leq s\varepsilon$. For $r\in B$, $1\leq\max_i\|R_{k,r}v_i\|\leq2\varepsilon+\max_i\|T_{k,r}v_i\|$, so
some $l$ has $\|T_{k,r}g^l\|\geq(1-2\varepsilon)/m$, and

$$
\|R_{k,r}g^l\|\geq\|T_{k,r}g^l\|-\|B_{k,r}g^l\|\geq\frac{1-2\varepsilon}{m}-2s\varepsilon\geq\frac1{2m},
$$

since $2\varepsilon(1+ms)\leq2\varepsilon m(s+1)\leq2/5<1/2$. So $2mg^1,\dots,2mg^m$ cover $B$, with norms
at most $2ms\varepsilon$. As $c_{s,k}(B)<1/(5m(s+1))$, $\varepsilon$ may decrease to $c_{s,k}(B)$, which
gives (GW).

(3) and (4) By {prf:ref}`lem-outer-lattice-sum`(3) and (4), $X$ is the sum over the normalised Banach
sequence lattice $\ell^p$ or $c_0$, and its block basis is the concatenation. By (1),
{prf:ref}`thm-lattice-compression-transfer` applies. It gives (4), with the
$\boldsymbol{\Sigma}^0_2$ bound in the $\ell^p$ case from {prf:ref}`cor-sum-compact`, and for the
concatenation it shows that $\mathcal{C}$ is proper and an analytic P-ideal equal to
$\mathcal{G}_m(\widehat{a})$, which is $\mathcal{C}_m$ by {prf:ref}`lem-global-local-covering`, and that
it is $\boldsymbol{\Pi}^0_3$; in the $\ell^p$ case it is $\boldsymbol{\Sigma}^0_2$ by
{prf:ref}`thm-block-critical-ideals`(1).
:::

:::{prf:theorem} Banded changes of depth-first Haar bases
:label: thm-rank-sensitive-haar

For every $k$ let $E_k=L^{q_k}(\mathcal{T}_k,p_k;\mathbb{F})$ be a Haar block, with $1\leq q_k\leq\infty$,
whose Haar basis $(u_{k,1},\dots,u_{k,d_k})$ is in the depth-first order $v_{k,2},\dots,v_{k,d_k}$ of the
internal nodes. Let $d\geq2$ be an integer, let $M_k$ be invertible upper triangular $d_k\times d_k$ matrices with

$$
(M_k^{-1})_{ij}=0\qquad\text{whenever }j-i>d,
$$

and put $e_{k,r}=\sum_i(M_k)_{ir}u_{k,i}$.

1. The bases $(e_{k,r})_r$ have Haar coefficient remainders with the windows
   $J_{k,r}=\{v_{k,j}:r<j\leq\min\{r+d,d_k\}\}$, and Haar bag systems of rank at most $3d-2$. So the
   conclusions of {prf:ref}`thm-haar-interaction-p` hold with $m=3d-2$.
2. If $(e_{k,r})_r$ arises from $(u_{k,j})_j$ by $d$ successive weighted summing transforms, with
   arbitrary nonzero weights at every stage, then the matrices $M_k$ satisfy these hypotheses. In
   particular, for two successive weighted summing transforms, the critical ideal $\mathcal{C}$ of the
   block basis in an $\ell^p$-sum, $1\leq p<\infty$, or a $c_0$-sum satisfies $\mathcal{C}=\mathcal{C}_4$,
   and every order-preserving interleaving with a proper error ideal $\mathcal{E}$ satisfies
   $\mathcal{E}=\mathcal{G}_4$.

No bound on the depths of the trees, the probabilities, the entries of the matrices, the weights, or
the exponents $q_k$ is assumed.
:::

:::{prf:proof}
Fix $k$ and drop it from the notation; let $D=d_k$, $M=M_k$, and let $P_r$ and $R_r=\mathrm{id}-P_r$ be
the partial sums and the remainders of $(e_r)$.

*The remainders.* As $M$ is invertible and upper triangular, $e_1,\dots,e_r$ span the same space as
$u_1,\dots,u_r$, and $u_j=\sum_i(M^{-1})_{ij}e_i$, so $P_ru_j=\sum_{i\leq r}(M^{-1})_{ij}e_i$. If $j\leq r$,
then $P_ru_j=u_j=Q_ru_j$; if $j>r+d$, then $(M^{-1})_{ij}=0$ for $i\leq r$, and $P_ru_j=0=Q_ru_j$. Hence,
for $1\leq r<D$ and with $u_j^*=c_{v_j}$ ({prf:ref}`lem-haar-basis-averages`(2)),

$$
R_rf=f-Q_rf+(Q_r-P_r)f=f-Q_rf-\sum_{r<j\leq\min\{r+d,D\}}c_{v_j}(f)\,P_ru_j,
$$

which is (GR) with the stated windows.

*The depth-first order.* If $\mathcal{T}$ has no internal node, the single bag
$\{V_\varnothing\}$ is a Haar bag system of rank $1$; let $D\geq2$. For an internal node $v$ let $N_v$
be the set of the internal nodes of which $v$ is a prefix. An internal node $c\notin N_v$ is either a proper
prefix of $v$, and then precedes all of $N_v$, or it differs from $v$ at the first place where one of
them has $+$ and the other $-$, and then it precedes all of $N_v$ or follows all of $N_v$. So $N_v$ is a
set of consecutive internal nodes; it starts with $v$, followed by $N_{v+}$ and then by $N_{v-}$, where
$N_z=\varnothing$ for a leaf $z$. Let $\ell(v)$ be the last element of $N_v$. Two internal nodes are
*consecutive* if one immediately follows the other. The consecutive pairs in $N_v$ are those in
$N_{v+}$ and in $N_{v-}$, the pair of $v$ and its first internal child if one exists, and, if both children are
internal, the pair of $\ell(v{+})$ and $v{-}$.

*Bags of rank four.* For an internal node $v$ let $\mathrm{Lab}(v)$ be the set of the labels $V_w$ and
$C_w$ with $w$ a node, respectively an internal node, of which $v$ is a prefix. By induction from the
deepest internal nodes we construct a tree of bags $\mathfrak{B}_v$ of $\mathrm{Lab}(v)$ in which every
set $\{V_w,C_w,V_z\}$, for an internal node $w\in N_v$ and a child $z$ of $w$, lies in a bag; $C_a$ and $C_b$
lie in a common bag for every consecutive pair $a,b$ in $N_v$; a bag $\delta_v$ contains $V_v$, $C_v$, and
$C_{\ell(v)}$; and every bag contains $C_w$ and lies in $\{V_w,C_w,V_{w+},V_{w-},C_x,C_y\}$ for some
internal nodes $w$, $x$, and $y$. If no child of $v$ is internal, take the bags $\{V_v,C_v,V_{v+}\}$ and $\{V_v,C_v,V_{v-}\}$,
joined by an edge, with $\delta_v$ the first. If exactly one child $a$ is internal and $z$ is the other,
add to $\mathfrak{B}_a$ the bag $\delta_v=\{V_v,C_v,V_a,C_a,C_{\ell(a)}\}$, joined to $\delta_a$, and the
bag $\{V_v,C_v,V_z\}$, joined to $\delta_v$. If $a=v{+}$ and $b=v{-}$ are internal, add to the disjoint
union of $\mathfrak{B}_a$ and $\mathfrak{B}_b$ the path of the bags

$$
\begin{aligned}
&\{V_v,C_v,V_a,C_a,C_{\ell(a)}\},\qquad\{V_v,C_v,C_{\ell(a)},V_b,C_b\},\\
&\delta_v=\{V_v,C_v,V_b,C_b,C_{\ell(b)}\},
\end{aligned}
$$

with the first joined to $\delta_a$ and the last to $\delta_b$. Joining disjoint trees by single edges
gives a tree. The sets $\mathrm{Lab}(v{+})$ and $\mathrm{Lab}(v{-})$ are disjoint and do not contain
$V_v$ or $C_v$; the labels $V_v$ and $C_v$ lie in the new bags only, which form a path or a star; and a
label of $\mathrm{Lab}(a)$ that lies in a new bag is $V_a$, $C_a$, or $C_{\ell(a)}$, lies in $\delta_a$,
and lies in new bags that form a path starting at the bag joined to $\delta_a$; the same holds for $b$.
So all occurrence sets are nonempty and connected. The new sets $\{V_v,C_v,V_z\}$ and the new
consecutive pairs lie in new bags, $\ell(v)$ is $\ell(b)$, $\ell(a)$, or $v$, and the new bags have the
stated form. This completes the induction. For $v=\varnothing$ this gives a tree of bags of all labels.

For every function $F$ with values in $\ell^2(I;\mathbb{F})$, the label vectors of a bag contained in
$\{V_w,C_w,V_{w+},V_{w-},C_x,C_y\}$ lie in the span of $m_w(F)$, $c_w(F)$, $c_x(F)$, and $c_y(F)$, since
$m_{w\pm}(F)=m_w(F)+h_w(w{\pm})c_w(F)$ by (MR); so its Gram matrix has rank at most $4$ by
{prf:ref}`lem-rank-bounded-gram-gluing`(1).

*Windows of $d$ coefficients.* For $2\leq i\leq D$ let $W(i)=\{v_j:i\leq j\leq\min\{i+d-2,D\}\}$, and
replace every label $C_{v_i}$ in every bag of $\mathfrak{B}_\varnothing$ by the labels $C_x$, $x\in W(i)$,
keeping the labels $V_v$. The bags containing $C_{v_j}$ are now those that contained some $C_{v_i}$ with
$\max\{2,j-d+2\}\leq i\leq j$. These sets of bags are connected and nonempty, and the sets for $i$ and
$i+1$ meet, as $C_{v_i}$ and $C_{v_{i+1}}$ lay in a common bag; so their union is connected, by
concatenating walks. The sets $\{V_v,C_v,V_z\}$ still lie in bags. For $1\leq r<D$ with $r+1<D$, a bag
that contained $C_{v_{r+1}}$ and $C_{v_{r+2}}$ now contains the labels $C_x$ for all
$x\in W(r+1)\cup W(r+2)=J_r$; for $r=D-1$ the window is $\{v_D\}$, and $C_{v_D}$ lies in some bag. So
the new bags form a Haar bag system
for the windows. A new bag arises from a bag that contains $C_w$ and lies in
$\{V_w,C_w,V_{w+},V_{w-},C_x,C_y\}$, and its label
vectors lie in the span of $m_w(F)$ and of at most $3(d-1)$ coefficient vectors, which include
$c_w(F)$; by {prf:ref}`lem-rank-bounded-gram-gluing`(1) its Gram matrices have rank at most
$1+3(d-1)=3d-2$. {prf:ref}`thm-haar-interaction-p` applies with $m=3d-2$.

(2) Let $W_i$ be the diagonal matrix of the weights of the $i$th transform and let $N$ be the upper
triangular $D\times D$ matrix of ones. The $i$th transform replaces a basis $(x_j)$ by
$(\sum_jx_j(W_iN)_{jr})_r$, so $M=W_1NW_2N\cdots W_dN$ and $M^{-1}=N^{-1}W_d^{-1}\cdots N^{-1}W_1^{-1}$. The
matrix $N^{-1}$ has the entries $1$ on the diagonal and $-1$ just above it, and $0$ elsewhere. If
$(A')_{ij}=0$ unless $0\leq j-i\leq a$ and $(A'')_{ij}=0$ unless $0\leq j-i\leq b$, then
$(A'A'')_{ij}=0$ unless $0\leq j-i\leq a+b$. So $M$, a product of invertible upper triangular matrices,
is invertible and upper triangular, and $(M^{-1})_{ij}=0$ for $j-i>d$. For $d=2$, (1) gives $m=4$.
:::

:::{prf:example} Complexified twice-transformed Haar bases
:label: ex-complexified-twice-transformed

Let $E_k=L^{q_k}(\mathcal{T}_k,p_k;\mathbb{R})$ be real Haar blocks with Haar bases in the depth-first
order, and let $(e_{k,r})_r$ arise by two successive weighted summing transforms with nonzero real
weights. In the $\ell^p$-sum or the $c_0$-sum of the complex spaces
$E_k^{\mathbb{C}}=L^{q_k}(\mathcal{T}_k,p_k;\mathbb{C})$, the block basis of the same vectors $e_{k,r}$ has
the levels $\mathcal{C}^{\mathbb{C}}_m$ and the critical ideal $\mathcal{C}^{\mathbb{C}}$ with
$\mathcal{C}^{\mathbb{C}}_2=\mathcal{C}^{\mathbb{C}}$. For complex weights,
{prf:ref}`thm-rank-sensitive-haar` gives the bound four.
:::

:::{prf:proof}
For real functions $f$ and $g$, $\max\{|f|,|g|\}\leq|f+ig|\leq|f|+|g|$ at every leaf. Taking maxima when $q_k=\infty$ and using the finite-sum inequality otherwise, we see that the norm of
$E_k^{\mathbb{C}}$ satisfies {eq}`eq-complex-norm` (see {prf:ref}`thm-minkowski-sums`), and
$E_k^{\mathbb{C}}$ with the vectors $e_{k,r}$ is the complexification of
{prf:ref}`prop-width-calculus`(3). By {prf:ref}`thm-rank-sensitive-haar`(2) the real block
basis has $\mathcal{C}_4=\mathcal{C}$, and {prf:ref}`prop-width-calculus`(3) gives
$\mathcal{C}^{\mathbb{C}}_2=\mathcal{C}_4=\mathcal{C}=\mathcal{C}^{\mathbb{C}}$.
:::

The bound four for two transforms does not make the costs of covers by two and by three vectors equal,
as the following computation with two summing transforms with all weights $1$ on eight leaves shows.

:::{prf:proposition} A cost gap on eight leaves
:label: prop-eight-leaf-cost-gap

Let $\mathcal{T}$ be the finite binary tree of the words of length at most $3$, with the probability $1/8$
at every leaf and the Haar system $h_v=1_{\Omega_{v+}}-1_{\Omega_{v-}}$, and identify
$L^\infty(\mathcal{T},p;\mathbb{R})$ with $\mathbb{R}^8$ with the maximum norm by listing the leaves
$+{+}{+},+{+}{-},\dots,-{-}{-}$ in lexicographic order, with $+$ before $-$. Let $(u_1,\dots,u_8)$ be the
Haar basis in the depth-first order $\varnothing,+,{+}{+},{+}{-},-,{-}{+},{-}{-}$, let $(a_r)$ arise from it
by two successive weighted summing transforms with all weights $1$, and let $R_r$ be the remainders of
$(a_r)$. For $m\geq1$ and $B=\{4,5,6,7\}$ let $c_m(B)$ be the infimum of $\max_{i\leq m}\|x^i\|_\infty$ over
$x^1,\dots,x^m\in\mathbb{R}^8$ with $\max_i\|R_rx^i\|_\infty\geq1$ for every $r\in B$. Then

$$
c_2(B)=\frac1{21},\qquad c_m(B)=\frac1{23}\quad(m\geq3).
$$
:::

:::{prf:proof}
Let $U$ be the matrix whose columns are $u_1,\dots,u_8$ in leaf coordinates and $N$ the upper triangular
$8\times8$ matrix of ones. One summing transform with weights $1$ replaces the matrix of a basis by its
product with $N$, so the matrix of $(a_r)$ is $A=UN^2$, and $R_r=I-AE_rA^{-1}$, where $E_r$ is the
diagonal matrix with $r$ entries $1$ followed by $8-r$ entries $0$. Exact computation gives

$$
A=\begin{pmatrix}
1&3&6&10&14&18&22&26\\
1&3&6&8&10&12&14&16\\
1&3&4&5&7&9&11&13\\
1&3&4&5&5&5&5&5\\
1&1&1&1&1&2&4&6\\
1&1&1&1&1&2&2&2\\
1&1&1&1&1&0&-1&-1\\
1&1&1&1&1&0&-1&-3
\end{pmatrix},
$$

$$
8A^{-1}=\begin{pmatrix}
1&1&-3&-3&3&3&3&3\\
1&-7&5&5&-1&-1&-1&-1\\
-6&10&2&-6&0&0&0&0\\
4&-4&-8&8&2&2&-2&-2\\
0&0&4&-4&0&-8&4&4\\
0&0&0&0&-6&10&2&-6\\
0&0&0&0&4&-4&-8&8\\
0&0&0&0&0&0&4&-4
\end{pmatrix}.
$$

The first two columns of $R_4$, the first four of $R_5$ and $R_6$, and the first six of $R_7$ are $0$. The
remaining columns of $4R_4$ and $4R_5$ are

$$
\begin{pmatrix}
28&-28&-10&-10&10&10\\
20&-20&-8&-8&8&8\\
14&-14&-5&-5&5&5\\
10&-10&-5&-5&5&5\\
2&-2&2&-2&0&0\\
2&-2&-2&2&0&0\\
2&-2&-2&-2&4&0\\
2&-2&-2&-2&0&4
\end{pmatrix},\quad
\begin{pmatrix}
-10&46&-18&-18\\
-8&32&-12&-12\\
-5&23&-9&-9\\
-5&15&-5&-5\\
2&2&-2&-2\\
-2&6&-2&-2\\
-2&2&2&-2\\
-2&2&-2&2
\end{pmatrix},
$$

and those of $2R_6$ and $2R_7$ are

$$
\begin{pmatrix}
22&-22&-18&18\\
14&-14&-12&12\\
11&-11&-9&9\\
5&-5&-5&5\\
4&-4&-2&2\\
2&-2&-2&2\\
-1&1&1&-1\\
-1&1&-1&1
\end{pmatrix},\quad
\begin{pmatrix}
26&-26\\
16&-16\\
13&-13\\
5&-5\\
6&-6\\
2&-2\\
-1&1\\
-3&3
\end{pmatrix}.
$$

For a matrix $M$ and $x\in\mathbb{R}^8$, $|(Mx)_i|\leq(\sum_j|M_{ij}|)\|x\|_\infty$, so $\|Mx\|_\infty$ is at most
the largest $\ell^1$-norm of the rows of $M$ times $\|x\|_\infty$. Put

$$
\begin{aligned}
\alpha&=\bigl(0,0,-7,7,\tfrac52,\tfrac52,-\tfrac52,-\tfrac52\bigr),\\
\beta&=\bigl(0,0,0,0,-\tfrac52,\tfrac{23}2,-\tfrac92,-\tfrac92\bigr),\\
\gamma&=(0,0,0,0,0,0,-13,13).
\end{aligned}
$$

The first rows of $R_4$, $R_5$, and $R_7$ are $-\alpha$, $\beta$, and $-\gamma$, with $\ell^1$-norms $24$,
$23$, and $26$, and all other rows of $R_4$ have $\ell^1$-norm at most $18$, and those of $R_5$ and of $R_7$
at most $16$; in particular $\|R_5x\|_\infty\leq23\|x\|_\infty$. Moreover $\|\alpha+\beta\|_1=42$, $\|\alpha-\beta\|_1=32$,
$\|3\alpha\pm\gamma\|_1=83$, and $\|\beta\pm\gamma\|_1=40$.

Let $\|x\|_\infty\leq1$, and write $\alpha x=\sum_j\alpha_jx_j$. Choosing the sign that makes the two terms
agree in sign, $|\alpha x|+|\beta x|\leq\|\alpha\pm\beta\|_1\leq42$, $3|\alpha x|+|\gamma x|\leq83$, and
$|\beta x|+|\gamma x|\leq40$; so at most one of $|\alpha x|$, $|\beta x|$, and $|\gamma x|$ exceeds $21$,
as $3\cdot21+21=84$. By the bounds on the other rows, $\|R_4x\|_\infty>21$ forces $|\alpha x|>21$,
$\|R_5x\|_\infty>21$ forces $|\beta x|>21$, and $\|R_7x\|_\infty>21$ forces $|\gamma x|>21$. So such an $x$
has $\|R_rx\|_\infty>21$ for at most one of $r=4,5,7$. Let $x^1$ and $x^2$ cover $B$, and let
$t=\max_i\|x^i\|_\infty$, which is positive. The vectors $x^i/t$ have norm at most $1$, and at each of
$r=4,5,7$ one of them has $\|R_rx^i/t\|_\infty\geq1/t$; as one of the two vectors serves two of these
cuts, $1/t\leq21$. Hence $c_2(B)\geq1/21$.

Consider the vectors

$$
\begin{aligned}
v&=\bigl(0,0,-1,1,-\tfrac15,1,-1,-1\bigr),&\qquad w&=(0,0,0,0,-1,1,1,-1),\\
p'&=(0,0,-1,1,1,1,-1,-1),&\qquad q'&=(0,0,0,0,-1,1,-1,-1),
\end{aligned}
$$

of norm $1$. For $r=4,5,6,7$, the matrices above give the norms $21$, $21$, $\frac{66}5$, $0$ of $R_rv$;
$1$, $14$, $40$, $26$ of $R_rw$; $24$, $18$, $0$, $0$ of $R_rp'$; and $5$, $23$, $22$, $0$ of $R_rq'$. So
$v/21$ and $w/21$ cover $B$, and $c_2(B)=1/21$; and $p'/23$, $q'/23$, and $w/23$ cover $B$, so that
$c_m(B)\leq1/23$ for $m\geq3$. Conversely, every vector $x$ with $\|R_5x\|_\infty\geq1$ has $\|x\|_\infty\geq1/23$, so
$c_m(B)\geq1/23$ for every $m$.
:::

:::{prf:example} Repeating the eight-leaf block
:label: ex-eight-leaf-repeated

Let every $E_k$ be $\mathbb{R}^8$ with the maximum norm and the basis $(a_r)$ of
{prf:ref}`prop-eight-leaf-cost-gap`. In the $\ell^p$-sum, $1\leq p<\infty$, and in the $c_0$-sum,
the numbers $b_{k,r}$ are at most $40$, and the critical ideal of the block basis is $\mathrm{Fin}$, so
that $\mathcal{C}_m=\mathrm{Fin}$ for every $m$. The local gap between two and three vectors thus gives no
gap between $\mathcal{C}_2$ and $\mathcal{C}_3$; compare {prf:ref}`prop-quantitative-width-gap`,
by which a gap between the levels needs costs that tend to $0$ for one number of vectors and not for
the other, or, in the $\ell^p$ case, a nonsummable defect.
:::

:::{prf:proof}
The unscaled remainders $R_4,R_5,R_6,R_7$ in the proof of {prf:ref}`prop-eight-leaf-cost-gap` have maximum row $\ell^1$-norms $24,23,40,26$, respectively, after restoring the omitted zero
columns and dividing by the indicated factors. The same computation, with $R_r=I-AE_rA^{-1}$ for the matrices $A$ and $8A^{-1}$ displayed
there, gives rows of $\ell^1$-norm at most $\frac72$, $7$, and $16$ for $R_1$, $R_2$, and $R_3$; as $R_8=0$, $1\leq b_{k,r}\leq40$. The dimensions are bounded, and by {prf:ref}`thm-block-critical-ideals`(2)
and (3) a set $A\subseteq\Lambda$ lies in the critical ideal if and only if $\sum_{(k,r)\in A}b_{k,r}^{-p}<\infty$,
respectively if and only if $A$ has only finitely many elements with $b_{k,r}\leq40$; both mean that
$A$ is finite. By {prf:ref}`lem-global-local-covering` and {prf:ref}`lem-global-width-levels`(1),
$\mathrm{Fin}\subseteq\mathcal{C}_m\subseteq\mathcal{C}$ for every $m$.
:::

:::{prf:corollary} Haar compression over sequence lattices
:label: cor-lattice-haar-width

Let the Haar blocks $E_k$, the bases $(e_{k,r})$, and $m$ be as in {prf:ref}`thm-haar-interaction-p`
(for instance as in {prf:ref}`thm-rank-sensitive-haar`, with $m=3d-2$), and let $E$ be a normalised
Banach sequence lattice. In $X=(\bigoplus_kE_k)_E$, the block basis of the bases $(e_{k,r})$ has a proper
critical ideal $\mathcal{C}=\mathcal{C}^E_m$; and for every order-preserving interleaving of these bases
whose error ideal $\mathcal{E}$ is proper, the system is an ideal Schauder basis with continuous
coordinates and $\mathcal{E}=\mathcal{G}_m$. All these ideals are analytic P-ideals, hence
$\boldsymbol{\Pi}^0_3$, and they are $\boldsymbol{\Sigma}^0_2$ if the closed unit ball of $E$ is closed in
$\mathbb{F}^{\mathbb{N}}$ with the product topology.
:::

:::{prf:proof}
By {prf:ref}`thm-haar-interaction-p`(1), {prf:ref}`thm-lattice-compression-transfer` applies with
this $m$, and it gives all the assertions.
:::

:::{prf:corollary} Forbidden minors bound the covering width
:label: cor-gram-minor-width

Let $\mathbb{F}=\mathbb{R}$, let $E_k=L^{q_k}(\mathcal{T}_k,p_k;\mathbb{R})$ be Haar blocks with
$1\leq q_k\leq\infty$, let $(e_{k,r})_r$ be ordered bases of $E_k$ with Haar coefficient remainders and
augmented graphs $H_k$, and let $E$ be a normalised Banach sequence lattice.

1. If no $H_k$ has a minor $K_4$, then the block basis in $(\bigoplus_kE_k)_E$ has the critical ideal
   $\mathcal{C}=\mathcal{C}^E_3$, and every order-preserving interleaving with a proper error ideal
   $\mathcal{E}$ has $\mathcal{E}=\mathcal{G}_3$.
2. If no $H_k$ has a minor $K_5$ or $K_{2,2,2}$, the same holds with $4$ in place of $3$.

In both cases the remaining conclusions of {prf:ref}`cor-lattice-haar-width` hold.
:::

:::{prf:proof}
By {prf:ref}`prop-gram-dimension-minors`(2), with $k=3$, and (3), $\mathrm{gd}(H_k)\leq3$,
respectively $\mathrm{gd}(H_k)\leq4$, for every $k$. So the bases satisfy the hypotheses of
{prf:ref}`thm-haar-interaction-p` with $m=3$, respectively $m=4$, and
{prf:ref}`cor-lattice-haar-width` applies.
:::

(sec-hst-perturbation)=
## Bounded perturbations and further transforms

:::{prf:lemma} Bounded perturbations of the remainders
:label: lem-bounded-remainder-perturbation

Let $(E_k)$ be nonzero finite-dimensional normed spaces.

1. Suppose that every $E_k$ has two ordered bases $(e_{k,r})_{r\leq d_k}$ and $(\tilde e_{k,r})_{r\leq d_k}$, with local remainders
   $R_{k,r}$ and $\widetilde R_{k,r}$, and let $X$ be $(\bigoplus_kE_k)_{\ell^p}$ for some $1\leq p<\infty$ or
   $(\bigoplus_kE_k)_{c_0}$. If

   $$
     \sup_{k,r}\|R_{k,r}-\widetilde R_{k,r}\|<\infty,\tag{BP}
   $$

   then the two block bases have the same levels $\mathcal{C}_m$ for every $m\geq1$ and the same critical
   ideal.
2. Let $(a_1,\dots,a_D)$ be an ordered basis of a finite-dimensional normed space $V$, with remainders
   $R_r$, and for $t>1$ let $(a_r(t))_r$ be its weighted summing transform with the weights $t^j$, with
   remainders $R_r(t)$. Then $\max_r\|R_r(t)-R_r\|\to0$ as $t\to\infty$.
3. Consequently, for every block basis as in (1) and all integers $n_k\geq0$, which need not be
   bounded, there are positive weights such that the bases obtained from the $(e_{k,r})_r$ by $n_k$
   successive weighted summing transforms with these weights satisfy (BP), with
   $\|R_{k,r}-\widetilde R_{k,r}\|\leq1$ for all $k$ and $r$.
:::

:::{prf:proof}
(1) Let $K$ be the supremum in (BP), and let $A\in\mathcal{C}_m$ for the first block basis. By
{prf:ref}`lem-global-local-covering` there are $v_1,\dots,v_m\in X$ and $K_0$ with
$\max_i\|R_{k,r}(v_i)_k\|\geq1$ for $k\geq K_0$ and $r\in A_k$. As $(\|(v_i)_k\|)_k$ lies in $\ell^p$ or in
$c_0$, there is $K_1\geq K_0$ with $K\|(v_i)_k\|\leq\frac12$ for $k\geq K_1$ and every $i$. For such $k$ and
$r\in A_k$, and the $i$ with $\|R_{k,r}(v_i)_k\|\geq1$,

$$
\|\widetilde R_{k,r}(2v_i)_k\|\geq2\bigl(\|R_{k,r}(v_i)_k\|-K\|(v_i)_k\|\bigr)\geq1 .
$$

So the vectors $2v_1,\dots,2v_m$ show that $A\in\mathcal{C}_m$ for the second block basis, by
{prf:ref}`lem-global-local-covering`; by symmetry the levels agree, and so do the critical ideals, which
are their unions.

(2) The dual functionals $a_s^*$ are bounded: $x\mapsto\|x\|+|a_s^*(x)|$ is a norm on $V$, equivalent to
the given one by {prf:ref}`thm-finite-dimensional-norms`. As $R_r(t)=R_r$ for $r=0$ and $r=D$, let
$1\leq r<D$. By {prf:ref}`lem-finite-summing-transform`, with the reference basis $(a_j)$, whose partial
sums are $\mathrm{id}-R_r$,

$$
R_r(t)f-R_rf=\frac{a_{r+1}^*(f)}{t^{r+1}}\sum_{j\leq r}t^ja_j,
$$

so that

$$
\|R_r(t)-R_r\|\leq\|a_{r+1}^*\|\max_j\|a_j\|\sum_{i\geq1}t^{-i}=\frac{\|a_{r+1}^*\|\max_j\|a_j\|}{t-1},
$$

which tends to $0$.

(3) In the $k$th block, apply the transforms one after the other, choosing at the $i$th one, by (2), a
number $t>1$ such that the remainders change by at most $2^{-i}$ in norm, with the weights $t^j$. After
$n_k$ transforms the remainders differ from the $R_{k,r}$ by at most $\sum_{i\geq1}2^{-i}=1$.
For any prescribed $\eta>0$, using $\eta 2^{-i}$ at stage $i$ gives a total change
of at most $\eta$ in every block.
:::

:::{prf:corollary} Any numbers of further transforms can keep the first gap
:label: cor-many-transforms-first-gap

Let $n_k\geq1$ be integers, which need not be bounded. There are real Haar blocks
$E_k=L^\infty(\mathcal{T}_k,p_k;\mathbb{R})$ with Haar bases in the depth-first order, and bases $(e_{k,r})_r$
of $E_k$ obtained from them by exactly $n_k$ successive weighted summing transforms with positive
weights, such that in $(\bigoplus_kE_k)_{c_0}$, which is isometric to $c_0$, and in
$(\bigoplus_kE_k)_{\ell^2}$, which is reflexive, the block basis has the critical ideal

$$
\mathcal{C}=\{A\subseteq\Lambda:A\text{ contains only finitely many block endpoints}\},
$$

which is isomorphic to $\mathrm{Fin}\oplus\mathcal{P}(\mathbb{N})$, with
$\mathcal{C}_1\subsetneq\mathcal{C}_2=\mathcal{C}$. In the corresponding sums of the complex spaces
$L^\infty(\mathcal{T}_k,p_k;\mathbb{C})$, the block bases of the same vectors have the critical ideal
$\mathcal{C}$ and $\mathcal{C}^{\mathbb{C}}_1=\mathcal{C}$.
:::

:::{prf:proof}
The depth-first order is parent-before-child. Take the blocks and the bases of
{prf:ref}`thm-strict-first-covering-width`(2) for the depth-first order, which arise by one weighted
summing transform with positive weights, and apply $n_k-1$ further transforms as in
{prf:ref}`lem-bounded-remainder-perturbation`(3). By
{prf:ref}`lem-bounded-remainder-perturbation`(1) the levels and the critical ideal are those of
{prf:ref}`thm-strict-first-covering-width`(2). The norms of the complex spaces satisfy {eq}`eq-complex-norm`
as in the proof of {prf:ref}`thm-strict-first-covering-width`(3), and
{prf:ref}`prop-width-calculus`(3) gives $\mathcal{C}^{\mathbb{C}}=\mathcal{C}$ and
$\mathcal{C}^{\mathbb{C}}_1=\mathcal{C}_2=\mathcal{C}$.
:::

So a small further transform need not lower the real covering width to one, and numbers of transforms
that grow with the blocks need not raise the covering width or destroy the P-property of the critical
ideal.

% history

The survey of Bañuelos records that Burkholder, in a paper of 1984, proved sharp versions of his
martingale inequalities of 1966: in particular, a martingale transform by a real predictable sequence
bounded by $1$ has $L^p$-norm at most $p^*-1$ times that of the martingale, and the constant is best
possible. It records that in a later paper he extended this to martingales with values in a real or
complex Hilbert space whose differences are dominated in norm, which is
{prf:ref}`thm-burkholder-haar` for scalar martingales
(Section 1 and Theorems 1.1.2 and 1.1.4 of {cite}`Banuelos2010`). The survey also records that
Burkholder thereby showed the real unconditional constant of the Haar basis of $L^p[0,1]$, for
$1<p<\infty$, to be $p^*-1$,
and that the conjecture of Pełczyński that the complex unconditional constant of the Haar system is
the same follows from the extension (Remarks 1.1.1 and 1.1.2 of {cite}`Banuelos2010`).

Laurent and Varvitsiotis defined the Gram dimension of a graph
(Definition 1 of {cite}`LaurentVarvitsiotis2014`). They showed that it does not increase when edges are
deleted or contracted, proved that a clique sum has the larger of the Gram dimensions of its two
parts, which they describe as following from well-known arguments, and deduced the bound by the tree-width plus one; and they characterised the graphs of Gram dimension
at most $k$ by forbidden minors for $k\leq4$ (Lemmas 1–3 and Theorems 1 and 3 of {cite}`LaurentVarvitsiotis2014`).
Their proof for clique sums glues Gram representations of the two parts by an orthogonal matrix
(proof of Lemma 2 of {cite}`LaurentVarvitsiotis2014`), as the proof of
{prf:ref}`lem-rank-bounded-gram-gluing` does along a tree of bags. Ding, Lee, and Peres state, as a special case of a
continuous-time result of Kallenberg and Sztencel, that for every martingale with values in $L_2$ there is a martingale with values in $\mathbb{R}^2$ with the
same norms at all times and the same norms of successive differences
(Section 4 and Lemma 4.1 of {cite}`DingLeePeres2013`).

In the case needed here, Kwela and Swaczyna showed that for every $\mathrm{Fin}$-Schauder basis of a Banach space and every
infinite coinfinite set $E$ of indices there is a system simple over it whose critical ideal is the ideal generated
by $\mathrm{Fin}$ and $E$ (Theorem 4.1 of {cite}`KwelaSwaczyna2025`), and they use this theorem to obtain the
ideals isomorphic to $\mathrm{Fin}\oplus\mathcal{P}(\omega)$ as critical ideals
(Example 1.3 and proof of Theorem 6.5 of {cite}`KwelaSwaczyna2025`). They also gave a basis of $c_0$, simple
over a $\mathrm{Fin}$-Schauder basis that is not unconditional, for which the sets associated with two
vectors cover all indices, so that its critical ideal is improper (Example 3.4 of {cite}`KwelaSwaczyna2025`).

The covering-width results on this page are based on a 2026 preprint of Lupini on Zenodo,
which has not been refereed {cite:p}`LupiniCriticalIdeals2026`. The preprint presents the planar
compression of {prf:ref}`lem-planar-haar-compression` as an elementary form on finite binary trees,
on the original finite probability space, of the dimension reduction for martingales with values in a
Hilbert space, which it attributes to Kallenberg and Sztencel, with a pointer to the formulation of
Ding, Lee, and Peres in discrete time
(Section 11.1 of {cite}`LupiniCriticalIdeals2026`). It calls the gluing principle behind
{prf:ref}`lem-rank-bounded-gram-gluing` classical, refers for the bound of the Gram dimension by the
tree-width plus one to Laurent and Varvitsiotis, who state it for real matrices, and gives the gluing
argument also over the complex field (Section 13 of {cite}`LupiniCriticalIdeals2026`). It describes the
ideal of {prf:ref}`thm-strict-first-covering-width` as the ideal
$\mathrm{Fin}\oplus\mathcal{P}(\mathbb{N})$ of the theorem of Kwela and Swaczyna, and states that its new
assertion concerns the realisation of this ideal as a proper critical ideal of least covering width two
over the real field (the paragraph after the proof of Theorem 11.1 of {cite}`LupiniCriticalIdeals2026`).

The preprint proves {prf:ref}`thm-haar-width-two-barrier` through the local covering costs
(proof of Theorem 11.3 of {cite}`LupiniCriticalIdeals2026`); the proof here uses
{prf:ref}`thm-lattice-compression-transfer`. For the complex field it deduces
{prf:ref}`cor-haar-compact-exponents-width-one` from the real inequality by splitting functions and
multipliers into real and imaginary parts, with the constant $4(q^*-1)$
(proof of Corollary 12.4 of {cite}`LupiniCriticalIdeals2026`); the proof here uses
{prf:ref}`thm-burkholder-haar` for complex martingales, which gives $q^*-1$. In its proof of
{prf:ref}`lem-haar-gram-compression` the preprint puts every set of $\mathcal{J}$ into a single bag by
the Helly property of subtrees (proof of Lemma 13.2 of {cite}`LupiniCriticalIdeals2026`); the proof here
needs only pairs. The preprint states $c_3(B)=1/23$ in Proposition 13.6 of {cite}`LupiniCriticalIdeals2026`.
Its lower bound at cut $5$ works for any number of witnesses, and padding with zeros
gives the same upper bound for every $m\geq3$.
