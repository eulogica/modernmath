(sec-ea-catalogue)=
# A catalogue of extremely amenable groups

Extremely amenable groups arise from concentration of measure, from structural
Ramsey theory, and as stabilisers inside groups whose universal minimal flow
is metrizable. This page collects the main examples. Isometry groups of Banach
spaces carry the strong operator topology.

:::{prf:theorem} Isometries of the Urysohn space
:label: thm-pestov-urysohn

The isometry group $\mathrm{Iso}(\mathbb{U})$ of the Urysohn universal
complete separable metric space $\mathbb{U}$, with the compact-open topology, is
extremely amenable. The same holds for sufficiently homogeneous generalised
Urysohn metric spaces. Every topological group embeds into the isometry group of
such a space, and so
every topological group embeds into an extremely amenable group.
:::

:::{prf:theorem} Automorphism groups, isometry groups, full groups, and unitary groups
:label: thm-giordano-pestov

1. The group of measure-preserving automorphisms of a standard Lebesgue
   space with a non-atomic measure, with the weak topology, is extremely
   amenable.
2. The isometry groups of the spaces $L^p(0,1)$, $1\leq p<\infty$, are
   extremely amenable. For $p=2$, compare
   {prf:ref}`thm-gromov-milman`, which this extends.
3. A measure class preserving equivalence relation $R$ on a standard Borel
   space is amenable if and only if its full group $[R]$, with the uniform
   topology, is extremely amenable.
4. A von Neumann algebra is approximately finite-dimensional if and only if
   its unitary group, with the strong topology, is the product of an extremely
   amenable group and a compact group.

:::

:::{prf:remark} Groups of measurable maps
:label: rem-l0

The group $L^0(I,U(1))$ of measurable maps from the unit interval to the circle
group, with the topology of convergence in measure, is extremely amenable.
{prf:ref}`thm-glasner-monothetic` gives an
infinite monothetic extremely amenable Polish group.
:::

There are also extremely amenable abelian groups whose topology is determined by a sequence of
compact sets ({prf:ref}`thm-abelian-k-omega-ea`); each of their elements has order at most $2$.

(sec-wlp)=
## Additive groups of $L^p$ for $0<p<1$

For $0<p<1$ the additive group of $L^p([0,1];\mathbb{R})$ has no nontrivial compact subgroup, so
it is not a Lévy group, yet it is extremely amenable: the measures that witness concentration
are spread over cubes of dyadic step functions instead of the Haar measures of compact
subgroups. These measures converge to invariance: the distance between a measure and its
translate by a fixed element tends to zero.

:::{prf:definition}
:label: def-wlp-group

Let $0<p<1$. The space $L^p([0,1];\mathbb{R})$ consists of the classes, modulo
equality almost everywhere, of the Lebesgue measurable functions
$f\colon[0,1]\to\mathbb{R}$ with $\int_0^1|f(t)|^p\,dt<\infty$, and

$$
d_p(f,g)=\int_0^1|f(t)-g(t)|^p\,dt.
$$

We write $G_p$ for the additive group of $L^p([0,1];\mathbb{R})$ with the
topology of $d_p$. The space $L^p([0,1];\mathbb{C})$ and its metric $d_p$ are
defined in the same way, with complex-valued functions and the modulus in place
of the absolute value. For $k\geq1$ let $I_{k,1},\ldots,I_{k,2^k}$ be the dyadic
intervals $[(i-1)2^{-k},i2^{-k})$, let $\mathcal{D}_k$ be the space of functions
constant on each $I_{k,i}$, and let $\mathcal{D}=\bigcup_k\mathcal{D}_k$. For a
bounded measurable $h$ write $\|h\|_1=\int_0^1|h(t)|\,dt$ and
$\|h\|_\infty$ for its essential supremum.
:::

:::{prf:lemma}
:label: lem-wlp-polish

Let $0<p<1$. Then $d_p$ is a complete translation-invariant metric on
$L^p([0,1];\mathbb{R})$, the group $G_p$ is a Polish group, and $\mathcal{D}$ is
dense in $G_p$.
:::

:::{prf:proof}
For real $s,t$ one has $|s+t|^p\leq|s|^p+|t|^p$, since
$(|s|+|t|)^p\leq|s|^p+|t|^p$ for $0<p<1$. Hence $d_p$ satisfies the triangle
inequality; it is translation invariant and vanishes only on equal classes, so
it is a metric. Addition is continuous, since
$d_p(f+g,f'+g')\leq d_p(f,f')+d_p(g,g')$, and inversion is an isometry.

Completeness: let $(f_n)$ be a Cauchy sequence and choose $n_1<n_2<\cdots$ with
$d_p(f_{n_{j+1}},f_{n_j})<2^{-j}$. The function
$g=\sum_j|f_{n_{j+1}}-f_{n_j}|$ satisfies
$\int_0^1g^p\leq\sum_j d_p(f_{n_{j+1}},f_{n_j})<\infty$, by the inequality
$(\sum_ja_j)^p\leq\sum_ja_j^p$ for $a_j\geq0$ and monotone convergence. So $g$
is finite almost everywhere, and $f_{n_j}$ converges almost everywhere to a
measurable $f$. By Fatou's lemma,
$d_p(f_{n_j},f)\leq\sum_{i\geq j}2^{-i}=2^{1-j}$, so $f\in L^p([0,1];\mathbb{R})$
and $f_{n_j}\to f$; a Cauchy sequence with a convergent subsequence converges.

Density: for $f$ in $L^p([0,1];\mathbb{R})$, the truncations
$f\mathbf{1}_{\{|f|\leq M\}}$ converge to $f$ as $M\to\infty$ by dominated
convergence, and a bounded measurable function is a uniform limit of simple
functions, so simple functions are dense. Every Lebesgue measurable subset of
$[0,1]$ is approximated in measure by finite unions of dyadic intervals. If
$s=\sum_{j=1}^ma_j\mathbf{1}_{A_j}$ and the $B_j$ are such approximations, then

$$
d_p\Bigl(s,\sum_{j=1}^ma_j\mathbf{1}_{B_j}\Bigr)
\leq\sum_{j=1}^m|a_j|^p\lambda(A_j\mathbin{\triangle}B_j),
$$

where $\lambda$ is Lebesgue measure, and a common refinement of the dyadic
intervals involved puts $\sum_ja_j\mathbf{1}_{B_j}$ in some $\mathcal{D}_k$.
Replacing the coefficients of elements of $\mathcal{D}$ by nearby rationals
gives a countable dense set, so $G_p$ is separable, hence Polish.
:::

:::{prf:definition}
:label: def-wlp-levy-wasserstein

Let $(S,d)$ be a metric space. A family $\mathcal{F}$ of real functions on $S$
is *uniformly bounded and uniformly equicontinuous* if it has a common
bound and for every $\varepsilon>0$ there is $\delta>0$ with
$|F(x)-F(y)|<\varepsilon$ whenever $d(x,y)<\delta$ and $F\in\mathcal{F}$.

A sequence $(\mu_k)$ of Borel probability measures on $S$ is a *Lévy
sequence* if, whenever $A_k\subseteq S$ are Borel sets with
$\liminf_k\mu_k(A_k)>0$, one has $\mu_k(\{x:d(x,A_k)<\varepsilon\})\to1$ for
every $\varepsilon>0$. A Borel probability measure $\mu$ on $S$ has *finite
first moment* if $\int_Sd(x,x_0)\,d\mu(x)<\infty$ for some $x_0\in S$,
equivalently, by the triangle inequality, for every $x_0\in S$. For a bounded
Borel function $F\colon S\to\mathbb{R}$ and a Borel probability measure $\mu$,
$\operatorname{Var}_\mu(F)=\int(F-\int F\,d\mu)^2\,d\mu$.

Suppose now that $S$ is separable, so that the Borel $\sigma$-algebra of
$S\times S$ is generated by the products of Borel subsets of $S$ and $d$ is
measurable for it. For Borel probability measures $\mu,\eta$ on $S$ with finite
first moment, the *$1$-Wasserstein distance* is

$$
W_{1,d}(\mu,\eta)=\inf_{\pi}\int_{S\times S}d(x,y)\,d\pi(x,y),
$$

the infimum over the couplings $\pi$ of $\mu$ and $\eta$, that is, the Borel
probability measures on $S\times S$ with marginals $\mu$ and $\eta$; it is
finite, since $d(x,y)\leq d(x,x_0)+d(x_0,y)$.
:::

The next lemma collects two standard facts.

:::{prf:lemma}
:label: lem-wlp-lipschitz

Let $(S,d)$ be a metric space.

1. If $S$ is separable, $\mu,\eta$ are Borel probability measures on $S$ with
   finite first moment, and $F\colon S\to\mathbb{R}$ is bounded and
   $L$-Lipschitz, then $|\int F\,d\mu-\int F\,d\eta|\leq L\,W_{1,d}(\mu,\eta)$.
2. If $\mathcal{F}$ is a uniformly bounded and uniformly equicontinuous
   family of real functions on $S$, then for every $\varepsilon>0$ there is
   $L<\infty$ such that for every $F\in\mathcal{F}$ there is a bounded
   $L$-Lipschitz function $F_L$ with $\sup_S|F-F_L|\leq\varepsilon$.
:::

:::{prf:proof}
For (1), integrate $|F(x)-F(y)|\leq Ld(x,y)$ against any coupling $\pi$ of
$\mu$ and $\eta$ and take the infimum over $\pi$.

For (2), let $M$ bound every $F\in\mathcal{F}$ in absolute value and choose
$\delta>0$ with $|F(x)-F(y)|<\varepsilon$ whenever $d(x,y)<\delta$ and
$F\in\mathcal{F}$. If $M=0$ take $F_L=F=0$. Otherwise let $L=2M/\delta$ and
$F_L(x)=\inf_{y\in S}(F(y)+Ld(x,y))$. The triangle inequality makes $F_L$
$L$-Lipschitz, and $-M\leq F_L\leq F\leq M$. If $d(x,y)<\delta$, then
$F(y)+Ld(x,y)\geq F(y)>F(x)-\varepsilon$; if $d(x,y)\geq\delta$, then
$F(y)+Ld(x,y)\geq-M+2M\geq F(x)$. Taking the infimum,
$F_L(x)\geq F(x)-\varepsilon$.
:::

In the next lemma the group is taken separable only so that the couplings in
the definition of $W_{1,d}$ are well defined.

:::{prf:lemma}
:label: lem-wlp-uniform-transfer

Let $(A,d)$ be a separable abelian topological group with a compatible
translation-invariant metric, and write $T_a(x)=x+a$. Let $(\mu_k)$ be Borel
probability measures on $A$ with finite first moment such that
$\sup\{\operatorname{Var}_{\mu_k}(F)\}\to0$, the supremum over the bounded
$1$-Lipschitz $F\colon A\to\mathbb{R}$, and
$W_{1,d}((T_a)_*\mu_k,\mu_k)\to0$ for every $a\in A$. Then for every uniformly
bounded and uniformly equicontinuous family $\mathcal{F}$ of real functions on
$A$,

$$
\sup_{F\in\mathcal{F}}\operatorname{Var}_{\mu_k}(F)\to0
\quad\text{and}\quad
\sup_{F\in\mathcal{F}}\Bigl|\int F(x+a)\,d\mu_k(x)-\int F(x)\,d\mu_k(x)\Bigr|\to0
\quad(a\in A).
$$
:::

:::{prf:proof}
Each $(T_a)_*\mu_k$ has finite first moment, since
$\int d(x+a,0)\,d\mu_k(x)\leq\int d(x,0)\,d\mu_k(x)+d(a,0)$ by the triangle
inequality and translation invariance, so the distances
$W_{1,d}((T_a)_*\mu_k,\mu_k)$ are defined. The functions in $\mathcal{F}$ are
continuous, hence Borel. Let $\varepsilon>0$ and take $L$ and the functions
$F_L$ of {prf:ref}`lem-wlp-lipschitz`(2). Since $\|F-F_L\|_\infty\leq\varepsilon$, the
functions $F-\int F\,d\mu$ and $F_L-\int F_L\,d\mu$ differ by at most
$2\varepsilon$ everywhere, and Minkowski's inequality in $L^2(\mu)$ gives
$\operatorname{Var}_\mu(F)^{1/2}\leq\operatorname{Var}_\mu(F_L)^{1/2}+2\varepsilon$.
As $F_L/L$ is bounded and $1$-Lipschitz,
$\operatorname{Var}_{\mu_k}(F_L)\leq L^2\sup\operatorname{Var}_{\mu_k}$, which
tends to $0$ uniformly in $F$; letting $k\to\infty$ and then $\varepsilon\to0$
proves the first assertion. For the second, replacing $F$ by $F_L$ changes the
difference by at most $2\varepsilon$, and
$\int F_L(x+a)\,d\mu_k(x)=\int F_L\,d((T_a)_*\mu_k)$, so by
{prf:ref}`lem-wlp-lipschitz`(1) the remaining difference is at most
$L\,W_{1,d}((T_a)_*\mu_k,\mu_k)$, which tends to $0$.
:::

The following is a variance inequality for functions with bounded differences. An exponential bound for the
probability of a large deviation is in {prf:ref}`thm-bounded-differences-inequality`.

:::{prf:lemma} Bounded differences
:label: lem-wlp-bounded-differences

Let $Z_1,\ldots,Z_n$ be independent random variables and $F$ a bounded real
measurable function of $(Z_1,\ldots,Z_n)$ such that changing only the $i$th
argument changes the value of $F$ by at most $c_i$. Then
$\operatorname{Var}(F(Z))\leq\sum_{i=1}^nc_i^2$.
:::

:::{prf:proof}
Let $M_i=\mathbb{E}[F(Z)\mid Z_1,\ldots,Z_i]$ for $0\leq i\leq n$. By
independence, $M_i$ is obtained by integrating $F$ over the last $n-i$
arguments, and $M_{i-1}$ by integrating $M_i$ over the $i$th argument. With the
first $i-1$ arguments fixed, $M_i$ is a function of the $i$th argument with
oscillation at most $c_i$, so it differs from its average $M_{i-1}$ by at most
$c_i$. Thus $|M_i-M_{i-1}|\leq c_i$, and the orthogonality of martingale
differences gives
$\operatorname{Var}(F(Z))=\mathbb{E}|M_n-M_0|^2=\sum_i\mathbb{E}|M_i-M_{i-1}|^2\leq\sum_ic_i^2$.
:::

:::{prf:definition}
:label: def-wlp-cubes

Let $0<p<1$, $k\geq1$, $n_k=2^k$, and $R>0$. The *cube measure*
$\mu_{k,R}$ is the distribution on $G_p$ of
$X_{k,R}=\sum_{i=1}^{n_k}\xi_i\mathbf{1}_{I_{k,i}}$, where
$\xi_1,\ldots,\xi_{n_k}$ are independent and uniform on $[0,R)$. For
coefficient vectors $x,y\in\mathbb{R}^{n_k}$,

$$
d_p\Bigl(\sum_ix_i\mathbf{1}_{I_{k,i}},\sum_iy_i\mathbf{1}_{I_{k,i}}\Bigr)
=\frac1{n_k}\sum_{i=1}^{n_k}|x_i-y_i|^p,
$$

so $d_p(X_{k,R},0)\leq R^p$, and $\mu_{k,R}$ has compact support and finite
first moment.
:::

:::{prf:proposition}
:label: prop-wlp-cube-variance

Let $0<p<1$, $k\geq1$, and $R>0$. For every bounded $L$-Lipschitz
$F\colon(G_p,d_p)\to\mathbb{R}$,
$\operatorname{Var}_{\mu_{k,R}}(F)\leq L^2R^{2p}/2^k$.
:::

:::{prf:proof}
By the formula for $d_p$ on coefficient vectors in {prf:ref}`def-wlp-cubes`, changing one coefficient within $[0,R)$ changes
$F(X_{k,R})$ by at most $LR^p/n_k$. {prf:ref}`lem-wlp-bounded-differences` with
$c_i=LR^p/n_k$ gives
$\operatorname{Var}\leq n_k(LR^p/n_k)^2=L^2R^{2p}/n_k$.
:::

:::{prf:proposition} The modular coupling
:label: prop-wlp-coupling

Let $0<p<1$, $k\geq1$, $h\in\mathcal{D}_k$, and $R>\|h\|_\infty$, and write
$T_g(x)=x+g$. Then
$W_{1,d_p}((T_h)_*\mu_{k,R},\mu_{k,R})\leq R^{p-1}\|h\|_1$, and
$W_{1,d_p}((T_g)_*\mu_{k,R},\mu_{k,R})\leq d_p(g,h)+R^{p-1}\|h\|_1$ for every
$g\in G_p$.
:::

:::{prf:proof}
Write $h=\sum_ih_i\mathbf{1}_{I_{k,i}}$ and put
$\eta_i=\xi_i+h_i-R\lfloor(\xi_i+h_i)/R\rfloor$ and
$Y=\sum_i\eta_i\mathbf{1}_{I_{k,i}}$. Translation modulo $R$ preserves the
uniform distribution on $[0,R)$, and the $\eta_i$ are independent, so $Y$ has
distribution $\mu_{k,R}$. Since $|h_i|<R$, the sum $\xi_i+h_i$ leaves $[0,R)$
with probability $|h_i|/R$ (for $h_i\geq0$ when $\xi_i\geq R-h_i$, for
$h_i<0$ when $\xi_i<-h_i$), and then $|\xi_i+h_i-\eta_i|=R$; otherwise
$\eta_i=\xi_i+h_i$. By the formula for $d_p$ on coefficient vectors in
{prf:ref}`def-wlp-cubes`,

$$
\mathbb{E}\,d_p(X_{k,R}+h,Y)=\frac1{n_k}\sum_{i=1}^{n_k}R^p\frac{|h_i|}{R}
=R^{p-1}\|h\|_1 .
$$

The pair $(X_{k,R}+h,Y)$ is a coupling of $(T_h)_*\mu_{k,R}$ and $\mu_{k,R}$,
which proves the first bound. The pair $(X_{k,R}+g,Y)$ couples
$(T_g)_*\mu_{k,R}$ and $\mu_{k,R}$, and translation invariance gives
$\mathbb{E}\,d_p(X_{k,R}+g,Y)\leq d_p(g,h)+\mathbb{E}\,d_p(X_{k,R}+h,Y)$. All
these measures have finite first moment, since
$d_p(X_{k,R}+g,0)\leq R^p+d_p(g,0)$.
:::

:::{prf:theorem}
:label: thm-wlp-measures

Let $0<p<1$ and let $R_k>0$ satisfy $R_k\to\infty$ and $R_k^{2p}/2^k\to0$, for
instance $R_k=k$. Then the cube measures $\mu_k=\mu_{k,R_k}$ form a Lévy
sequence on $(G_p,d_p)$, and
$W_{1,d_p}((T_g)_*\mu_k,\mu_k)\to0$ for every $g\in G_p$.
:::

:::{prf:proof}
Put $a_k=R_k^{2p}/2^k$, so that every bounded $1$-Lipschitz function has
variance at most $a_k$ under $\mu_k$ ({prf:ref}`prop-wlp-cube-variance`).
Let $A_k$ be Borel sets with $\liminf_k\mu_k(A_k)>0$; choose $b>0$ with
$\mu_k(A_k)\geq b$ for all large $k$, and fix $\varepsilon>0$. The function
$F_k(x)=\min\{\varepsilon,d_p(x,A_k)\}$ is bounded, $1$-Lipschitz, and zero on
$A_k$, so with $m_k=\int F_k\,d\mu_k$,

$$
b\,m_k^2\leq\int_{A_k}(F_k-m_k)^2\,d\mu_k\leq\operatorname{Var}_{\mu_k}(F_k)\leq a_k .
$$

By Markov's inequality,
$\mu_k\{x:d_p(x,A_k)\geq\varepsilon\}\leq m_k/\varepsilon\leq\varepsilon^{-1}(a_k/b)^{1/2}\to0$.
This is the Lévy property.

Let $g\in G_p$ and $h\in\mathcal{D}$. Since $\mathcal{D}_j\subseteq\mathcal{D}_k$
for $j\leq k$, for all large $k$ one has $h\in\mathcal{D}_k$ and
$R_k>\|h\|_\infty$, and {prf:ref}`prop-wlp-coupling` gives
$W_{1,d_p}((T_g)_*\mu_k,\mu_k)\leq d_p(g,h)+R_k^{p-1}\|h\|_1$. As $p-1<0$, the
$\limsup$ is at most $d_p(g,h)$, which is arbitrarily small by the density of
$\mathcal{D}$ ({prf:ref}`lem-wlp-polish`).
:::

:::{prf:definition} Whirly amenable groups
:label: def-wlp-whirly-amenable

A Hausdorff topological group $G$ is *whirly amenable* if it is amenable
({prf:ref}`rem-ea-amenable`) and whirly ({prf:ref}`def-cu-definition-1`):
every $G$-flow carries a $G$-invariant regular Borel probability measure, and
every such measure is supported on the set of $G$-fixed points.
:::

This agrees with the use of the term in [](#sec-st-dynamics).

:::{prf:lemma}
:label: lem-wlp-orbit-functions

Let $A$ be an abelian metrizable topological group with a compatible
translation-invariant metric $d$, let $K$ be an $A$-flow, and let
$\varphi\colon K\to\mathbb{R}$ be continuous. Then the functions
$F_x(a)=\varphi(a\cdot x)$, for $x\in K$, form a uniformly bounded and
uniformly equicontinuous family on $(A,d)$.
:::

:::{prf:proof}
They are bounded by $\sup|\varphi|$. Let $\varepsilon>0$. For each $y\in K$,
continuity of the action at $(0,y)$ gives a neighbourhood $U_y$ of $0$ and an
open neighbourhood $V_y$ of $y$ with $|\varphi(h\cdot z)-\varphi(z)|<\varepsilon$
for $h\in U_y$ and $z\in V_y$. Finitely many $V_y$ cover $K$; let $U$ be the
intersection of the corresponding $U_y$. Then
$|\varphi(h\cdot z)-\varphi(z)|<\varepsilon$ for all $h\in U$ and $z\in K$.
Choose $\delta>0$ with $\{h:d(h,0)<\delta\}\subseteq U$. If $d(a,b)<\delta$,
then $d(a-b,0)<\delta$ by translation invariance, and
$|F_x(a)-F_x(b)|=|\varphi((a-b)\cdot(b\cdot x))-\varphi(b\cdot x)|<\varepsilon$
for every $x$.
:::

:::{prf:proposition} Criterion for abelian Polish groups; compare {prf:ref}`thm-st-schneider`
:label: prop-wlp-whirly-criterion

Let $A$ be an abelian Polish group with a compatible translation-invariant
metric $d$, and let $(\mu_k)$ be Borel probability measures on $A$ with finite
first moment such that $\sup\operatorname{Var}_{\mu_k}(F)\to0$, the supremum over
the bounded $1$-Lipschitz $F\colon A\to\mathbb{R}$, and
$W_{1,d}((T_a)_*\mu_k,\mu_k)\to0$ for every $a\in A$. Then $A$ is whirly
amenable.
:::

:::{prf:proof}
Let $K$ be an $A$-flow and $\varphi\colon K\to\mathbb{R}$ continuous, and put
$F_x(a)=\varphi(a\cdot x)$. By {prf:ref}`lem-wlp-orbit-functions` and
{prf:ref}`lem-wlp-uniform-transfer`, applied to $\{F_x:x\in K\}$,

$$
v_k=\sup_{x\in K}\operatorname{Var}_{\mu_k}(F_x)\to0,\qquad
b_k(g)=\sup_{x\in K}\Bigl|\int F_x(a+g)\,d\mu_k(a)-\int F_x(a)\,d\mu_k(a)\Bigr|\to0
\quad(g\in A).
$$

Since $A$ is abelian, $F_x(a+g)=\varphi(g\cdot(a\cdot x))=F_{g\cdot x}(a)$.

Amenability: fix $x_0\in K$, and let $\nu_k$ be the regular Borel probability
measure on $K$ that represents, by the Riesz representation theorem, the
positive normalised functional $\varphi\mapsto\int\varphi(a\cdot x_0)\,d\mu_k(a)$
on $C(K)$. A subnet of $(\nu_k)$ converges weak$^*$ to a regular Borel
probability measure $\nu$. For $g\in A$ and continuous $\varphi$,
$|\int\varphi(g\cdot x)\,d\nu_k(x)-\int\varphi\,d\nu_k|\leq b_k(g)\to0$, so
$\nu$ is $A$-invariant.

Whirliness: let $\nu$ be any invariant regular Borel probability measure on $K$,
and put $m_k(x)=\int F_x\,d\mu_k$. For $x\in K$ and $g\in A$, the
Cauchy–Schwarz inequality gives

$$
\int|\varphi((a+g)\cdot x)-\varphi(a\cdot x)|\,d\mu_k(a)
\leq\operatorname{Var}_{\mu_k}(F_{g\cdot x})^{1/2}+|m_k(g\cdot x)-m_k(x)|
+\operatorname{Var}_{\mu_k}(F_x)^{1/2}\leq2v_k^{1/2}+b_k(g).
$$

The integrand is continuous and bounded on $A\times K$, and the Borel sets of
$A\times K$ are generated by products of Borel sets since $A$ is second
countable, so Fubini's theorem applies to $\mu_k\times\nu$. For fixed $a$, the
invariance of $\nu$ under $a$ gives
$\int|\varphi((a+g)\cdot x)-\varphi(a\cdot x)|\,d\nu(x)=\int|\varphi(g\cdot y)-\varphi(y)|\,d\nu(y)$.
Integrating the displayed inequality against $\nu$,

$$
\int|\varphi(g\cdot y)-\varphi(y)|\,d\nu(y)\leq2v_k^{1/2}+b_k(g)\to0 .
$$

The set where the continuous function $|\varphi(g\cdot y)-\varphi(y)|$ is
positive is open and $\nu$-null, hence disjoint from the support of $\nu$. So
$\varphi(g\cdot y)=\varphi(y)$ for all $y$ in the support, all $g\in A$, and all
continuous $\varphi$; as continuous functions separate the points of $K$, the
support consists of $A$-fixed points.
:::

:::{prf:theorem}
:label: thm-wlp-whirly

For every $0<p<1$, the additive group $G_p$ of $L^p([0,1];\mathbb{R})$, with the
topology of $d_p$, is whirly amenable.
:::

:::{prf:proof}
By {prf:ref}`lem-wlp-polish`, $G_p$ is an abelian Polish group and $d_p$ a
compatible translation-invariant metric. With $R_k=k$, the measures
$\mu_k=\mu_{k,k}$ have finite first moment, satisfy
$\operatorname{Var}_{\mu_k}(F)\leq k^{2p}/2^k\to0$ for every bounded
$1$-Lipschitz $F$ ({prf:ref}`prop-wlp-cube-variance`), and
$W_{1,d_p}((T_g)_*\mu_k,\mu_k)\to0$ for every $g$
({prf:ref}`thm-wlp-measures`). {prf:ref}`prop-wlp-whirly-criterion`
applies.
:::

:::{prf:corollary}
:label: cor-wlp-ea

For every $0<p<1$, the additive group $G_p$ of $L^p([0,1];\mathbb{R})$ is
extremely amenable.
:::

:::{prf:proof}
Let $K$ be a $G_p$-flow. By {prf:ref}`thm-wlp-whirly`, $K$ carries an
invariant regular Borel probability measure $\nu$, whose support consists of
fixed points. The support is nonempty, since $\nu$ gives it full measure: the
union $U$ of the open $\nu$-null sets is open, each compact subset of $U$ is
covered by finitely many of them and so is null, and $\nu(U)=0$ by inner
regularity.
:::

:::{prf:proposition}
:label: prop-wlp-no-compact

For $0<p<1$, the group $G_p$ has no nontrivial compact subgroup. Consequently no
family of compact subgroups of $G_p$, in particular no increasing chain and no
directed family, has dense union, and $G_p$ is not a Lévy group
({prf:ref}`rem-levy`).
:::

:::{prf:proof}
A subgroup containing $f\neq0$ contains $mf$ for every positive integer $m$, and
$d_p(mf,0)=m^pd_p(f,0)\to\infty$; a compact metric space is bounded. So every
compact subgroup is trivial, and the union of any family of compact subgroups
is $\{0\}$, which is not dense in $G_p$ since $G_p\neq\{0\}$. A Lévy group has
an increasing chain of compact subgroups with dense union
({prf:ref}`rem-levy`), so $G_p$ is not one.
:::

:::{prf:proposition}
:label: prop-wlp-endpoint

For $1\leq p\leq\infty$, the additive group of $L^p([0,1];\mathbb{R})$ with its
norm topology is neither extremely amenable nor whirly amenable.
:::

:::{prf:proof}
The map $\chi(f)=\exp(2\pi i\int_0^1f(t)\,dt)$ is a continuous homomorphism to
the circle group $\mathbb{T}$, since $|\int f-\int g|\leq\|f-g\|_1\leq\|f-g\|_p$,
and it is nontrivial, since $\chi$ of the constant $1/2$ is $-1$. The action
$f\cdot z=\chi(f)z$ makes $\mathbb{T}$ a flow with no fixed point. A whirly
amenable group is extremely amenable: an invariant regular Borel probability
measure on a flow gives full measure to its support, since by inner regularity
the union of the open null sets is null, so the support is nonempty, and it
consists of fixed points.
:::

:::{prf:remark}
:label: rem-wlp-threshold

At $p=1$ the modular coupling costs $\|h\|_1$, independently of $R$; the factor
$R^{p-1}$, which tends to $0$ only for $p<1$, is what the argument needs, and
{prf:ref}`prop-wlp-endpoint` shows that the range $0<p<1$ is sharp. The
cube measures are supported on compact cubes, which are not subgroups, and the
maps used in the coupling are measure-preserving maps of these cubes; by
{prf:ref}`prop-wlp-no-compact` no approximation by Haar measures of
compact subgroups is available.
:::

:::{prf:corollary}
:label: cor-wlp-products

Let $0<p<1$. The groups $G_p^m$, $m\geq1$, and $G_p^{\mathbb{N}}$, with the
product topology, are extremely amenable. The additive group of
$L^p([0,1];\mathbb{C})$, with the topology of $d_p$, is topologically isomorphic
to $G_p^2$, and so it is extremely amenable.
:::

:::{prf:proof}
The group $G_p$ is extremely amenable by {prf:ref}`cor-wlp-ea`, and
products of extremely amenable groups, finite or arbitrary with the product
topology, are extremely amenable by {prf:ref}`lem-st-products`. For real
$s,t$, the inequalities $|s+it|\leq|s|+|t|$ and $(a+b)^p\leq a^p+b^p$ for
$a,b\geq0$ give $\max\{|s|^p,|t|^p\}\leq|s+it|^p\leq|s|^p+|t|^p$. Hence
$f\mapsto(\operatorname{Re}f,\operatorname{Im}f)$ is an additive bijection of
$L^p([0,1];\mathbb{C})$ onto $G_p\times G_p$ with

$$
\tfrac12\bigl(d_p(\operatorname{Re}f,\operatorname{Re}g)+d_p(\operatorname{Im}f,\operatorname{Im}g)\bigr)
\leq d_p(f,g)
\leq d_p(\operatorname{Re}f,\operatorname{Re}g)+d_p(\operatorname{Im}f,\operatorname{Im}g),
$$

so it is a topological isomorphism, and
extreme amenability passes along it.
:::

The kernel argument of {prf:ref}`prop-ea-normal` turns
{prf:ref}`cor-wlp-ea` and {prf:ref}`cor-wlp-products` into computations of
universal minimal flows of semidirect products.

:::{prf:lemma}
:label: lem-wlp-semidirect

Let $E$ be a Hausdorff abelian topological group, written additively, and let
$H$ be a Hausdorff topological group acting continuously on $E$ by group
automorphisms: the map $H\times E\to E$, $(h,v)\mapsto h\cdot v$, is a
continuous action, and each map $v\mapsto h\cdot v$ is an automorphism of $E$.
Let $E\rtimes H$ be the set $E\times H$ with the product topology and the
multiplication

$$
(v,h)(w,k)=(v+h\cdot w,hk).
$$

Then $E\rtimes H$ is a Hausdorff topological group, with identity $(0,1)$ and
$(v,h)^{-1}=(-h^{-1}\cdot v,h^{-1})$. The subgroup $E\times\{1\}$ is closed and
normal, and $v\mapsto(v,1)$ is a topological isomorphism of $E$ onto it. The map
$(v,h)(E\times\{1\})\mapsto h$ is a topological isomorphism of the quotient
$(E\rtimes H)/(E\times\{1\})$ onto $H$.
:::

:::{prf:proof}
The multiplication is associative: since
$g\cdot(v+h\cdot w)=g\cdot v+(gh)\cdot w$, both $((u,g)(v,h))(w,k)$ and
$(u,g)((v,h)(w,k))$ equal $(u+g\cdot v+(gh)\cdot w,ghk)$. Direct computation
shows that $(0,1)$ is an identity and that $(-h^{-1}\cdot v,h^{-1})$ is a
two-sided inverse of $(v,h)$. Multiplication and inversion are composites of
the action, the group operations of $E$ and of $H$, and projections, so they are
continuous, and $E\times H$ is Hausdorff. The projection $\pi(v,h)=h$ is a
continuous surjective homomorphism, and it is open, as is every projection of a
product. Its kernel $E\times\{1\}$ is a normal subgroup, closed because $\{1\}$
is closed in $H$. The map $v\mapsto(v,1)$ is additive, since
$(v,1)(w,1)=(v+w,1)$, and it is a homeomorphism of $E$ onto $E\times\{1\}$ with
the product topology. Finally, $\pi$ induces a bijective homomorphism
$\bar\pi$ from the quotient onto $H$; it is continuous because the quotient map
$q$ is a quotient map of topological spaces, and open because
$\bar\pi(U)=\pi(q^{-1}(U))$ for every open $U$ in the quotient.
:::

:::{prf:corollary}
:label: cor-wlp-extensions

Let $0<p<1$, let $H$ be a Hausdorff topological group acting continuously on
$G_p$ by group automorphisms, and form $G_p\rtimes H$ as in
{prf:ref}`lem-wlp-semidirect`.

1. $M(G_p\rtimes H)$ is $M(H)$, with $(v,h)$ acting as $h$.
2. If $H$ is extremely amenable, so is $G_p\rtimes H$.
3. More generally, if a Hausdorff topological group $E$ has a closed normal
   subgroup $N$ topologically isomorphic to $G_p$, then $M(E)$ is $M(E/N)$ with
   $E$ acting through the quotient map.
:::

:::{prf:proof}
(3) Let $\theta\colon G_p\to N$ be a topological isomorphism. Every $N$-flow $X$
becomes a $G_p$-flow with $g\cdot x=\theta(g)x$, and the two actions have the
same fixed points, so $N$ is extremely amenable by {prf:ref}`cor-wlp-ea`.
{prf:ref}`prop-ea-normal`(1) identifies $M(E)$ with $M(E/N)$, with $E$
acting through the quotient map.

(1) By {prf:ref}`lem-wlp-semidirect`, $G_p\rtimes H$ is a Hausdorff topological
group, $N=G_p\times\{1\}$ is a closed normal subgroup topologically isomorphic to
$G_p$, and $(v,h)N\mapsto h$ is a topological isomorphism of the quotient with
$H$. By (3), $M(G_p\rtimes H)$ is $M((G_p\rtimes H)/N)$, with $G_p\rtimes H$
acting through the quotient map, and the isomorphism of the quotient with $H$
transports this flow to $M(H)$, with $(v,h)$ acting as $h$.

(2) If $H$ is extremely amenable, then $M(H)$ is a single point by
{prf:ref}`prop-ea-trivial-umf`, so $M(G_p\rtimes H)$ is a single point by
(1), and $G_p\rtimes H$ is extremely amenable by
{prf:ref}`prop-ea-trivial-umf`.
:::

:::{prf:remark}
:label: rem-wlp-coprecompact

Let $0<p<1$. The method of {prf:ref}`prop-coprecompact-ea`, for closed
subgroups that need not be normal, also applies to closed copies of $G_p$. If a
closed subgroup $H$ of a topological group $G$ is topologically isomorphic to
$G_p$, then $H$ is extremely amenable by {prf:ref}`cor-wlp-ea`: through a
topological isomorphism $\theta\colon G_p\to H$, every $H$-flow becomes a
$G_p$-flow with the same fixed points. If moreover $H$ is
co-precompact, then every minimal subflow of $\widehat{G/H}$ is isomorphic to
$M(G)$ by {prf:ref}`prop-coprecompact-ea`, and $M(G)$ is
$\widehat{G/H}$ when $\widehat{G/H}$ is minimal. Co-precompactness, and
minimality of $\widehat{G/H}$, must be checked separately for each embedding.
The kernel argument of {prf:ref}`cor-wlp-extensions` needs neither
condition, and it reduces the computation to the quotient group.
:::

:::{prf:corollary}
:label: cor-wlp-compact

Let $0<p<1$, let $E$ be $G_p$, $G_p^m$ for some $m\geq1$, or the additive group
of $L^p([0,1];\mathbb{C})$, and let a compact Hausdorff group $K$ act
continuously on $E$ by group automorphisms. Then $M(E\rtimes K)$, with
$E\rtimes K$ as in {prf:ref}`lem-wlp-semidirect`, is $K$, with $(v,k)$ acting by
left translation by $k$.
:::

:::{prf:proof}
By {prf:ref}`lem-wlp-semidirect`, $N=E\times\{1\}$ is a closed normal subgroup
of the Hausdorff topological group $E\rtimes K$, topologically isomorphic to
$E$, and $(v,k)N\mapsto k$ is a topological isomorphism of the quotient with
$K$. The group $E$ is extremely amenable by {prf:ref}`cor-wlp-ea` or
{prf:ref}`cor-wlp-products`, hence so is $N$, and the quotient is compact.
{prf:ref}`prop-ea-normal`(1) gives that $M(E\rtimes K)$ is the quotient
with $E\rtimes K$ acting by left translation, which the isomorphism with $K$
turns into left translation by $k$.
:::

:::{prf:example}
:label: ex-wlp-compact

Let $0<p<1$.

1. With the discrete group $\{1,-1\}$ acting on $G_p$ by multiplication, the
   affine maps $f\mapsto v+\epsilon f$ form $G_p\rtimes\{1,-1\}$, whose universal
   minimal flow is the two-point set $\{1,-1\}$ with
   $(v,\epsilon)\cdot\delta=\epsilon\delta$.
2. With the circle group $\mathbb{T}$ acting on $L^p([0,1];\mathbb{C})$ by
   multiplication, which is jointly continuous since
   $\int|zf-z'f'|^p\leq\int|f-f'|^p+|z-z'|^p\int|f'|^p$, the universal minimal
   flow of $L^p([0,1];\mathbb{C})\rtimes\mathbb{T}$ is $\mathbb{T}$ with
   $(v,z)\cdot w=zw$.
3. The additive group of $L^p([0,1];\mathbb{R}^m)$, defined with the Euclidean
   norm, is topologically isomorphic to $G_p^m$, since
   $|x|^p\leq\sum_i|x_i|^p\leq m|x|^p$. A compact subgroup $K$ of
   $\mathrm{GL}_m(\mathbb{R})$, such as $O(m)$, acts on it pointwise, jointly
   continuously, since
   $|Af-A'f'|^p\leq\|A\|^p|f-f'|^p+\|A-A'\|^p|f'|^p$ pointwise and $\|A\|$ is
   bounded on $K$; the universal minimal flow of
   $L^p([0,1];\mathbb{R}^m)\rtimes K$ is $K$ with $(v,A)\cdot B=AB$.
:::

:::{prf:lemma}
:label: lem-wlp-psum

Let $0<p<1$, let $V_p$ be the group of sequences $f=(f_j)_{j\geq1}$ of elements
of $G_p$ with $\sum_jd_p(f_j,0)<\infty$, with the metric
$\Delta(f,g)=\sum_jd_p(f_j,g_j)$, and let $S_\infty$, the group of permutations
of $\mathbb{N}$ with the topology of pointwise convergence, act on $V_p$ by
$(\sigma\cdot f)_j=f_{\sigma^{-1}(j)}$. Then $(V_p,\Delta)$ is linearly isometric
to $(G_p,d_p)$, and the action is by isometric group automorphisms and jointly
continuous.
:::

:::{prf:proof}
Partition $[0,1)$ into the intervals $J_j=[a_j,a_j+2^{-j})$, $j\geq1$, with
$a_j=1-2^{1-j}$, and for $t\in J_j$ put $(Uf)(t)=2^{j/p}f_j(2^j(t-a_j))$. The
substitution $s=2^j(t-a_j)$ gives
$\int_{J_j}|(Uf)(t)-(Ug)(t)|^p\,dt=d_p(f_j,g_j)$, so $d_p(Uf,Ug)=\Delta(f,g)$;
the same formula read backwards, $f_j(s)=2^{-j/p}F(a_j+2^{-j}s)$, inverts $U$,
and $U$ is linear. Permuting the coordinates preserves $\Delta$ and is
additive. If $\sigma$ fixes $1,\ldots,m$, then $\sigma^{-1}$ permutes
$\{j>m\}$ and

$$
\Delta(\sigma\cdot f,f)\leq\sum_{j>m}\bigl(d_p(f_{\sigma^{-1}(j)},0)+d_p(f_j,0)\bigr)
=2\sum_{j>m}d_p(f_j,0),
$$

which tends to $0$ as $m\to\infty$; so each orbit map is continuous at the
identity, hence everywhere. For an isometric action this gives joint continuity:
$\Delta(\sigma\cdot f,\tau\cdot g)\leq\Delta(f,g)+\Delta(\tau^{-1}\sigma\cdot g,g)$.
:::

:::{prf:theorem}
:label: thm-wlp-permutation

Let $0<p<1$ and let $S_\infty$ act on $V_p$ as in {prf:ref}`lem-wlp-psum`. Then
$M(V_p\rtimes S_\infty)$, with $V_p\rtimes S_\infty$ as in
{prf:ref}`lem-wlp-semidirect`, is $\mathrm{LO}(\mathbb{N})$, with $(v,\sigma)$
acting as $\sigma$ ({prf:ref}`def-lo`). Transported through the isometry
of {prf:ref}`lem-wlp-psum`, this gives a continuous linear isometric action of
$S_\infty$ on $G_p$ with $M(G_p\rtimes S_\infty)$ equal to $\mathrm{LO}(\mathbb{N})$.
:::

:::{prf:proof}
By {prf:ref}`lem-wlp-psum`, $S_\infty$ acts continuously by automorphisms on the
abelian group $V_p$, which is topologically isomorphic to $G_p$. By
{prf:ref}`lem-wlp-semidirect`, $V_p\rtimes S_\infty$ is a Hausdorff topological
group whose closed normal subgroup $V_p\times\{1\}$ is topologically isomorphic
to $V_p$, hence to $G_p$, and whose quotient by it is topologically isomorphic to
$S_\infty$. {prf:ref}`cor-wlp-extensions`(3) reduces the computation to
$M(S_\infty)$, which is $\mathrm{LO}(\mathbb{N})$ by
{prf:ref}`thm-glasner-weiss`. Conjugating the action by the isometry $U$ of
{prf:ref}`lem-wlp-psum` gives the action $\sigma\mapsto U\sigma U^{-1}$ on
$G_p$, and $(v,\sigma)\mapsto(Uv,\sigma)$ is a topological isomorphism of
$V_p\rtimes S_\infty$ onto $G_p\rtimes S_\infty$.
:::

:::{prf:proposition}
:label: prop-wlp-lo-cantor

The space $\mathrm{LO}(\mathbb{N})$ is homeomorphic to the Cantor space
$2^{\mathbb{N}}$.
:::

:::{prf:proof}
By Brouwer's theorem, every nonempty compact
metrizable zero-dimensional space without isolated points is homeomorphic to
$2^{\mathbb{N}}$. The space $\{0,1\}^{\mathbb{N}\times\mathbb{N}}$ is compact,
metrizable, and zero-dimensional, and these properties pass to its closed subspace
$\mathrm{LO}(\mathbb{N})$ ({prf:ref}`def-lo`), which is nonempty since it
contains the usual order. A basic neighbourhood of an order ${<}$ in
$\mathrm{LO}(\mathbb{N})$ consists of the linear orders that agree with ${<}$ on
$F\times F$, for some finite $F\subseteq\mathbb{N}$. Choose distinct
$a,b\in\mathbb{N}\setminus F$, let $\tau$ be the transposition of $a$ and $b$,
and let $x<'y$ if and only if $\tau(x)<\tau(y)$. Then $<'$ is a linear order
that agrees with $<$ on $F\times F$, since $\tau$ fixes $F$ pointwise, and
$a<'b$ if and only if $b<a$, so ${<'}\neq{<}$. Hence $\mathrm{LO}(\mathbb{N})$ has
no isolated points.
:::

:::{prf:corollary}
:label: cor-wlp-product-permutation

Let $0<p<1$, give $G_p^{\mathbb{N}}$ the product topology, and let $S_\infty$
permute the coordinates. Then $M(G_p^{\mathbb{N}}\rtimes S_\infty)$, with
$G_p^{\mathbb{N}}\rtimes S_\infty$ as in {prf:ref}`lem-wlp-semidirect`, is
$\mathrm{LO}(\mathbb{N})$, with $(v,\sigma)$ acting as $\sigma$.
:::

:::{prf:proof}
The permutations act by group automorphisms, and the action is jointly
continuous: finitely many output coordinates $j$ of $\sigma\cdot f$ are the
input coordinates $\sigma^{-1}(j)$, and the set of $\sigma'$ with
$\sigma'^{-1}(j)=\sigma^{-1}(j)$ for these $j$ is a neighbourhood of $\sigma$,
since inversion is continuous in $S_\infty$. By
{prf:ref}`lem-wlp-semidirect`, $G_p^{\mathbb{N}}\rtimes S_\infty$ is a Hausdorff
topological group whose closed normal subgroup $N=G_p^{\mathbb{N}}\times\{1\}$ is
topologically isomorphic to $G_p^{\mathbb{N}}$, and whose quotient by $N$ is
topologically isomorphic to $S_\infty$. The kernel $N$ is extremely amenable by
{prf:ref}`cor-wlp-products`, so {prf:ref}`prop-ea-normal`(1) reduces
the computation to $M(S_\infty)$, which is $\mathrm{LO}(\mathbb{N})$ by
{prf:ref}`thm-glasner-weiss`.
:::

(sec-ind-trace-ea)=
## Unitary groups in the trace norm

The unitary groups of trace-class perturbations of the identity are extremely
amenable in the trace norm, by a variance estimate for Lipschitz functions along
the subgroups $\operatorname{SU}(m)$ of $\operatorname{SU}(N)$. The same union of the
groups $\operatorname{SU}(n)$ with its finest group topology, the final topology,
is not extremely amenable ([](#sec-inductive-limits)).

Let $G_{\mathrm{alg}}=\bigcup_n\operatorname{SU}(n)$, for the standard block embeddings,
and write $G_{\mathrm{tr}}$ for $G_{\mathrm{alg}}$ with the topology of the unnormalised
trace-norm metric $d_1(g,h)=\operatorname{Tr}\lvert g-h\rvert$. The completion of
$G_{\mathrm{tr}}$ is

$$
\operatorname{SU}_1=\{u\in\operatorname{U}(\ell^2):u-I\in\mathcal S_1,\ \det_F(u)=1\},
$$ (eq-ind-suone)

where $\mathcal S_1$ is the ideal of trace-class operators and $\det_F$ is the
Fredholm determinant. Averaging over a compact subgroup $K$ is written
$\operatorname{Avg}_K$; the orthogonal projection onto the $K$-fixed vectors in a
unitary representation is written $\operatorname{P}^{\mathrm{fix}}_K$. For a compact
group $K$ with normalised Haar measure,

$$
\operatorname{Var}_{k\in K}\phi(k)
:=\int_K\lvert\phi(k)-\int_K\phi(k')\,\mathrm d k'\rvert^2\,\mathrm d k.
$$ (eq-ind-variance-convention)

(sec-ind-relative)=
### A relative variance estimate

Work in the compact group $\operatorname{SU}(N)$ with
$d_1(g,h)=\operatorname{Tr}\lvert g-h\rvert$, without normalising by $N$. Fix $N>m\ge2$
and write $K=\operatorname{SU}(m)$ for the upper-left block subgroup.

#### A representation inequality.

Let $e_{ij}$ be matrix units. In a finite-dimensional unitary
representation $\pi$ of $\operatorname{SU}(N)$, extend the differential complex
linearly to $\mathfrak{sl}_N(\mathbb C)$ and write
$E_{ij}=d\pi(e_{ij})$ for $i\ne j$. Then
$E_{ij}^*=E_{ji}$. Define

$$
Q=\sum_{i=1}^m\sum_{a=m+1}^N
\bigl(E_{ia}E_{ai}+E_{ai}E_{ia}\bigr).
$$ (eq-ind-cross-casimir)

The operator is positive and commutes with $K$: its summands form the
sum of squares over an orthonormal basis of the cross-block subspace,
which is invariant under conjugation by $K$.

:::{prf:lemma}
:label: lem-ind-relative-gap

Let $\operatorname{P}^{\mathrm{fix}}_K$ be the orthogonal projection onto the $K$-fixed vectors.
Then

$$
Q\ge(N-m)(I-\operatorname{P}^{\mathrm{fix}}_K).
$$ (eq-ind-relative-gap)

More precisely, on a $K$-isotypic component of highest weight
$\lambda$, $Q\ge(N-m)R$, where
$R=\lambda_1-\lambda_m$ is the highest-weight spread.
:::

:::{prf:proof}
Set $Z=d\pi(e_{11}-e_{mm})$. Matrix-unit commutators give the
following identity of self-adjoint operators:

$$
\begin{aligned}
Q-(N-m)Z
={}&2\sum_{a>m}\bigl(E_{a1}E_{1a}+E_{ma}E_{am}\bigr)\\
&+\sum_{i=2}^{m-1}\sum_{a>m}
\bigl(E_{ia}E_{ai}+E_{ai}E_{ia}\bigr)\ge0.
\end{aligned}
$$ (eq-ind-positive-identity)

The second sum is empty if $m=2$. Each term on the right is of the
form $T^*T$ or $TT^*$. For example, the identity follows by subtracting

$$
\sum_{a>m}\bigl([E_{1a},E_{a1}]-[E_{ma},E_{am}]\bigr)=(N-m)Z
$$

from {eq}`eq-ind-cross-casimir`.

On a highest-weight vector of an irreducible $K$-type, $Z$ acts by
$R=\lambda_1-\lambda_m$. For a nontrivial type, $R$ is a positive
integer. Since $Q$ is self-adjoint and commutes with $K$, each
eigenspace of $Q$ is $K$-invariant. Apply
{eq}`eq-ind-positive-identity` to a highest-weight vector in each
irreducible summand of each eigenspace. It follows that the
corresponding eigenvalue of $Q$ is at least $(N-m)R$. This also
handles multiplicities. Positivity on the trivial type completes
{eq}`eq-ind-relative-gap`.
:::

#### Cross-block energy.

For $i\le m<a$, put

$$
X_{ia}=\frac{e_{ia}-e_{ai}}{\sqrt2},\qquad
Y_{ia}=\frac{\mathrm i(e_{ia}+e_{ai})}{\sqrt2}.
$$

These are Hilbert–Schmidt orthonormal in $\mathfrak{su}(N)$ for
$\langle X,Y\rangle=-\operatorname{Tr}(XY)$. Write
$D_Xf(g)=\left.\frac{\mathrm d}{\mathrm dt}\right|_{t=0}f(e^{tX}g)$.

:::{prf:lemma}
:label: lem-ind-energy

If $f$ is smooth, real, and $L$-Lipschitz for $d_1$, then at every
$g\in\operatorname{SU}(N)$,

$$
\sum_{i\le m<a}\bigl(\lvert D_{X_{ia}}f(g)\rvert^2+
\lvert D_{Y_{ia}}f(g)\rvert^2\bigr)\le2mL^2.
$$ (eq-ind-energy-bound)
:::

:::{prf:proof}
For traceless Hermitian $A$,
$\lvert df_g(\mathrm iAg)\rvert\le L\lVert A\rVert_1$.
Extend this real linear functional from the traceless Hermitian
subspace by the Hahn–Banach theorem. Trace-norm duality gives a Hermitian
matrix $B$ with

$$
df_g(\mathrm iAg)=\operatorname{Tr}(BA),\qquad \lVert B\rVert_{\mathrm{op}}\le L.
$$

The extension is determined only up to adding a real multiple of the
identity, since the trace annihilates the traceless Hermitian subspace;
the entries $B_{ia}$ with $i\le m<a$, which are the only ones used
below, are the same for every admissible extension. The choice of $B$ is
pointwise; no measurable choice is required.
Let $P_m$ be projection onto the first $m$ coordinates. Direct
calculation gives

$$
\begin{aligned}
\sum_{i\le m<a}\bigl(\lvert D_{X_{ia}}f(g)\rvert^2+
\lvert D_{Y_{ia}}f(g)\rvert^2\bigr)
&=2\sum_{i\le m<a}\lvert B_{ia}\rvert^2\\
&=2\lVert P_mB(I-P_m)\rVert_{\mathrm{HS}}^2\le2mL^2.
\end{aligned}
$$
:::

:::{prf:theorem}
:label: thm-ind-variance

Every real $L$-Lipschitz $f$ on $(\operatorname{SU}(N),d_1)$ satisfies

$$
\int_{\operatorname{SU}(N)}\operatorname{Var}_{k\in K}f(kh)\,\mathrm d h\le\frac{2mL^2}{N-m}.
$$ (eq-ind-variance)

For a finite collection $f_1,\ldots,f_r$ with respective Lipschitz
constants $L_1,\ldots,L_r$, some $h\in\operatorname{SU}(N)$ satisfies

$$
\sum_{i=1}^r\operatorname{Var}_{k\in K}f_i(kh)
\le\frac{2m}{N-m}\sum_{i=1}^rL_i^2.
$$ (eq-ind-finite-variance)
:::

:::{prf:proof}
Use the left regular representation $U(k)f(g)=f(k^{-1}g)$.
Its differential is $-D_X$, so the operator in
{eq}`eq-ind-cross-casimir` is

$$
Q=-\sum_{i\le m<a}(D_{X_{ia}}^2+D_{Y_{ia}}^2).
$$

Peter–Weyl decomposition applies {prf:ref}`lem-ind-relative-gap` to
each finite-dimensional summand. Summing the resulting quadratic-form
inequality and integrating by parts gives, for smooth $f$,

$$
\lVert f-\operatorname{Avg}_Kf\rVert_2^2\le\frac{1}{N-m}
\int_{\operatorname{SU}(N)}\sum_{i\le m<a}
\bigl(\lvert D_{X_{ia}}f\rvert^2+\lvert D_{Y_{ia}}f\rvert^2\bigr)\,\mathrm d g.
$$ (eq-ind-form-bound)

Here $(\operatorname{Avg}_Kf)(g)=\int_Kf(kg)\,\mathrm d k$, which is the projection
$\operatorname{P}^{\mathrm{fix}}_K$ of {prf:ref}`lem-ind-relative-gap` for the left regular
representation. Haar invariance shows that

$$
\lVert f-\operatorname{Avg}_Kf\rVert_2^2=\int_{\operatorname{SU}(N)}\operatorname{Var}_{k\in K}f(kg)\,\mathrm d g.
$$

{prf:ref}`lem-ind-energy` proves {eq}`eq-ind-variance` for smooth functions.
The quadratic-form passage can equivalently be obtained first for
finite Peter–Weyl sums and then by their convergence in the relevant
first-order Sobolev norm.

For general Lipschitz $f$, pass to the right convolutions
$f_\varepsilon(g)=\int_{\operatorname{SU}(N)}f(gu)\varphi_\varepsilon(u)\,\mathrm d u$ with a
smooth nonnegative Haar approximate identity $\varphi_\varepsilon$.
Right convolution is smooth in the left translation directions
differentiated above. Right invariance of $d_1$ preserves the Lipschitz
constant, and the convolutions converge uniformly. Their variances
therefore converge uniformly, proving {eq}`eq-ind-variance`. Sum the
inequality over $i$ and choose a point where the sum is no greater
than its average to obtain {eq}`eq-ind-finite-variance`.
:::

In particular, if

$$
\Delta_{m,r}(N)=
\sup_{\substack{f_i:\operatorname{SU}(N)\to[0,1]\\\operatorname{Lip}_{d_1}(f_i)\le1}}
\min_{h\in\operatorname{SU}(N)}\sum_{i=1}^r\operatorname{Var}_{k\in\operatorname{SU}(m)}f_i(kh),
$$

then $\Delta_{m,r}(N)\le2mr/(N-m)$. The functions in the supremum
may depend on $N$.

### Extreme amenability

The following elementary dynamical lemma makes the passage from finite
observables to fixed points explicit.

:::{prf:lemma}
:label: lem-ind-variance-to-fixed

Let a metrizable topological group $\Gamma$ have a compatible right-invariant
metric and contain an increasing sequence of compact subgroups $K_m$
with dense union. Suppose that for each $m$ and every finite family
of bounded real Lipschitz functions $b_1,\ldots,b_r$ on $\Gamma$,

$$
\inf_{h\in\Gamma}\sum_i\operatorname{Var}_{k\in K_m}b_i(kh)=0.
$$ (eq-ind-flatness-hyp)

Then $\Gamma$ is extremely amenable.
:::

:::{prf:proof}
Consider a continuous action of $\Gamma$ on a nonempty compact Hausdorff
space $Z$, and fix $z_*\in Z$. If $A\in C(Z,\mathbb R)$, the orbit
function $a(g)=A(gz_*)$ is bounded and right-uniformly continuous,
since

$$
\sup_g\lvert a(ug)-a(g)\rvert\le
\sup_{z\in Z}\lvert A(uz)-A(z)\rvert\longrightarrow0.
$$

For a compatible right-invariant metric this is ordinary uniform
continuity, since $d(ug,g)=d(u,e)$ for all $g$. Every bounded uniformly continuous real function on a
metric space is uniformly approximable by bounded Lipschitz
functions. For example, the functions
$a_L(x)=\inf_y\{a(y)+L d(x,y)\}$ are bounded and $L$-Lipschitz
and converge uniformly to $a$ as $L\to\infty$. Uniform continuity
controls points with $d(x,y)$ small, and boundedness excludes all
other points once $L$ is large.

Fix a finite subset $S\subseteq K_m$, finitely many
$A_1,\ldots,A_r\in C(Z,\mathbb R)$, and $\varepsilon>0$. Approximate the
associated orbit functions $a_i$ uniformly by bounded Lipschitz
functions $b_i$. Given $h$, let $c_i=\int_{K_m}b_i(kh)\,\mathrm d k$.
For $s\in S$, Haar invariance and $\lvert v-w\rvert^2\le
2\lvert v-c_i\rvert^2+2\lvert w-c_i\rvert^2$ give

$$
\int_{K_m}\sum_{s\in S}\sum_i
\lvert b_i(skh)-b_i(kh)\rvert^2\,\mathrm d k
\le4\lvert S\rvert\sum_i\operatorname{Var}_{k\in K_m}b_i(kh).
$$

By {eq}`eq-ind-flatness-hyp`, choose $h$ making the right side
arbitrarily small and then a $k$ where the integrand is small.
Choosing the uniform approximations sufficiently accurate produces
$z=khz_*$ such that

$$
\lvert A_i(sz)-A_i(z)\rvert<\varepsilon\qquad(s\in S,\ 1\le i\le r).
$$

Every finite subset of $\bigcup_mK_m$ lies in a common stage.
Compactness of $Z$, applied to the closed finite sets of approximate
fixed-point conditions, now gives a point at which
$A(sz)=A(z)$ for every $A\in C(Z,\mathbb R)$ and every
$s\in\bigcup_mK_m$. Continuous real functions separate points of
$Z$, so this point is fixed by the dense union. Continuity makes it
fixed by all of $\Gamma$.
:::

:::{prf:lemma}
:label: lem-ind-density

The trace-norm completion of $G_{\mathrm{tr}}$ is $\operatorname{SU}_1$.
:::

:::{prf:proof}
The set $\operatorname{SU}_1$ is closed in $I+\mathcal S_1$ for the trace norm:
unitarity is closed under operator-norm convergence, and the
Fredholm determinant is trace-norm continuous. Thus it is complete.

Let $u\in\operatorname{SU}_1$. Functional calculus gives $u=e^{\mathrm iA}$
with $A=A^*\in\mathcal S_1$: choose principal arguments for the eigenvalues
of $u$, which accumulate only at $1$ because $u-I$ is compact
(so only finitely many eigenvalues can lie near $-1$), using
$\lvert t\rvert\le(\pi/2)\lvert e^{\mathrm it}-1\rvert$ for $\lvert t\rvert\le\pi$.
The identity $\det_F(e^{\mathrm iA})=e^{\mathrm i\operatorname{Tr} A}$ gives
$\operatorname{Tr} A\in2\pi\mathbb Z$.

Let $P_n$ be the standard coordinate projection and put
$A_n=P_nAP_n$. Define $h_n$ on the first $n+1$ coordinates by

$$
h_n=e^{\mathrm iA_n|_{P_n\ell^2}}
\oplus e^{-\mathrm i\operatorname{Tr} A_n},
$$

and extend it by the identity. Then $h_n\in\operatorname{SU}(n+1)$.
Since $A_n\to A$ in trace norm, the integral formula for the
difference of two exponentials gives
$\lVert e^{\mathrm iA_n}-e^{\mathrm iA}\rVert_1\le\lVert A_n-A\rVert_1$.
Also $e^{-\mathrm i\operatorname{Tr} A_n}\to1$. The triangle inequality therefore
gives $h_n\to u$ in trace norm.
:::

:::{prf:theorem} Unitary trace-class perturbations of the identity
:label: thm-lupini-trace-class

The group

$$
SU_1=\{u\in U(\ell^2) : u-I \text{ is trace class and } \det(u)=1\},
$$

where $\det$ is the Fredholm determinant, is extremely amenable in the
topology of the trace norm $\|u-v\|_1=\mathrm{Tr}|u-v|$, and so is its dense
subgroup $\bigcup_nSU(n)$ with the same topology.
:::

:::{prf:proof}
Here $G_{\mathrm{tr}}$ is $\bigcup_n\operatorname{SU}(n)$ with the trace-norm metric,
and $\operatorname{SU}_1$ is its completion {eq}`eq-ind-suone`. For either
$\Gamma=G_{\mathrm{tr}}$ or $\Gamma=\operatorname{SU}_1$, restrict any finite
family of bounded Lipschitz functions on $\Gamma$ to $\operatorname{SU}(N)$.
For each fixed $m$, inequality {eq}`eq-ind-finite-variance` tends to
zero as $N\to\infty$. Thus {eq}`eq-ind-flatness-hyp` holds.
The trace-norm metric is bi-invariant, in particular right-invariant,
and the compact subgroups
$\operatorname{SU}(m)$ have dense union in $\Gamma$, by {prf:ref}`lem-ind-density` in
the second case. {prf:ref}`lem-ind-variance-to-fixed` proves extreme
amenability.
:::

The variance estimate of {prf:ref}`thm-ind-variance` concerns variance along a
fixed subgroup; it does not assert concentration of a function around its mean over
the entire large group. The final topology on $G_{\mathrm{alg}}$ is strictly finer
than the trace-norm topology; [](#sec-ind-separation) gives an explicit
function separating the two right uniformities.

:::{prf:remark} Summary of the examples in this encyclopaedia
:label: rem-ea-summary

1. The groups $L^0(\varphi,\mathbb{R})$ built from pathological submeasures
   ({prf:ref}`rem-herer-christensen`).
2. The unitary group of $\ell^2$ with the strong operator topology
   ({prf:ref}`thm-gromov-milman`), and more generally Lévy groups
   ({prf:ref}`rem-levy`).
3. $\mathrm{Aut}(\mathbb{Q},<)$ and $\mathrm{Homeo}_+[0,1]$
   ({prf:ref}`thm-pestov-ea`).
4. Automorphism groups of Fraïssé limits of Fraïssé order classes with the
   Ramsey property ({prf:ref}`thm-kpt`), such as the order expansions in
   {prf:ref}`ex-kpt-computations`.
5. The stabiliser of the standard chain in $\mathrm{Homeo}(E)$, for $E$ the
   Cantor set ({prf:ref}`ex-standard-chain`), and the stabiliser of a
   generic connected chain in the homeomorphism group of the Lelek fan
   ({prf:ref}`rem-lelek-method`).
6. The group $\operatorname{SU}_1$ of unitary trace-class perturbations of the
   identity with determinant one, and its dense subgroup
   $\bigcup_n\operatorname{SU}(n)$, with the trace norm
   ({prf:ref}`thm-lupini-trace-class`).
7. The additive group of $L^p([0,1];\mathbb{R})$ for $0<p<1$, which has no
   nontrivial compact subgroup ({prf:ref}`cor-wlp-ea` and
   {prf:ref}`prop-wlp-no-compact`).
8. The stabiliser of a point $p$ in the homeomorphism group of the pseudo-arc, and its closed
   normal subgroup of the homeomorphisms that map every subcontinuum containing $p$ onto itself
   ({prf:ref}`thm-point-stabilisers-pseudo-arc-extremely-amenable`). These groups have no
   nontrivial unitary representations
   ({prf:ref}`thm-unitary-representations-pseudo-arc-groups`) and are not Roelcke precompact
   ({prf:ref}`prop-pseudo-arc-groups-not-roelcke-precompact`).

By {prf:ref}`cor-lc-not-ea`, none of these groups is locally compact.
:::

% history

The first extremely amenable groups were found by Herer and Christensen in 1975
{cite:p}`HererChristensen1975`. That locally compact groups other than the trivial one are never
extremely amenable was first shown, according to Giordano and Pestov
{cite:p}`GiordanoPestov2007`, by Granirer and Lau {cite:p}`GranirerLau1971`. The method of
concentration of measure was brought to the subject by Gromov and Milman in 1983
{cite:p}`GromovMilman1983`. With it Glasner and, independently and without publishing it,
Furstenberg and Weiss proved the statement of {prf:ref}`rem-l0`, soon after that paper;
Glasner's proof appeared in 1998 {cite:p}`Glasner1998, Pestov2006`.

{prf:ref}`thm-pestov-urysohn` was proved by Pestov in 2002, after Gromov and Uspenskij had both
conjectured it for the Urysohn space {cite:p}`Pestov2002`. The embedding of topological groups
into isometry groups of generalised Urysohn spaces is due to Uspenskij {cite:p}`Uspenskij2008`,
who had treated the groups with a countable base in 1990 {cite:p}`Uspenskij1990`. A second proof
for the Urysohn space, by Kechris, Pestov, and Todorcevic {cite:p}`KPT2005`, uses the theorem of
Nešetřil that finite ordered metric spaces have the Ramsey property {cite:p}`Nesetril2007`.
{prf:ref}`thm-giordano-pestov` is due to Giordano and Pestov {cite:p}`GiordanoPestov2007`, who
had announced some of their results in 2002 {cite:p}`GiordanoPestov2002`. Its last part
strengthens a result of de la Harpe, by which an approximately finite-dimensional von Neumann
algebra is recognised from the amenability of its unitary group.

Whirly actions of Polish groups on measure spaces were studied in 2005 by Glasner, Tsirelson, and
Weiss, who showed that every invariant probability measure on a flow of a Polish Lévy group is
supported on fixed points {cite:p}`GlasnerTsirelsonWeiss2005`. Pestov called a Polish group
whirly amenable when it is amenable and has this property, and derived it from nets of measures
that concentrate and converge to invariance {cite:p}`Pestov2010`. Pestov and Schneider extended
the definition and the criterion to all topological groups in 2017
{cite:p}`PestovSchneider2017`, and Schneider derived the criterion from a more general estimate
in 2019 {cite:p}`Schneider2019`. {prf:ref}`prop-wlp-whirly-criterion` is a version for abelian
groups.

An extremely amenable group without nontrivial compact subgroups was already known: Giordano and
Pestov remark that the group of real measurable functions, with convergence in measure, is one,
and so is not a Lévy group (Remark 2.21 of {cite}`GiordanoPestov2007`). For the additive groups
of $L^p$ with $0<p<1$, Ronquillo Rivera proved in a dissertation of 2018 that they have no
nontrivial continuous characters, and listed them among the groups for which extreme amenability
was not known. A preprint of Lupini of 2026, which has not been refereed, attributes the
question to this dissertation and answers it (Question 1.1 of {cite}`LupiniLp2026`). The results
of [](#sec-wlp) are from this preprint, with its proofs, also for the standard facts in
{prf:ref}`lem-wlp-lipschitz` and {prf:ref}`lem-wlp-bounded-differences`. Its version of
{prf:ref}`lem-wlp-uniform-transfer` does not assume that the group is separable. The method of
{prf:ref}`rem-wlp-coprecompact` was used by Ben Yaacov, Melleray, and Tsankov {cite:p}`BYMT2017`.
The characterisation of the Cantor space in {prf:ref}`prop-wlp-lo-cantor` is Brouwer's, and is
taken from the book of Kechris {cite:p}`Kechris1995`.

Gromov and Milman had obtained the Lévy property for the groups $\operatorname{SU}(n)$ with the
Hilbert–Schmidt metric {cite:p}`GromovMilman1983`. {prf:ref}`thm-lupini-trace-class`, for the
trace norm, and the rest of [](#sec-ind-trace-ea) are due to Codenotti, Geiß, and Lupini. They
are from a preprint of 2026, which has not been refereed {cite:p}`LupiniInductive2026`; its
version of 13 September 2026 lists Codenotti and Lupini as its authors.

Uspenskij asked in 2009 whether the stabiliser of a point of the pseudo-arc is extremely amenable
(Question 1.3, pp. 5–6 of {cite}`Uspenskij2009`). A preprint of Codenotti and Lupini posted on
Zenodo in 2026, which has not been refereed, answers this positively (Theorem B of
{cite}`CodenottiLupiniMinimal2026`). The proof first treats the subgroup of the homeomorphisms that
map every subcontinuum containing the point onto itself. For this subgroup it uses finite models
with a spectral gap in place of concentration of measure or a Ramsey theorem. The quotient of the
stabiliser by this subgroup is isomorphic to the group of increasing homeomorphisms of the
interval, to which {prf:ref}`thm-pestov-ea` applies. The proof is on
[](#sec-universal-minimal-flow-of-the-homeomorphism-group-of-the-pseudo-arc).
