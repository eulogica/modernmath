(sec-mixing-of-all-orders-for-countable-groups)=
# Mixing of all orders for actions of countable groups

An action of a group on a probability space is mixing of all orders if any finite number of events become nearly independent when they are
moved by elements of the group that are far apart from each other. For example, let a countable group $\Gamma$ act by translations on the
families $(x_\gamma)_{\gamma\in\Gamma}$ of independent tosses of a fair coin. An event that depends on finitely many tosses is moved to an
event that depends on other tosses, and finitely many such events are independent as soon as these finite sets of tosses are disjoint. This
page is about the consequences of mixing for arbitrary groups, and about the set of all mixing actions of a countable group.

This page contains, as its main results, the description of mixing by the coefficients of the Koopman representation
({prf:ref}`prop-mixing-by-koopman-coefficients`), the theorem that a mixing action has no rigid functions except the constant ones
({prf:ref}`prop-mixing-actions-have-no-rigid-vectors`), and the theorem that in the Polish space of the actions of a countable group the
weakly mixing actions form a $G_\delta$ set and the actions that are mixing of a given order, or of every order, form a Borel set
({prf:ref}`prop-mixing-classes-are-borel`).

It also contains the language of spread tuples ({prf:ref}`def-spread-tuples`); criteria for mixing of order $k$ on a generating algebra, on
a dense family of sets, for functions, and along sequences ({prf:ref}`prop-mixing-on-a-generating-algebra`), with an estimate for them
({prf:ref}`lem-correlations-and-distances-of-sets`); products of arbitrarily many actions and unions of factors
({prf:ref}`prop-mixing-of-factors-and-products`); the restriction to infinite subgroups ({prf:ref}`prop-mixing-of-infinite-subgroups`); the
limits of correlations along sequences that do not spread ({prf:ref}`prop-correlations-along-arbitrary-sequences`); a lemma on coefficients
that vanish at infinity ({prf:ref}`lem-coefficients-that-vanish-at-infinity`); a description of weak mixing by a single sequence of
operators ({prf:ref}`prop-weak-mixing-by-koopman-operators`); the invariant functions of the product of a mixing action with an arbitrary
action ({prf:ref}`prop-mixing-and-products-with-arbitrary-actions`); mildly mixing actions ({prf:ref}`def-mildly-mixing-action`) with their
description by sets ({prf:ref}`prop-rigid-functions-and-rigid-sets`) and the statement that they form a coanalytic set
({prf:ref}`prop-mildly-mixing-actions-are-coanalytic`); the continuity of correlations on the space of actions
({prf:ref}`lem-correlations-in-the-space-of-actions`); and examples ({prf:ref}`ex-mixing-of-group-actions`).

**Conventions.** Groups are discrete, so that their compact subsets are the finite ones, and they may be uncountable unless the contrary is
said. The identity element is $e$. If a group $G$ acts on $X$, then $g^{-1}(A)=\{x\in X:gx\in A\}$ for $g\in G$ and $A\subseteq X$. Mixing,
mixing of order $k$, and weak mixing are as in {prf:ref}`def-mixing-action`, {prf:ref}`def-mixing-of-higher-order-for-actions`, and
{prf:ref}`def-weakly-mixing-action`. So mixing of order $k$ is about $k+1$ sets, and mixing of order $1$ is the same as mixing
({prf:ref}`prop-order-one-for-actions`). Every action of a finite group that preserves the measure is mixing of every order
({prf:ref}`prop-order-zero-and-compact-groups`). The space $L^2(\mu)$ consists of complex functions, with $\langle f,h\rangle=\int
f\overline{h}\,d\mu$, and

$$
L^2_0(\mu)=\Big\{f\in L^2(\mu):\int f\,d\mu=0\Big\}
$$

is the orthogonal complement of the constant functions. The Koopman representation is given by $(\pi(g)f)(x)=f(g^{-1}x)$
({prf:ref}`def-koopman-representation`). Filters may contain the empty set ({prf:ref}`def-ultrafilter`). A standard probability space is a
standard Borel space with a probability measure on its Borel sets, and $\mathbb{N}=\{0,1,2,\dots\}$.

(sec-moa-criteria)=
## Spread tuples and criteria for mixing

:::{prf:definition} Spread tuples and limits at infinity
:label: def-spread-tuples

Let $G$ be a group, and let $k\in\mathbb{N}$.

1. Let $K$ be a finite subset of $G$. A tuple $(g_0,\dots,g_k)\in G^{k+1}$ is *$K$-spread* if $g_ig_j^{-1}\notin K$ for all
   $i,j\in\{0,\dots,k\}$ with $i\neq j$. The sets $M\subseteq G^{k+1}$ for which there is a finite set $K\subseteq G$ such that $M$ contains
   all $K$-spread tuples form a filter $\mathcal{F}_k$ on $G^{k+1}$, the *filter of spread tuples*.
1. A sequence $(h_n)_{n\in\mathbb{N}}$ in $G$ *tends to infinity* if for every finite set $K\subseteq G$ there are only finitely many $n$
   with $h_n\in K$. A sequence of tuples $g(n)=(g_0(n),\dots,g_k(n))$ in $G^{k+1}$ *spreads* if the sequence $(g_i(n)g_j(n)^{-1})_n$ tends
   to infinity for all $i\neq j$.
1. A function $\varphi\colon G\to\mathbb{C}$ *vanishes at infinity* if the set $\{g\in G:|\varphi(g)|\geq\varepsilon\}$ is finite for every
   $\varepsilon>0$.
:::

The sets in (1) form a filter, because a tuple is $K\cup L$-spread if and only if it is $K$-spread and $L$-spread. An action of $G$ that
preserves a probability measure $\mu$ is mixing of order $k$ if and only if for all measurable sets $A_0,\dots,A_k$ the numbers
$\mu(\bigcap_ig_i^{-1}(A_i))$ have the limit $\prod_i\mu(A_i)$ as $(g_0,\dots,g_k)$ tends along $\mathcal{F}_k$. If $G$ is infinite, then
there are $K$-spread tuples for every finite set $K$, because one can choose $g_0,\dots,g_k$ one after another with $g_j\notin Kg_i\cup
K^{-1}g_i$ for $i<j$. If $G$ is finite and $k\geq1$, then there are no $G$-spread tuples, and no sequence in $G$ tends to infinity.

A sequence whose members are pairwise different tends to infinity, and a sequence that tends to infinity has infinitely many different
members. So a function $\varphi$ on $G$ vanishes at infinity if and only if $\varphi(h_n)\to0$ for every sequence $(h_n)$ that tends to
infinity: if the set $\{|\varphi|\geq\varepsilon\}$ is infinite, it contains a sequence of pairwise different elements.

:::{prf:lemma} Correlations and distances of sets
:label: lem-correlations-and-distances-of-sets

Let $(X,\mathcal{A},\mu)$ be a probability space, let $k\in\mathbb{N}$, and for $0\leq i\leq k$ let $T_i\colon X\to X$ be a map that
preserves $\mu$. Let $A_i\in\mathcal{A}$ and $D_i\in\mathcal{A}$ for $0\leq i\leq k$. The numbers

$$
c(A_0,\dots,A_k)=\mu\Big(\bigcap_{i=0}^kT_i^{-1}(A_i)\Big)-\prod_{i=0}^k\mu(A_i)
$$

satisfy

$$
\big|c(A_0,\dots,A_k)-c(D_0,\dots,D_k)\big|\leq2\sum_{i=0}^k\mu(A_i\mathbin{\triangle}D_i).
$$
:::

:::{prf:proof}
A point that lies in exactly one of the sets $\bigcap_iT_i^{-1}(A_i)$ and $\bigcap_iT_i^{-1}(D_i)$ lies in
$T_i^{-1}(A_i\mathbin{\triangle}D_i)$ for some $i$. As the maps preserve $\mu$, the measures of the two intersections differ by at most
$\sum_i\mu(A_i\mathbin{\triangle}D_i)$, by {prf:ref}`thm-metric-of-measurable-sets`(2). For numbers $a_i,d_i\in[0,1]$ we have

$$
\prod_{i=0}^ka_i-\prod_{i=0}^kd_i=\sum_{j=0}^kd_0\cdots d_{j-1}\,(a_j-d_j)\,a_{j+1}\cdots a_k,
$$

and so $|\prod_ia_i-\prod_id_i|\leq\sum_j|a_j-d_j|$. For $a_i=\mu(A_i)$ and $d_i=\mu(D_i)$ the last sum is at most
$\sum_i\mu(A_i\mathbin{\triangle}D_i)$, again by {prf:ref}`thm-metric-of-measurable-sets`(2).
:::

:::{prf:proposition} Criteria for mixing of higher order
:label: prop-mixing-on-a-generating-algebra

Let a group $G$ act on a probability space $(X,\mathcal{A},\mu)$ by measurable maps such that the action preserves $\mu$, and let
$k\in\mathbb{N}$. For sets $A_0,\dots,A_k\in\mathcal{A}$ let $(\ast)$ be the condition

$$
\mu\Big(\bigcap_{i=0}^kg_i^{-1}(A_i)\Big)\to\prod_{i=0}^k\mu(A_i)\qquad\text{as }(g_0,\dots,g_k)\text{ tends along }\mathcal{F}_k,
$$

where $\mathcal{F}_k$ is the filter of spread tuples on $G^{k+1}$. The following are equivalent:

- (a) the action is mixing of order $k$;
- (b) there is a $\pi$-system $\mathcal{C}\subseteq\mathcal{A}$ with $\sigma(\mathcal{C})=\mathcal{A}$ such that the union of some sequence
  of members of $\mathcal{C}$ is conull and such that $(\ast)$ holds for all $A_0,\dots,A_k\in\mathcal{C}$;
- (c) there is a set $\mathcal{D}\subseteq\mathcal{A}$ such that for all $A\in\mathcal{A}$ and $\varepsilon>0$ there is $D\in\mathcal{D}$
  with $\mu(A\mathbin{\triangle}D)<\varepsilon$ and such that $(\ast)$ holds for all $A_0,\dots,A_k\in\mathcal{D}$;
- (d) for all $f_0,\dots,f_k\in L^{k+1}(\mu)$ the integrals $\int\prod_if_i(g_ix)\,d\mu(x)$ have the limit $\prod_i\int f_i\,d\mu$ as
  $(g_0,\dots,g_k)$ tends along $\mathcal{F}_k$;
- (e) there are sets $E_0,\dots,E_k\subseteq L^{k+1}(\mu)$ whose linear combinations are dense in $L^{k+1}(\mu)$ such that the condition in
  (d) holds whenever $f_i\in E_i$ for $0\leq i\leq k$;
- (f) for every sequence of tuples $g(n)=(g_0(n),\dots,g_k(n))$ in $G^{k+1}$ that spreads and for all $A_0,\dots,A_k\in\mathcal{A}$ we have

  $$
    \lim_{n\to\infty}\mu\Big(\bigcap_{i=0}^kg_i(n)^{-1}(A_i)\Big)=\prod_{i=0}^k\mu(A_i).
  $$

In particular the action is mixing of order $k$ if $(\ast)$ holds for the members of an algebra of sets that generates $\mathcal{A}$.
:::

:::{prf:proof}
Condition (a) says that $(\ast)$ holds for all $A_0,\dots,A_k\in\mathcal{A}$. So (a) implies (b) and (c), with $\mathcal{C}=\mathcal{A}$ and
$\mathcal{D}=\mathcal{A}$. The filter $\mathcal{F}_k$ on $\Lambda=G^{k+1}$ and the maps $T_{\lambda,i}(x)=g_ix$ for
$\lambda=(g_0,\dots,g_k)$ are as in {prf:ref}`lem-correlations-on-a-pi-system`, and this lemma says that (b) implies (a). For the same
filter and the same maps {prf:ref}`prop-correlations-of-functions` says that (a), (d), and (e) are equivalent, where (a) implies (e) with
$E_i=L^{k+1}(\mu)$. An algebra of sets that generates $\mathcal{A}$ is a $\pi$-system and contains $X$, and so it satisfies the conditions
on $\mathcal{C}$ in (b).

(c)$\Rightarrow$(a) Let $A_0,\dots,A_k\in\mathcal{A}$ and $\varepsilon>0$. Choose $D_i\in\mathcal{D}$ with
$\mu(A_i\mathbin{\triangle}D_i)<\varepsilon/(4(k+1))$. By $(\ast)$ for $D_0,\dots,D_k$ there is a finite set $K$ such that
$|\mu(\bigcap_ig_i^{-1}(D_i))-\prod_i\mu(D_i)|<\varepsilon/2$ for all $K$-spread tuples. By
{prf:ref}`lem-correlations-and-distances-of-sets` for the maps $x\mapsto g_ix$ we have
$|\mu(\bigcap_ig_i^{-1}(A_i))-\prod_i\mu(A_i)|<\varepsilon$ for these tuples.

(a)$\Rightarrow$(f) Let $(g(n))$ be a sequence that spreads, let $\varepsilon>0$, and let $K$ be a finite set as in
{prf:ref}`def-mixing-of-higher-order-for-actions` for $A_0,\dots,A_k$ and $\varepsilon$. There are only finitely many pairs $(i,j)$, and so
$g(n)$ is $K$-spread for all but finitely many $n$. For these $n$ the two numbers in (f) differ by less than $\varepsilon$.

(f)$\Rightarrow$(a) Suppose that (a) does not hold. Then there are $A_0,\dots,A_k\in\mathcal{A}$ and $\varepsilon>0$ such that for every
finite set $K\subseteq G$ there is a $K$-spread tuple with $|\mu(\bigcap_ig_i^{-1}(A_i))-\prod_i\mu(A_i)|\geq\varepsilon$. We choose such
tuples $g(0),g(1),\dots$ one after another such that $g(n)$ is $K_n$-spread for the finite set $K_n=\{g_i(m)g_j(m)^{-1}:m<n,\ i\neq j\}$.
For $i\neq j$ the elements $g_i(n)g_j(n)^{-1}$ with $n\in\mathbb{N}$ are pairwise different. So the sequence $(g(n))$ spreads, and (f) does
not hold for it.
:::

Condition (b) is used below for cylinder sets in products, and condition (c) for a countable family of sets.

(sec-moa-permanence)=
## Products, unions of factors, and subgroups

A factor of an action that is mixing of order $k$ is mixing of order $k$ ({prf:ref}`thm-factors-and-higher-order-mixing`(2)). The following
two statements are about products, about actions that are built from an increasing family of factors, and about subgroups.

:::{prf:proposition} Products and unions of factors
:label: prop-mixing-of-factors-and-products

Let $G$ be a group, and let $k\in\mathbb{N}$.

1. Let $(X_i,\mathcal{A}_i,\mu_i)_{i\in I}$ be a nonempty family of probability spaces, and let $G$ act on each $X_i$ by measurable maps
   such that the action preserves $\mu_i$. The action $g(x_i)_{i\in I}=(gx_i)_{i\in I}$ of $G$ on the product $\prod_{i\in I}X_i$ preserves
   the product measure $\bigotimes_{i\in I}\mu_i$, and it is mixing of order $k$ for this measure if and only if, for every $i\in I$, the
   action on $X_i$ is mixing of order $k$ for $\mu_i$.
1. Let $G$ act on a probability space $(X,\mathcal{A},\mu)$ by measurable maps such that the action preserves $\mu$, and let
   $(\mathcal{A}_\lambda)_{\lambda\in\Lambda}$ be a nonempty family of $\sigma$-algebras $\mathcal{A}_\lambda\subseteq\mathcal{A}$ with the
   following properties: $g^{-1}(A)\in\mathcal{A}_\lambda$ for all $g\in G$ and $A\in\mathcal{A}_\lambda$; any two of these
   $\sigma$-algebras are contained in a third one; and their union generates $\mathcal{A}$. The action is mixing of order $k$ for $\mu$ if
   and only if, for every $\lambda\in\Lambda$, the action on $(X,\mathcal{A}_\lambda)$ is mixing of order $k$ for the restriction of $\mu$
   to $\mathcal{A}_\lambda$.
:::

:::{prf:proof}
(1) Let $X=\prod_iX_i$ and $\mu=\bigotimes_i\mu_i$. The maps $x\mapsto gx$ of $X$ are measurable, and they preserve $\mu$ by
{prf:ref}`prop-rules-for-infinite-products`(3). Suppose that all the actions on the spaces $X_i$ are mixing of order $k$. Let $\mathcal{C}$
be the $\pi$-system of the sets

$$
\{x\in X:x_i\in A_i\text{ for all }i\in J\}\qquad(J\subseteq I\text{ finite},\ A_i\in\mathcal{A}_i\text{ for }i\in J).
$$

It contains $X$, and it generates the product $\sigma$-algebra by {prf:ref}`prop-generators-of-products`(1). Let
$C_0,\dots,C_k\in\mathcal{C}$. We may use the same finite set $J$ for all these sets, because a condition $x_i\in X_i$ can be added, and so
$C_j=\{x:x_i\in A_{j,i}\text{ for all }i\in J\}$ with $A_{j,i}\in\mathcal{A}_i$. For $g_0,\dots,g_k\in G$ the set $\bigcap_jg_j^{-1}(C_j)$
consists of the $x\in X$ with $x_i\in\bigcap_jg_j^{-1}(A_{j,i})$ for all $i\in J$. By {prf:ref}`prop-rules-for-infinite-products`(1) we have

$$
\mu\Big(\bigcap_{j=0}^kg_j^{-1}(C_j)\Big)=\prod_{i\in J}\mu_i\Big(\bigcap_{j=0}^kg_j^{-1}(A_{j,i})\Big).
$$

By hypothesis each of the finitely many factors on the right has the limit $\prod_j\mu_i(A_{j,i})$ along the filter of spread tuples. So the
product has the limit $\prod_{i\in J}\prod_j\mu_i(A_{j,i})=\prod_j\mu(C_j)$. By {prf:ref}`prop-mixing-on-a-generating-algebra`,
(b)$\Rightarrow$(a), the action on $X$ is mixing of order $k$. Conversely, the coordinate map $p_i\colon X\to X_i$ is measure-preserving,
and $p_i(gx)=gp_i(x)$. So if the action on $X$ is mixing of order $k$, then the action on $X_i$ is, by
{prf:ref}`thm-factors-and-higher-order-mixing`(2).

(2) If the action is mixing of order $k$ for $\mu$, then the condition of the definition holds in particular for sets in
$\mathcal{A}_\lambda$. Conversely, let the condition hold for every $\lambda$, and let $\mathcal{C}=\bigcup_\lambda\mathcal{A}_\lambda$. Any
finitely many members of $\mathcal{C}$ lie in one $\mathcal{A}_\lambda$. So $\mathcal{C}$ is a $\pi$-system, it contains $X$, it generates
$\mathcal{A}$, and the relation $(\ast)$ of {prf:ref}`prop-mixing-on-a-generating-algebra` holds for all $A_0,\dots,A_k\in\mathcal{C}$. So
the action is mixing of order $k$.
:::

For order $1$ and two spaces, (1) is contained in {prf:ref}`thm-products-of-mixing-actions`. An example for (2) is an inverse limit: if $X$
is a product of countably many spaces with an action of $G$ such that, for every $n$, the first $n$ coordinates of $gx$ depend only on $g$
and the first $n$ coordinates of $x$, then one can take for $\mathcal{A}_n$ the sets that depend only on the first $n$ coordinates.

:::{prf:proposition} Subgroups and homomorphisms
:label: prop-mixing-of-infinite-subgroups

Let a group $G$ act on a probability space $(X,\mathcal{A},\mu)$ by measurable maps such that the action preserves $\mu$, let $H$ be a group
with a homomorphism $\rho\colon H\to G$, and let $H$ act on $X$ by $hx=\rho(h)x$. Let $k\in\mathbb{N}$.

1. If the kernel of $\rho$ is finite and the action of $G$ is mixing of order $k$, then the action of $H$ is mixing of order $k$. In
   particular the restriction of an action that is mixing of order $k$ to a subgroup is mixing of order $k$.
1. If $\rho(H)$ has finite index in $G$ and the action of $H$ is mixing of order $k$, then the action of $G$ is mixing of order $k$.
1. If the action of $G$ is mixing, $H$ is infinite, and the kernel of $\rho$ is finite, then the action of $H$ is weakly mixing, and so it
   is ergodic. In particular every infinite subgroup of $G$ acts ergodically.
1. If the action of $H$ is mixing of order $k$ for some $k\geq1$ and there is $A\in\mathcal{A}$ with $0<\mu(A)<1$, then the kernel of $\rho$
   is finite.
1. Suppose that the action of $G$ is mixing, that $X$ is a standard Borel space with its Borel sets, and that there is a measurable set $A$
   with $0<\mu(A)<1$. Then $\mu(\{x\in X:gx=x\})=0$ for every element $g\in G$ of infinite order.
:::

:::{prf:proof}
(1) Let $A_0,\dots,A_k\in\mathcal{A}$ and $\varepsilon>0$, and let $K\subseteq G$ be a finite set as in
{prf:ref}`def-mixing-of-higher-order-for-actions` for the action of $G$. The set $L=\rho^{-1}(K)$ is finite, because every nonempty fibre of
$\rho$ is a coset of the kernel. If $(h_0,\dots,h_k)\in H^{k+1}$ is $L$-spread, then $(\rho(h_0),\dots,\rho(h_k))$ is $K$-spread, and the
inequality of the definition holds for this tuple.

(2) Let $c_1,\dots,c_m\in G$ be elements with $G=\bigcup_lc_l\rho(H)$. Let $A_0,\dots,A_k\in\mathcal{A}$ and $\varepsilon>0$. There are only
finitely many tuples $(l_0,\dots,l_k)\in\{1,\dots,m\}^{k+1}$. So there is a finite set $L\subseteq H$ such that

$$
\Big|\mu\Big(\bigcap_{i=0}^k\rho(h_i)^{-1}\big(c_{l_i}^{-1}(A_i)\big)\Big)-\prod_{i=0}^k\mu\big(c_{l_i}^{-1}(A_i)\big)\Big|<\varepsilon
$$

for all these tuples and all $L$-spread $(h_0,\dots,h_k)\in H^{k+1}$. Let $K$ be the finite set $\bigcup_{l,l'}c_l\rho(L)c_{l'}^{-1}$, and
let $(g_0,\dots,g_k)\in G^{k+1}$ be $K$-spread. We write $g_i=c_{l_i}\rho(h_i)$ with $h_i\in H$. For $i\neq j$ the element
$g_ig_j^{-1}=c_{l_i}\rho(h_ih_j^{-1})c_{l_j}^{-1}$ is not in $K$, and so $h_ih_j^{-1}\notin L$. As
$g_i^{-1}(A_i)=\rho(h_i)^{-1}(c_{l_i}^{-1}(A_i))$ and $\mu(c_{l_i}^{-1}(A_i))=\mu(A_i)$, the inequality above is the one that is needed for
$(g_0,\dots,g_k)$.

(3) By (1) and {prf:ref}`prop-order-one-for-actions` the action of $H$ is mixing, that is, mixing along the cofinite filter of $H$. This
filter is proper, because $H$ is infinite. So the action of $H$ is weakly mixing by {prf:ref}`thm-characterisations-of-weak-mixing`,
(c)$\Rightarrow$(a), and it is ergodic by {prf:ref}`thm-weak-mixing-implies-ergodicity`.

(4) By {prf:ref}`thm-lower-orders-of-mixing-for-actions` and {prf:ref}`prop-order-one-for-actions` the action of $H$ is mixing. Let
$\varepsilon=\mu(A)-\mu(A)^2$, which is positive. The set of the $h\in H$ with $|\mu(A\cap h^{-1}(A))-\mu(A)^2|\geq\varepsilon$ is finite.
It contains the kernel of $\rho$, because $h^{-1}(A)=A$ for $h$ in the kernel.

(5) Let $H$ be the subgroup generated by $g$, which is infinite. By (3) it acts ergodically. The set $F=\{x:gx=x\}$ is the preimage of the
diagonal of $X\times X$, which is a Borel set, under the Borel map $x\mapsto(x,gx)$. We have $g^{-1}(F)=\{x:g(gx)=gx\}=F$, and so $F$ is
invariant under $H$ and $\mu(F)\in\{0,1\}$. If $\mu(F)=1$, then $h^{-1}(A)=A$ almost everywhere for every $h\in H$. As $0<\mu(A)<1$, this
contradicts the ergodicity of $H$. So $\mu(F)=0$.
:::

By (4) the condition on the kernel in (1) cannot be omitted, except for $k=0$ and for measures with the only values $0$ and $1$. For
example, let $\mathbb{Z}^2$ act through a projection onto $\mathbb{Z}$ and a Bernoulli action of $\mathbb{Z}$ that is not trivial. This
action is weakly mixing, but it is not mixing ({prf:ref}`ex-mixing-of-group-actions`(2)). By (5), if a torsion-free group acts on a standard
probability space by a mixing action and not every measurable set has measure $0$ or $1$, then the fixed points of every element $g\neq e$
form a null set. For the order $1$ and a subgroup $H$ of $G$ the claims (1) and (2) are contained in
{prf:ref}`thm-mixing-and-closed-subgroups`.

(sec-moa-sequences)=
## Correlations along arbitrary sequences

Mixing of order $k$ is about sequences of tuples that spread. An arbitrary sequence of tuples has a subsequence for which the entries fall
into classes: the entries of one class move together, and entries of different classes move apart from each other. Mixing then gives the
limit of the correlations.

:::{prf:proposition} Limits of correlations along arbitrary sequences
:label: prop-correlations-along-arbitrary-sequences

Let $G$ be a group, let $k\in\mathbb{N}$, and let $g(n)=(g_0(n),\dots,g_k(n))$, for $n\in\mathbb{N}$, be a sequence in $G^{k+1}$.

1. There is a strictly increasing sequence $(n_p)_{p\in\mathbb{N}}$ in $\mathbb{N}$ such that, for all $i,j\in\{0,\dots,k\}$, the sequence
   $(g_i(n_p)g_j(n_p)^{-1})_p$ is constant or tends to infinity. We write $i\sim j$ if it is constant. Then $\sim$ is an equivalence
   relation on $\{0,\dots,k\}$.
1. Let $(n_p)$ be as in (1), and let $I_1,\dots,I_m$ be the classes of $\sim$. For every $l$ let $r_l$ be an element of $I_l$, and for $i\in
   I_l$ let $c_i\in G$ be the constant value of $g_i(n_p)g_{r_l}(n_p)^{-1}$. If $G$ acts on a probability space $(X,\mathcal{A},\mu)$ by
   measurable maps such that the action preserves $\mu$ and is mixing of order $m-1$, then

   $$
     \lim_{p\to\infty}\mu\Big(\bigcap_{i=0}^kg_i(n_p)^{-1}(A_i)\Big)=\prod_{l=1}^m\mu\Big(\bigcap_{i\in I_l}c_i^{-1}(A_i)\Big)
   $$

   for all $A_0,\dots,A_k\in\mathcal{A}$.
:::

:::{prf:proof}
(1) Every sequence in $G$ has a subsequence that is constant or tends to infinity: either some element occurs infinitely often, or every
element, and so every finite set, is met only finitely often. Both properties pass to subsequences. So we get the sequence $(n_p)$ if we
treat the finitely many pairs $(i,j)$ one after another. A constant sequence does not tend to infinity. The relation is reflexive because
$g_i(n)g_i(n)^{-1}=e$, it is symmetric because the inverse elements of a constant sequence form a constant sequence, and it is transitive
because $g_i(n)g_j(n)^{-1}\cdot g_j(n)g_l(n)^{-1}=g_i(n)g_l(n)^{-1}$.

(2) For $1\leq l\leq m$ let $B_l=\bigcap_{i\in I_l}c_i^{-1}(A_i)$. For $i\in I_l$ we have $g_i(n_p)=c_ig_{r_l}(n_p)$, and so

$$
\bigcap_{i=0}^kg_i(n_p)^{-1}(A_i)=\bigcap_{l=1}^mg_{r_l}(n_p)^{-1}(B_l).
$$

For $l\neq l'$ the sequence $(g_{r_l}(n_p)g_{r_{l'}}(n_p)^{-1})_p$ tends to infinity, because $r_l\not\sim r_{l'}$. So for every finite set
$K\subseteq G$ the tuple $(g_{r_1}(n_p),\dots,g_{r_m}(n_p))$ is $K$-spread for all but finitely many $p$. As the action is mixing of order
$m-1$, the measure of the set on the right tends to $\prod_l\mu(B_l)$.
:::

For example, let $T$ be an invertible mixing map, and let $\mathbb{Z}$ act by its powers. For the tuples $(0,n,n+1)$ the classes are $\{0\}$
and $\{1,2\}$, and with $r_2=1$ the proposition says that $\mu(A\cap T^{-n}(B)\cap T^{-n-1}(C))\to\mu(A)\,\mu(B\cap T^{-1}(C))$. Here mixing
of order $1$ is enough. If an action is mixing of every order, then every sequence of tuples has a subsequence along which the correlations
of all measurable sets converge, and the limits are products of correlations of fixed tuples.

(sec-moa-koopman)=
## The Koopman representation

:::{prf:lemma} Coefficients that vanish at infinity
:label: lem-coefficients-that-vanish-at-infinity

Let $G$ be a group, let $\mathcal{H}$ be a complex Hilbert space, and for $g\in G$ let $\pi(g)$ be a bounded linear operator on
$\mathcal{H}$ with $\|\pi(g)\|\leq1$. For every $h\in\mathcal{H}$ the vectors $f\in\mathcal{H}$ for which the function
$g\mapsto\langle\pi(g)f,h\rangle$ vanishes at infinity form a closed linear subspace of $\mathcal{H}$. The same holds, for every
$f\in\mathcal{H}$, for the vectors $h\in\mathcal{H}$ for which this function vanishes at infinity.
:::

:::{prf:proof}
If $\varphi$ and $\psi$ vanish at infinity, then so do $c\varphi$ for $c\in\mathbb{C}$ and $\varphi+\psi$, because
$\{|\varphi+\psi|\geq\varepsilon\}\subseteq\{|\varphi|\geq\varepsilon/2\}\cup\{|\psi|\geq\varepsilon/2\}$. So the two sets of vectors are
linear subspaces. Let $f$ be in the closure of the first one, and let $\varepsilon>0$. There is $f'$ in this subspace with
$\|f-f'\|\,\|h\|<\varepsilon/2$. By {prf:ref}`prop-cauchy-schwarz` we have
$|\langle\pi(g)f,h\rangle-\langle\pi(g)f',h\rangle|<\varepsilon/2$ for all $g\in G$. So the set
$\{g:|\langle\pi(g)f,h\rangle|\geq\varepsilon\}$ is contained in the finite set $\{g:|\langle\pi(g)f',h\rangle|\geq\varepsilon/2\}$. The
argument for the second subspace is the same.
:::

:::{prf:proposition} Mixing and the coefficients of the Koopman representation
:label: prop-mixing-by-koopman-coefficients

Let a group $G$ act on a probability space $(X,\mathcal{A},\mu)$ by measurable maps such that the action preserves $\mu$, let $\pi$ be its
Koopman representation on the complex Hilbert space $L^2(\mu)$, and let $L^2_0(\mu)$ be the space of the $f\in L^2(\mu)$ with $\int
f\,d\mu=0$. The following are equivalent:

- (a) the action is mixing;
- (b) for all $f,h\in L^2(\mu)$ the function $g\mapsto\langle\pi(g)f,h\rangle-\int f\,d\mu\int\overline{h}\,d\mu$ on $G$ vanishes at
  infinity;
- (c) for all $f,h\in L^2_0(\mu)$ the function $g\mapsto\langle\pi(g)f,h\rangle$ vanishes at infinity;
- (d) for every $f\in L^2_0(\mu)$ the function $g\mapsto\langle\pi(g)f,f\rangle$ vanishes at infinity;
- (e) there is a set $E\subseteq L^2_0(\mu)$ whose linear combinations are dense in $L^2_0(\mu)$ such that $g\mapsto\langle\pi(g)f,h\rangle$
  vanishes at infinity for all $f,h\in E$.
:::

:::{prf:proof}
The operators $\pi(g)$ are unitary, and $\pi(g)c=c$ for every constant $c$ ({prf:ref}`prop-rules-for-the-koopman-representation`).

(b)$\Leftrightarrow$(c) Condition (c) is the special case of (b) for functions with integral $0$. Conversely, let $f,h\in L^2(\mu)$ have the
integrals $a$ and $b$. As $\pi(g)$ maps $L^2_0(\mu)$ to itself and fixes the constants, we have
$\langle\pi(g)f,h\rangle-a\overline{b}=\langle\pi(g)(f-a),h-b\rangle$, and $f-a$ and $h-b$ are in $L^2_0(\mu)$.

(c)$\Leftrightarrow$(d) Condition (d) is a special case of (c). For $f,h\in L^2_0(\mu)$ and $g\in G$ we have

$$
4\langle\pi(g)f,h\rangle=\sum_{m=0}^3i^m\big\langle\pi(g)(f+i^mh),f+i^mh\big\rangle,
$$

because the inner product is linear in the first and conjugate linear in the second argument. So (d) implies (c).

(c)$\Leftrightarrow$(e) Condition (c) implies (e) with $E=L^2_0(\mu)$. Let (e) hold. By {prf:ref}`lem-coefficients-that-vanish-at-infinity`
on the Hilbert space $L^2_0(\mu)$ the function $g\mapsto\langle\pi(g)f,h\rangle$ vanishes at infinity first for all $f\in E$ and $h\in
L^2_0(\mu)$, and then for all $f,h\in L^2_0(\mu)$.

(a)$\Leftrightarrow$(c) For $A\in\mathcal{A}$ let $u_A=1_A-\mu(A)$, which is a function in $L^2_0(\mu)$. For $A,B\in\mathcal{A}$ and $g\in
G$ we have, by the computation for (b) and by {prf:ref}`prop-rules-for-the-koopman-representation`(2) for $s=g^{-1}$,

$$
\langle\pi(g)u_A,u_B\rangle=\langle U_{g^{-1}}1_A,1_B\rangle-\mu(A)\mu(B)=\mu\big(s^{-1}(A)\cap B\big)-\mu(A)\mu(B).
$$

The map $g\mapsto g^{-1}$ is a bijection of $G$, which maps finite sets to finite sets. So the action is mixing if and only if
$g\mapsto\langle\pi(g)u_A,u_B\rangle$ vanishes at infinity for all $A,B\in\mathcal{A}$. This follows from (c). Conversely it implies (e),
and so (c), for the set $E$ of the functions $u_A$, because the linear combinations of these functions are dense in $L^2_0(\mu)$: the linear
combinations of the functions $1_A$ are dense in $L^2(\mu)$ by {prf:ref}`thm-density-simple-functions`(1), and the orthogonal projection
$f\mapsto f-\int f\,d\mu$ onto $L^2_0(\mu)$ is continuous ({prf:ref}`prop-orthogonal-projection`(1)) and maps $1_A$ to $u_A$.
:::

For real functions the equivalence of (a) and (b) is a case of {prf:ref}`thm-mixing-and-square-integrable-functions`. By (c) mixing is a
property of the unitary representation of $G$ on $L^2_0(\mu)$ alone. A unitary representation all of whose coefficients vanish at infinity
is called a mixing representation ({prf:ref}`def-mixing-representation`). For sequences the proposition says that $\pi(g_n)f$ tends weakly
to the constant $\int f\,d\mu$ whenever $(g_n)$ tends to infinity in $G$. Weak mixing has a similar description, in which one sequence is
enough.

:::{prf:proposition} Weak mixing and sequences of Koopman operators
:label: prop-weak-mixing-by-koopman-operators

Let a group $G$ act on a probability space $(X,\mathcal{A},\mu)$ by measurable maps such that the action preserves $\mu$, let $\pi$ be its
Koopman representation on $L^2(\mu)$, and let $L^2_0(\mu)$ be the space of the $f\in L^2(\mu)$ with $\int f\,d\mu=0$.

1. If there is a sequence $(g_n)$ in $G$ with $\langle\pi(g_n)f,h\rangle\to0$ for all $f,h\in L^2_0(\mu)$, then the action is weakly mixing.
1. If the action is weakly mixing and $L^2(\mu)$ is separable, for example if $X$ is a standard Borel space with its Borel sets, then there
   is a sequence as in (1).
1. If there is $A\in\mathcal{A}$ with $0<\mu(A)<1$, then every sequence as in (1) tends to infinity in $G$.
:::

:::{prf:proof}
For $A\in\mathcal{A}$ let $u_A=1_A-\mu(A)\in L^2_0(\mu)$. As $\pi(g)=U_{g^{-1}}$, {prf:ref}`prop-rules-for-the-koopman-representation` gives

$$
\langle\pi(s^{-1})u_A,u_B\rangle=\mu\big(s^{-1}(A)\cap B\big)-\mu(A)\mu(B)\qquad(A,B\in\mathcal{A},\ s\in G).
$$ (eq-moa-centred-indicators)

(1) Let $A_1,\dots,A_m\in\mathcal{A}$ and $\varepsilon>0$. For $s=g_n^{-1}$ with a sufficiently large $n$ the absolute values of the numbers
in {eq}`eq-moa-centred-indicators` are less than $\varepsilon$ for all $A,B\in\{A_1,\dots,A_m\}$. So the action is weakly mixing by
{prf:ref}`thm-characterisations-of-weak-mixing`, (b)$\Rightarrow$(a).

(2) If $X$ is a standard Borel space, then its $\sigma$-algebra is countably generated ({prf:ref}`prop-countably-generated`(3)), and
$L^2(\mu)$ is separable ({prf:ref}`prop-separability-lebesgue-spaces`(1)). Let $f_1,f_2,\dots$ be a sequence that is dense in $L^2_0(\mu)$,
and let $n\geq1$. The linear combinations of the functions $1_A$ are dense in $L^2(\mu)$ ({prf:ref}`thm-density-simple-functions`(1)), and
the orthogonal projection $f\mapsto f-\int f\,d\mu$ onto $L^2_0(\mu)$ is continuous ({prf:ref}`prop-orthogonal-projection`(1)) and maps
$1_A$ to $u_A$. So the linear combinations of the functions $u_A$ are dense in $L^2_0(\mu)$, and there are sets
$A_1,\dots,A_m\in\mathcal{A}$ and linear combinations $v_1,\dots,v_n$ of $u_{A_1},\dots,u_{A_m}$ such that $\|f_i-v_i\|_2$ is so small that

$$
|\langle\pi(g)f_i,f_j\rangle-\langle\pi(g)v_i,v_j\rangle|\leq\|f_i-v_i\|_2\|f_j\|_2+\|v_i\|_2\|f_j-v_j\|_2<\frac1{2n}
$$

for all $i,j\in\{1,\dots,n\}$ and $g\in G$. By {prf:ref}`thm-characterisations-of-weak-mixing`, (a)$\Rightarrow$(b), and by
{eq}`eq-moa-centred-indicators` there is $s\in G$ for which the numbers $\langle\pi(s^{-1})u_{A_a},u_{A_b}\rangle$ are so small that
$|\langle\pi(s^{-1})v_i,v_j\rangle|<1/(2n)$ for all $i,j\leq n$. We set $g_n=s^{-1}$. Then $|\langle\pi(g_n)f_i,f_j\rangle|<1/n$ for
$i,j\leq n$, and so $\langle\pi(g_n)f_i,f_j\rangle\to0$ for all $i$ and $j$. For arbitrary $f,h\in L^2_0(\mu)$ and $i,j\geq1$ we have

$$
\limsup_{n\to\infty}|\langle\pi(g_n)f,h\rangle|\leq\|f-f_i\|_2\|h\|_2+\|f_i\|_2\|h-f_j\|_2,
$$

and the right side is arbitrarily small for suitable $i$ and $j$.

(3) Suppose that $(g_n)$ does not tend to infinity. Then there is $g\in G$ with $g_n=g$ for infinitely many $n$. The function $u_A$ is not
$0$, and $\langle\pi(g_n)u_A,\pi(g)u_A\rangle=\|u_A\|_2^2$ for these $n$. So these numbers do not tend to $0$.
:::

The next statement is about the product of a mixing action with an action about which nothing is assumed. The functions on the product that
are invariant under an infinite subgroup do not depend on the first coordinate.

:::{prf:proposition} Products of a mixing action with an arbitrary action
:label: prop-mixing-and-products-with-arbitrary-actions

Let a group $G$ act on two probability spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$ by measurable maps such that the actions
preserve $\mu$ and $\nu$. Let the action on $X$ be mixing, and let $\pi$ be the Koopman representation of the action $g(x,y)=(gx,gy)$ of $G$
on $X\times Y$ with the measure $\mu\otimes\nu$.

1. Let $f\in L^2(\mu\otimes\nu)$ be a function with $\int f(x,y)\,d\mu(x)=0$ for almost every $y\in Y$. Then the function
   $g\mapsto\langle\pi(g)f,h\rangle$ on $G$ vanishes at infinity for every $h\in L^2(\mu\otimes\nu)$.
1. Let $H$ be an infinite subgroup of $G$. If $f\in L^2(\mu\otimes\nu)$ satisfies $\pi(g)f=f$ for every $g\in H$, then there is $w\in
   L^2(\nu)$ with $f(x,y)=w(y)$ for almost every $(x,y)$ and with $w(g^{-1}y)=w(y)$ for every $g\in H$ and almost every $y$. If a measurable
   set $E\subseteq X\times Y$ is almost invariant under $H$, then there is a set $B\in\mathcal{B}$ that is almost invariant under $H$ with
   $E=X\times B$ almost everywhere.
1. Let $H$ be an infinite subgroup of $G$. The action of $H$ on $X\times Y$ is ergodic for $\mu\otimes\nu$ if and only if the action of $H$
   on $Y$ is ergodic for $\nu$.
:::

:::{prf:proof}
The action on $X\times Y$ preserves $\mu\otimes\nu$ ({prf:ref}`prop-rules-for-product-measures`). For $f\in L^2(\mu\otimes\nu)$ let
$(Pf)(y)=\int f(x,y)\,d\mu(x)$. By {prf:ref}`thm-fubini` this integral exists for almost every $y$ and defines a measurable function up to
equality almost everywhere. By {prf:ref}`prop-cauchy-schwarz` we have $|(Pf)(y)|^2\leq\int|f(x,y)|^2\,d\mu(x)$ for almost every $y$, and so
$\|Pf\|_2\leq\|f\|_2$ by {prf:ref}`thm-tonelli`. Let $(Qf)(x,y)=f(x,y)-(Pf)(y)$. This defines a bounded linear operator $Q$ on
$L^2(\mu\otimes\nu)$, and $Qf=f$ if $Pf=0$.

(1) The measurable rectangles $A\times B$ with $A\in\mathcal{A}$ and $B\in\mathcal{B}$ form a semiring that generates the product
$\sigma$-algebra. By {prf:ref}`thm-approximation-by-generators` the finite disjoint unions of such rectangles approximate every measurable
set in measure, and so the linear combinations of the functions $1_{A\times B}$ are dense in $L^2(\mu\otimes\nu)$ by
{prf:ref}`thm-density-simple-functions`(3). Let $f_0=Q1_{A\times B}$, which is the function $(x,y)\mapsto(1_A(x)-\mu(A))1_B(y)$, and let
$h_0=1_{C\times D}$ with $C\in\mathcal{A}$ and $D\in\mathcal{B}$. If $\pi_X$ and $\pi_Y$ denote the Koopman representations of the actions
on $X$ and $Y$, then

$$
\langle\pi(g)f_0,h_0\rangle=\langle\pi_X(g)(1_A-\mu(A)),1_C\rangle\,\langle\pi_Y(g)1_B,1_D\rangle,
$$

and the absolute value of the second factor is at most $1$. The first factor vanishes at infinity by
{prf:ref}`prop-mixing-by-koopman-coefficients`(b). So $g\mapsto\langle\pi(g)f_0,h_0\rangle$ vanishes at infinity. By
{prf:ref}`lem-coefficients-that-vanish-at-infinity` the same holds for $f_0$ and every $h\in L^2(\mu\otimes\nu)$. By the lemma again, for a
given $h$ the functions $f$ for which $g\mapsto\langle\pi(g)f,h\rangle$ vanishes at infinity form a closed subspace. It contains the
functions $Q1_{A\times B}$, and hence $Qf$ for all $f\in L^2(\mu\otimes\nu)$, because $Q$ is linear and continuous. If $Pf=0$, then $f=Qf$
is one of these functions.

(2) Let $\pi(g)f=f$ for every $g\in H$, and let $w=Pf$. For $g\in H$ we have, for almost every $y$,

$$
w(y)=\int f(g^{-1}x,g^{-1}y)\,d\mu(x)=\int f(x,g^{-1}y)\,d\mu(x)=w(g^{-1}y),
$$

because the action on $X$ preserves $\mu$. So $Qf$, the function $(x,y)\mapsto f(x,y)-w(y)$, satisfies $\pi(g)(Qf)=Qf$ and
$\langle\pi(g)(Qf),Qf\rangle=\|Qf\|_2^2$ for every $g\in H$. As $P(Qf)=0$ and $H$ is infinite, (1) shows that $\|Qf\|_2^2<\varepsilon$ for
every $\varepsilon>0$. So $Qf=0$, which is the first claim.

Let $E$ be almost invariant under $H$, and let $f=1_E$. For $g\in H$ we have $\pi(g)1_E=U_{g^{-1}}1_E=1_E$ by
{prf:ref}`prop-rules-for-the-koopman-representation`(2), because $g^{-1}\in H$. Let $w$ be the function that belongs to $f$ as before. For
almost every $y$ we have $1_E(x,y)=w(y)$ for almost every $x$ ({prf:ref}`prop-null-sets-in-products`(1)), and so $w(y)\in\{0,1\}$ for almost
every $y$. For $B=\{y:w(y)=1\}$ we have $1_E(x,y)=1_B(y)$ for almost every $(x,y)$, and $B$ is almost invariant under $H$ because $w$ is
invariant under $H$ up to null sets.

(3) Let the action of $H$ on $Y$ be ergodic, and let $E\subseteq X\times Y$ be almost invariant under $H$. If $E$ is measurable only for the
completion of $\mu\otimes\nu$, we replace it by a measurable set that is equal to $E$ almost everywhere, which is also almost invariant.
Then $E=X\times B$ almost everywhere as in (2), and $\nu(B)\in\{0,1\}$. So $(\mu\otimes\nu)(E)=\nu(B)\in\{0,1\}$. Conversely, the projection
$X\times Y\to Y$ is measure-preserving and commutes with the actions, and so the ergodicity of the action on $X\times Y$ implies the one on
$Y$ by {prf:ref}`prop-factors-of-ergodic-actions`(1).
:::

Item (3) also follows from {prf:ref}`thm-characterisations-of-weak-mixing`, because $H$ acts on $X$ by a weakly mixing action
({prf:ref}`prop-mixing-of-infinite-subgroups`(3)). For standard probability spaces the first claim in (2) follows from
{prf:ref}`prop-compact-vectors-of-a-product`, because a function that is invariant under $H$ is a compact vector. The proof given here does
not need standard spaces. Item (1) does not hold for an action on $X$ that is weakly mixing but not mixing, because for a space $Y$ with one
point it says that the action on $X$ is mixing ({prf:ref}`prop-mixing-by-koopman-coefficients`(c)).

(sec-moa-rigid)=
## Rigid functions and mild mixing

:::{prf:definition} Rigid functions and mildly mixing actions
:label: def-mildly-mixing-action

Let a group $G$ act on a probability space $(X,\mathcal{A},\mu)$ by measurable maps such that the action preserves $\mu$, and let $\pi$ be
its Koopman representation. A function $f\in L^2(\mu)$ is *rigid* for the action if there is a sequence $(g_n)$ in $G$ that tends to
infinity such that $\|\pi(g_n)f-f\|_2\to0$. The action is *mildly mixing* for $\mu$ if every rigid function is equal almost everywhere to a
constant.
:::

A function $f\in L^2(\mu)$ is rigid if and only if for every $\delta>0$ there are infinitely many $g\in G$ with $\|\pi(g)f-f\|_2<\delta$.
This condition is necessary, because a sequence that tends to infinity has infinitely many different members. If it holds, then one can
choose pairwise different elements $g_n$ with $\|\pi(g_n)f-f\|_2<1/(n+1)$. If $G$ is finite, then there are no rigid functions, and every
action is mildly mixing. If $G$ is infinite, then the constant functions are rigid. Mild mixing passes to subgroups, because a sequence in a
subgroup that tends to infinity there tends to infinity in $G$. It passes to factors as well, because $f\circ\varphi$ is rigid if $\varphi$
is a factor map and $f$ is a rigid function of the factor.

:::{prf:proposition} Rigid functions and rigid sets
:label: prop-rigid-functions-and-rigid-sets

Let a group $G$ act on a probability space $(X,\mathcal{A},\mu)$ by measurable maps such that the action preserves $\mu$. The following are
equivalent:

- (a) the action is mildly mixing;
- (b) for every $A\in\mathcal{A}$ with $0<\mu(A)<1$ there is $\delta>0$ such that $\mu(g^{-1}(A)\mathbin{\triangle}A)\geq\delta$ for all but
  finitely many $g\in G$;
- (c) if $A\in\mathcal{A}$ and $\mu(g_n^{-1}(A)\mathbin{\triangle}A)\to0$ for some sequence $(g_n)$ in $G$ that tends to infinity, then
  $\mu(A)\in\{0,1\}$.
:::

:::{prf:proof}
Let $A\in\mathcal{A}$ and $g\in G$. By {prf:ref}`prop-rules-for-the-koopman-representation` we have $\|\pi(g)1_A-1_A\|_2=\|1_A-U_g1_A\|_2$,
because $U_g$ is the inverse of the unitary operator $\pi(g)$, and so

$$
\|\pi(g)1_A-1_A\|_2^2=\mu\big(g^{-1}(A)\mathbin{\triangle}A\big).
$$ (eq-moa-rigid-sets)

(a)$\Rightarrow$(c) By {eq}`eq-moa-rigid-sets` the function $1_A$ is rigid, and so it is constant almost everywhere.

(c)$\Rightarrow$(b) Suppose that (b) does not hold for the set $A$. Then for every $n$ there are infinitely many $g\in G$ with
$\mu(g^{-1}(A)\mathbin{\triangle}A)<1/(n+1)$. So we can choose pairwise different elements $g_n$ with
$\mu(g_n^{-1}(A)\mathbin{\triangle}A)<1/(n+1)$. The sequence $(g_n)$ tends to infinity, and (c) does not hold for $A$.

(b)$\Rightarrow$(a) Suppose that there is a rigid function that is not constant almost everywhere, and let $(g_n)$ be a sequence as in the
definition. The operators $\pi(g)$ commute with the maps that take a function to its real and its imaginary part. So these two parts are
also rigid along $(g_n)$, and one of them is not constant almost everywhere. We may therefore assume that the rigid function $f$ is real. As
it is not constant almost everywhere, there is a real number $r$ with $0<\mu(f\leq r)<1$, and then there is $s>r$ with $\mu(f\geq s)>0$. The
sets $\{f=t\}$ for $r<t<s$ are disjoint, and so only countably many of them have positive measure. We choose $t$ with $r<t<s$ and
$\mu(f=t)=0$, and let $A=\{f>t\}$. Then $0<\mu(A)<1$. Let $f_n=\pi(g_n)f$, so that $\pi(g_n)1_A$ is the indicator function of $\{f_n>t\}$.
Let $\eta>0$. If a point $x$ lies in exactly one of the sets $\{f_n>t\}$ and $\{f>t\}$, then $|f(x)-t|<\eta$ or $|f_n(x)-f(x)|\geq\eta$. By
{eq}`eq-moa-rigid-sets` and by {prf:ref}`prop-markov-inequality`(1) for $|f_n-f|^2$ we get

$$
\mu\big(g_n^{-1}(A)\mathbin{\triangle}A\big)=\|\pi(g_n)1_A-1_A\|_2^2\leq\mu(|f-t|<\eta)+\frac{\|f_n-f\|_2^2}{\eta^2}.
$$

So the upper limit of the numbers on the left is at most $\mu(|f-t|<\eta)$, and this tends to $\mu(f=t)=0$ as $\eta\to0$. Hence
$\mu(g_n^{-1}(A)\mathbin{\triangle}A)\to0$. As $(g_n)$ tends to infinity, this contradicts (b).
:::

:::{prf:proposition} Mixing actions have no rigid functions
:label: prop-mixing-actions-have-no-rigid-vectors

Let a group $G$ act on a probability space $(X,\mathcal{A},\mu)$ by measurable maps such that the action preserves $\mu$, and let $\pi$ be
its Koopman representation on $L^2(\mu)$.

1. Let the action be mixing, let $(g_n)$ be a sequence in $G$ that tends to infinity, and let $f\in L^2(\mu)$. Then
   $\langle\pi(g_n)f,h\rangle\to\int f\,d\mu\int\overline{h}\,d\mu$ for every $h\in L^2(\mu)$. If a subsequence of $(\pi(g_n)f)$ converges
   in the norm of $L^2(\mu)$, then $f$ is equal almost everywhere to a constant. In particular every rigid function is constant almost
   everywhere, and so the action is mildly mixing.
1. If the action is mildly mixing and $G$ is infinite, then the action is weakly mixing.
1. Let $X$ be a standard Borel space with its Borel sets, and suppose that there is $A\in\mathcal{A}$ with $0<\mu(A)<1$. If the action is
   mildly mixing, then the homomorphism from $G$ to $\operatorname{Aut}(X,\mu)$ that maps $g$ to the class of $x\mapsto gx$ has a finite
   kernel and a closed and discrete image.
:::

:::{prf:proof}
(1) The first claim follows from {prf:ref}`prop-mixing-by-koopman-coefficients`, (a)$\Rightarrow$(b), because a function on $G$ that
vanishes at infinity tends to $0$ along $(g_n)$. A subsequence of $(g_n)$ also tends to infinity, and so we may assume that $\pi(g_n)f\to u$
in norm. Let $a=\int f\,d\mu$. Then $\langle u,h\rangle=a\int\overline{h}\,d\mu=\langle a,h\rangle$ for every $h\in L^2(\mu)$, and so $u=a$
almost everywhere. As $\pi(g_n)$ is unitary and fixes the constants, $\|f-a\|_2=\|\pi(g_n)f-a\|_2\to0$, and $f=a$ almost everywhere. If $f$
is rigid, then this applies to a sequence $(g_n)$ with $\pi(g_n)f\to f$.

(2) Let $E$ be a finite-dimensional linear subspace of $L^2(\mu)$ with $U_g(E)\subseteq E$ for every $g\in G$. By
{prf:ref}`thm-weak-mixing-and-finite-dimensional-subspaces` it is enough to show that every $f\in E$ is rigid, because then it is constant.
We have $\pi(g)(E)\subseteq E$, because $\pi(g)=U_{g^{-1}}$. Let $e_1,\dots,e_d$ be an orthonormal basis of $E$, and let $(a_n)$ be a
sequence of pairwise different elements of $G$. The matrices $(\langle\pi(a_n)e_j,e_i\rangle)_{i,j}$ have entries of absolute value at most
$1$ ({prf:ref}`prop-cauchy-schwarz`). A closed and bounded subset of the space of complex $d\times d$ matrices, which is a real vector space
of dimension $2d^2$, is compact, and so it is sequentially compact ({prf:ref}`thm-heine-borel`(3) and {prf:ref}`thm-compact-metric-spaces`).
After passing to a subsequence of $(a_n)$ the matrices converge. So for every $j\geq1$ there is an index $p_j$ such that

$$
\|\pi(a_n)f-\pi(a_{p_j})f\|_2\leq\frac{\|f\|_2}{j}\qquad\text{for all }n\geq p_j\text{ and }f\in E.
$$

The elements $a_{p_j}^{-1}a_n$ with $n\geq p_j$ are pairwise different. So we can choose $n_1,n_2,\dots$ one after another such that
$n_j\geq p_j$ and the elements $g_j=a_{p_j}^{-1}a_{n_j}$ are pairwise different. For $f\in E$ we have

$$
\|\pi(g_j)f-f\|_2=\big\|\pi(a_{p_j})^{-1}\big(\pi(a_{n_j})f-\pi(a_{p_j})f\big)\big\|_2\leq\frac{\|f\|_2}{j}.
$$

The sequence $(g_j)$ tends to infinity, and so $f$ is rigid.

(3) Let $\theta_g\in\operatorname{Aut}(X,\mu)$ be the class of $x\mapsto gx$, so that $\theta_g^{-1}(A)$ is the class of $g^{-1}(A)$, and
let $\delta>0$ be as in {prf:ref}`prop-rigid-functions-and-rigid-sets`(b) for the set $A$. The set

$$
V=\big\{\theta\in\operatorname{Aut}(X,\mu):\mu(\theta^{-1}(A)\mathbin{\triangle}A)<\delta\big\}
$$

is an open neighbourhood of the identity, because $\theta\mapsto\theta^{-1}(A)$ is a continuous map to $\mathrm{MALG}_\mu$
({prf:ref}`lem-iterates-of-automorphisms-and-sets`(1)). Only finitely many $g\in G$ satisfy $\theta_g\in V$. In particular the kernel of
$g\mapsto\theta_g$ is finite. The image $\Lambda$ of this homomorphism is a subgroup, and $\Lambda\cap V$ is finite. As
$\operatorname{Aut}(X,\mu)$ is metrizable ({prf:ref}`thm-automorphism-group-is-polish`(1)), there is an open neighbourhood $W$ of the
identity with $\Lambda\cap W=\{\mathrm{id}\}$. For $\lambda\in\Lambda$ the set $\lambda W$ is an open neighbourhood of $\lambda$ with
$\Lambda\cap\lambda W=\{\lambda\}$. So $\Lambda$ is discrete. Let $\theta$ be in the closure of $\Lambda$, and let $(\lambda_n)$ be a
sequence in $\Lambda$ with $\lambda_n\to\theta$. As $\operatorname{Aut}(X,\mu)$ is a topological group
({prf:ref}`thm-automorphism-group-is-polish`(2)), $\lambda_n^{-1}\lambda_{n+1}\to\mathrm{id}$, and so
$\lambda_n^{-1}\lambda_{n+1}\in\Lambda\cap W=\{\mathrm{id}\}$ for all large $n$. Hence the sequence is constant from some index on, and
$\theta\in\Lambda$. So $\Lambda$ is closed.
:::

So an action of an infinite group that is mixing is mildly mixing, an action that is mildly mixing is weakly mixing, and an action that is
weakly mixing is ergodic ({prf:ref}`thm-weak-mixing-implies-ergodicity`). {prf:ref}`ex-mixing-of-group-actions`(2) has weakly mixing actions
that are not mildly mixing. For the powers of a mixing automorphism, (3) is contained in
{prf:ref}`ex-automorphism-groups-of-probability-spaces`(4).

(sec-moa-space)=
## Mixing in the space of actions

Let $\Gamma$ be a countable group, and let $(X,\mu)$ be a standard probability space. The elements of the Polish space
$\operatorname{Act}_\Gamma(X,\mu)$ are the homomorphisms $\alpha\colon\Gamma\to\operatorname{Aut}(X,\mu)$, and $\operatorname{Aut}(X,\mu)$
acts on it by $(S\cdot\alpha)(\gamma)=S\alpha(\gamma)S^{-1}$ ({prf:ref}`prop-space-of-actions-of-a-countable-group`). By item (1) of that
proposition there is an action of $\Gamma$ on $X$ by Borel maps such that $x\mapsto\gamma x$ represents $\alpha(\gamma)$ for every $\gamma$.
We say that $\alpha$ is mixing of order $k$, weakly mixing, or mildly mixing if this action is. This does not depend on the choice of the
action, because $\gamma^{-1}(A)$ represents $\alpha(\gamma)^{-1}(A)$ and $\pi(\gamma)f=f\circ\alpha(\gamma)^{-1}$ almost everywhere, and the
three properties can be expressed by the measures of intersections of sets $\gamma^{-1}(A)$ and by the elements $\pi(\gamma)f$ of $L^2(\mu)$
({prf:ref}`def-mixing-of-higher-order-for-actions`, {prf:ref}`thm-characterisations-of-weak-mixing`, and
{prf:ref}`def-mildly-mixing-action`).

:::{prf:lemma} Correlations as continuous functions of the action
:label: lem-correlations-in-the-space-of-actions

Let $\Gamma$ be a countable group, let $(X,\mu)$ be a standard probability space, and let $k\in\mathbb{N}$.

1. For all $\gamma_0,\dots,\gamma_k\in\Gamma$ the function

   $$
     (\alpha,A_0,\dots,A_k)\mapsto\mu\Big(\bigcap_{i=0}^k\alpha(\gamma_i)^{-1}(A_i)\Big)
   $$

   is continuous on $\operatorname{Act}_\Gamma(X,\mu)\times\mathrm{MALG}_\mu^{k+1}$.
1. For every $\gamma\in\Gamma$ the map $\operatorname{Act}_\Gamma(X,\mu)\times L^2(\mu)\to L^2(\mu)$, $(\alpha,f)\mapsto
   f\circ\alpha(\gamma)^{-1}$, is continuous.
1. For $S\in\operatorname{Aut}(X,\mu)$, $\alpha\in\operatorname{Act}_\Gamma(X,\mu)$, $\gamma_0,\dots,\gamma_k\in\Gamma$, and
   $A_0,\dots,A_k\in\mathrm{MALG}_\mu$ we have

   $$
     \mu\Big(\bigcap_{i=0}^k(S\cdot\alpha)(\gamma_i)^{-1}(S(A_i))\Big)=\mu\Big(\bigcap_{i=0}^k\alpha(\gamma_i)^{-1}(A_i)\Big).
   $$
:::

:::{prf:proof}
The map $\alpha\mapsto\alpha(\gamma)$ is continuous on $\operatorname{Act}_\Gamma(X,\mu)$, because this space has the topology of a subspace
of the product $\operatorname{Aut}(X,\mu)^\Gamma$.

(1) By {prf:ref}`lem-iterates-of-automorphisms-and-sets`(1) for the exponent $-1$ the maps
$(\alpha,A_0,\dots,A_k)\mapsto\alpha(\gamma_i)^{-1}(A_i)$ to $\mathrm{MALG}_\mu$ are continuous. The intersection and the measure are
continuous on $\mathrm{MALG}_\mu$ by {prf:ref}`prop-properties-of-the-measure-algebra`(1).

(2) This follows from {prf:ref}`prop-weak-topology-on-automorphisms`(3).

(3) As $(S\cdot\alpha)(\gamma_i)^{-1}=S\alpha(\gamma_i)^{-1}S^{-1}$, this automorphism takes $S(A_i)$ to $S(\alpha(\gamma_i)^{-1}(A_i))$.
The map $A\mapsto S(A)$ on $\mathrm{MALG}_\mu$ respects intersections and preserves the measure.
:::

:::{prf:proposition} Mixing actions form Borel sets
:label: prop-mixing-classes-are-borel

Let $\Gamma$ be a countable group, let $(X,\mu)$ be a standard probability space, and let $\mathcal{D}$ be a countable dense subset of
$\mathrm{MALG}_\mu$. Let $k\in\mathbb{N}$. An element $\alpha$ of $\operatorname{Act}_\Gamma(X,\mu)$ is called weakly mixing, mixing of
order $k$, or mixing of every order if the action of $\Gamma$ on $X$ that belongs to it by
{prf:ref}`prop-space-of-actions-of-a-countable-group`(1) has this property.

1. An element $\alpha\in\operatorname{Act}_\Gamma(X,\mu)$ is weakly mixing if and only if for every finite set $F\subseteq\mathcal{D}$ and
   every integer $l\geq1$ there is $\gamma\in\Gamma$ with

   $$
     \big|\mu\big(A\cap\alpha(\gamma)^{-1}(B)\big)-\mu(A)\mu(B)\big|<\frac1l\qquad\text{for all }A,B\in F.
   $$

   The weakly mixing actions form a $G_\delta$ subset of $\operatorname{Act}_\Gamma(X,\mu)$.
1. An element $\alpha\in\operatorname{Act}_\Gamma(X,\mu)$ is mixing of order $k$ if and only if for all $D_0,\dots,D_k\in\mathcal{D}$ and
   every integer $l\geq1$ there is a finite set $K\subseteq\Gamma$ with

   $$
     \Big|\mu\Big(\bigcap_{i=0}^k\alpha(\gamma_i)^{-1}(D_i)\Big)-\prod_{i=0}^k\mu(D_i)\Big|\leq\frac1l
   $$

   for all $K$-spread tuples $(\gamma_0,\dots,\gamma_k)\in\Gamma^{k+1}$. The actions that are mixing of order $k$ form an $F_{\sigma\delta}$
   subset of $\operatorname{Act}_\Gamma(X,\mu)$, and so do the actions that are mixing of every order.
1. Let $M$ be one of the three sets in (1) and (2), or the set of the free actions in one of them. Then $M$ is a Borel set in
   $\operatorname{Act}_\Gamma(X,\mu)$, and it is invariant under $\operatorname{Aut}(X,\mu)$. The pairs of elements $\alpha$ and $\beta$ of
   $M$ that are isomorphic modulo null sets form an analytic subset of $M\times M$, that is, an analytic set in
   $\operatorname{Act}_\Gamma(X,\mu)^2$.
:::

:::{prf:proof}
In the whole proof $\Gamma$ acts on $X$ by Borel maps such that $x\mapsto\gamma x$ represents $\alpha(\gamma)$, and measurable sets are
identified with their classes in $\mathrm{MALG}_\mu$. There are only countably many finite subsets of $\mathcal{D}$ and of $\Gamma$. A
countable dense set $\mathcal{D}$ exists by {prf:ref}`prop-properties-of-the-measure-algebra`(1), and so (1) and (2) give the claims on the
classes for every standard probability space.

(1) If $\alpha$ is weakly mixing, then the condition holds by {prf:ref}`thm-characterisations-of-weak-mixing`, (a)$\Rightarrow$(b).
Conversely, let the condition hold, and let $A_1,\dots,A_n$ be measurable sets and $\varepsilon>0$. Choose $D_1,\dots,D_n\in\mathcal{D}$
with $\mu(A_i\mathbin{\triangle}D_i)<\varepsilon/8$, an integer $l\geq2/\varepsilon$, and an element $\gamma$ as in the condition for
$F=\{D_1,\dots,D_n\}$ and $l$. By {prf:ref}`lem-correlations-and-distances-of-sets` for the identity map and the map $x\mapsto\gamma x$ the
number $\mu(A_i\cap\gamma^{-1}(A_j))-\mu(A_i)\mu(A_j)$ differs by less than $\varepsilon/2$ from the one for $D_i$ and $D_j$. So its
absolute value is less than $\varepsilon$, and $\alpha$ is weakly mixing by {prf:ref}`thm-characterisations-of-weak-mixing`,
(b)$\Rightarrow$(a).

For given $F$, $l$, and $\gamma$ the $\alpha$ that satisfy the inequalities form an open set by
{prf:ref}`lem-correlations-in-the-space-of-actions`(1). The union over all $\gamma\in\Gamma$ is open, and the intersection of these unions
over the countably many pairs $(F,l)$ is a $G_\delta$ set.

(2) The condition says that for all $D_0,\dots,D_k\in\mathcal{D}$ the numbers $\mu(\bigcap_i\gamma_i^{-1}(D_i))$ have the limit
$\prod_i\mu(D_i)$ along the filter of spread tuples. As $\mathcal{D}$ is dense in $\mathrm{MALG}_\mu$, it is equivalent to mixing of order
$k$ by {prf:ref}`prop-mixing-on-a-generating-algebra`, (a)$\Leftrightarrow$(c).

For given $D_0,\dots,D_k$, $l$, and $K$ the $\alpha$ that satisfy the inequalities for all $K$-spread tuples form a closed set, because it
is an intersection of sets that are closed by {prf:ref}`lem-correlations-in-the-space-of-actions`(1). The union over the countably many
finite sets $K\subseteq\Gamma$ is an $F_\sigma$ set, and the intersection of these unions over the countably many tuples $(D_0,\dots,D_k,l)$
is an $F_{\sigma\delta}$ set. The set of the actions that are mixing of every order is the intersection of these sets over $k\in\mathbb{N}$,
and so it is an $F_{\sigma\delta}$ set as well.

(3) The free actions form a $G_\delta$ set by {prf:ref}`prop-free-and-ergodic-actions-g-delta`(2). So all sets $M$ are Borel sets. Let
$S\in\operatorname{Aut}(X,\mu)$. For the free actions the invariance follows from the fact that the fixed points of $S\alpha(\gamma)S^{-1}$
are, up to a null set, the images under $S$ of the fixed points of $\alpha(\gamma)$. As $S$ gives a bijection of $\mathrm{MALG}_\mu$ that
preserves the measure, {prf:ref}`lem-correlations-in-the-space-of-actions`(3) shows that the condition of
{prf:ref}`def-mixing-of-higher-order-for-actions` holds for $S\cdot\alpha$ and the sets $S(A_i)$ if and only if it holds for $\alpha$ and
the sets $A_i$, with the same $K$. So the actions that are mixing of order $k$ form an invariant set. In the same way the condition (b) of
{prf:ref}`thm-characterisations-of-weak-mixing` shows that the weakly mixing actions form an invariant set. The set of all pairs of
isomorphic actions is analytic in $\operatorname{Act}_\Gamma(X,\mu)^2$ by {prf:ref}`prop-conjugacy-is-analytic`(1), and $M\times M$ is a
Borel set. So their intersection is analytic by {prf:ref}`prop-analytic-closure`.
:::

For $\Gamma=\mathbb{Z}$ the map $\alpha\mapsto\alpha(1)$ is a homeomorphism from $\operatorname{Act}_{\mathbb{Z}}(X,\mu)$ to
$\operatorname{Aut}(X,\mu)$, because $\alpha(n)=\alpha(1)^n$ depends continuously on $\alpha(1)$. By
{prf:ref}`prop-higher-order-mixing-and-the-integers` an automorphism is mixing of order $k$ if and only if the action by its powers is. The
same holds for weak mixing, because a set that is almost invariant under $T\times T$ is almost invariant under all powers of $T\times T$
({prf:ref}`prop-criteria-for-ergodic-actions`(2)). So the statements in (1) and (2) on the classes contain those of
{prf:ref}`prop-mixing-automorphisms-form-a-borel-set` on single automorphisms. The isomorphism of two actions in (3) is the relation of the
orbits of $\operatorname{Aut}(X,\mu)$ on $M$ ({prf:ref}`prop-space-of-actions-of-a-countable-group`(3)). The definition of mild mixing
quantifies over all functions in $L^2(\mu)$, and it gives a coanalytic set.

:::{prf:proposition} Mildly mixing actions form a coanalytic set
:label: prop-mildly-mixing-actions-are-coanalytic

Let $\Gamma$ be a countable group, and let $(X,\mu)$ be a standard probability space. The elements $\alpha$ of
$\operatorname{Act}_\Gamma(X,\mu)$ for which the action of $\Gamma$ on $X$ that belongs to $\alpha$ by
{prf:ref}`prop-space-of-actions-of-a-countable-group`(1) is mildly mixing form a coanalytic subset of $\operatorname{Act}_\Gamma(X,\mu)$,
which is invariant under $\operatorname{Aut}(X,\mu)$.
:::

:::{prf:proof}
Let $L^2_0(\mu)$ be the space of the $f\in L^2(\mu)$ with $\int f\,d\mu=0$. It is a closed subspace of $L^2(\mu)$, and it is a Polish space,
because $L^2(\mu)$ is separable ({prf:ref}`prop-countably-generated`(3) and {prf:ref}`prop-separability-lebesgue-spaces`(1)). With the
discrete topology on $\Gamma$ the product $\Gamma^{\mathbb{N}}$ is Polish as well ({prf:ref}`prop-polish-operations`). Let $R$ be the set of
the triples $(\alpha,f,(\gamma_n))$ in $\operatorname{Act}_\Gamma(X,\mu)\times L^2_0(\mu)\times\Gamma^{\mathbb{N}}$ such that $f\neq0$, the
sequence $(\gamma_n)$ tends to infinity, and $\|f\circ\alpha(\gamma_n)^{-1}-f\|_2\to0$.

The set $R$ is a Borel set. The condition $f\neq0$ defines an open set. The sequence $(\gamma_n)$ tends to infinity if and only if for every
$\gamma\in\Gamma$ there is $m$ with $\gamma_n\neq\gamma$ for all $n\geq m$, and the condition $\gamma_n\neq\gamma$ defines an open and
closed set. For given $n$ the function $(\alpha,f,(\gamma_n))\mapsto\|f\circ\alpha(\gamma_n)^{-1}-f\|_2$ is continuous, because the sets on
which $\gamma_n$ has a given value are open, and on them it is continuous by {prf:ref}`lem-correlations-in-the-space-of-actions`(2). So the
last condition also defines a Borel set.

If $\alpha$ is not mildly mixing, then there is a rigid function $f$ that is not constant almost everywhere. As $\pi(\gamma)$ fixes the
constants, the function $f-\int f\,d\mu$ is rigid, and it is a nonzero element of $L^2_0(\mu)$. Conversely, a nonzero element of
$L^2_0(\mu)$ is not constant almost everywhere. So the set of the $\alpha$ that are not mildly mixing is the projection of $R$ to
$\operatorname{Act}_\Gamma(X,\mu)$, and it is analytic by {prf:ref}`prop-analytic-projections`.

Let $S\in\operatorname{Aut}(X,\mu)$. For $f\in L^2(\mu)$ let $f'=f\circ S^{-1}$. Then
$f'\circ(S\cdot\alpha)(\gamma)^{-1}-f'=(f\circ\alpha(\gamma)^{-1}-f)\circ S^{-1}$, and the map $f\mapsto f\circ S^{-1}$ is isometric and
bijective on $L^2(\mu)$ ({prf:ref}`prop-weak-topology-on-automorphisms`(1)). So $f$ is rigid for $\alpha$ if and only if $f'$ is rigid for
$S\cdot\alpha$, and the set of the mildly mixing actions is invariant.
:::

(sec-moa-examples)=
## Examples

:::{prf:example} Bernoulli actions, actions through a quotient, and Ledrappier's example
:label: ex-mixing-of-group-actions

Let $\nu$ be a probability measure on a measurable space $A$.

1. For every group $G$ the Bernoulli action of $G$ on $A^G$ is mixing of every order for $\nu^G$, and so is its restriction to every
   subgroup $H$ of $G$. If $H$ is infinite, then $H$ acts on $A^G$ by a weakly mixing action, and every function in $L^2(\nu^G)$ that is
   rigid for $H$ is constant almost everywhere.
1. Let $N$ be an infinite normal subgroup of infinite index in a group $G$, let $G/N$ act on $A^{G/N}$ by the Bernoulli action, and let $G$
   act on $A^{G/N}$ through $G/N$. This action is weakly mixing for $\nu^{G/N}$, and every function in $L^2(\nu^{G/N})$ is rigid for it. So
   it is not mildly mixing, and in particular not mixing, if $\nu$ has a value other than $0$ and $1$. For example, let
   $(a,b)\in\mathbb{Z}^2$ act on $A^{\mathbb{Z}}$ as the element $a$ of $\mathbb{Z}$ does in the Bernoulli action.
1. The action of $\mathbb{Z}^2$ in Ledrappier's example ({prf:ref}`thm-ledrappier-example`) is mixing, but it is not mixing of any order
   $k\geq2$. The same is true of its product with every mixing action of $\mathbb{Z}^2$ on a probability space.
:::

:::{prf:proof}
(1) For $i,j\in G$ the set $\{g\in G:gi=j\}$ has one element. So the Bernoulli action is mixing of every order by
{prf:ref}`thm-reindexing-actions-are-mixing-of-every-order`. The other claims follow from {prf:ref}`prop-mixing-of-infinite-subgroups`(1)
and (3) and from {prf:ref}`prop-mixing-actions-have-no-rigid-vectors`(1).

(2) The Bernoulli action of the infinite group $G/N$ is weakly mixing ({prf:ref}`ex-weakly-mixing-actions`(1)). The ergodicity of an action
on $A^{G/N}\times A^{G/N}$ depends only on the set of the maps by which the group acts, and this set is the same for $G$ and for $G/N$. So
the action of $G$ is weakly mixing. Let $(g_n)$ be a sequence of pairwise different elements of $N$. It tends to infinity in $G$, and
$\pi(g_n)f=f$ for every $n$ and every $f\in L^2(\nu^{G/N})$. So every $f$ is rigid. If $0<\nu(B)<1$ for some measurable set $B\subseteq A$,
then the indicator function of the set of the $x$ with $x_N\in B$ is not constant almost everywhere, because this set has measure $\nu(B)$
({prf:ref}`prop-rules-for-infinite-products`(1)). So the action is not mildly mixing, and it is not mixing by
{prf:ref}`prop-mixing-actions-have-no-rigid-vectors`(1). In the example $N=\{0\}\times\mathbb{Z}$.

(3) The action is mixing by {prf:ref}`thm-ledrappier-example-is-mixing`. It is not mixing of order $2$ by {prf:ref}`thm-ledrappier-example`,
and so it is not mixing of any order $k\geq2$ by {prf:ref}`thm-lower-orders-of-mixing-for-actions`. The claim on the product follows from
{prf:ref}`prop-mixing-of-factors-and-products`(1) and, for the order $1$, from {prf:ref}`prop-order-one-for-actions`.
:::

% history

The history of mixing, and of mixing of higher order for single maps, is given on [](#sec-mixing). The question whether mixing implies
mixing of every order goes back to Rokhlin, for the actions of $\mathbb{Z}$, and Ledrappier's example gives the negative answer for
$\mathbb{Z}^2$, as Bergelson and Zelada report. They define the higher orders of mixing for the actions of countable abelian groups, by
sequences of elements whose differences tend to infinity as in {prf:ref}`prop-mixing-on-a-generating-algebra`(f). They count the sets, so
that their $(k+1)$-mixing is mixing of order $k$ here (p. 2 of {cite}`BergelsonZelada2024`). For all countable amenable groups Rudolph and
Weiss showed in 2000 that the actions of completely positive entropy are mixing of all orders (p. 1119 of {cite}`RudolphWeiss2000`). For
this purpose they say when a finite set is $K$-spread and when a sequence of finite sets spreads (p. 1121 of {cite}`RudolphWeiss2000`). The
tuples of {prf:ref}`def-spread-tuples` are the same notion with an order of the elements.

Mild mixing was introduced by Furstenberg and Weiss in 1978 {cite:p}`FurstenbergWeiss1978`, who characterised it by products with ergodic
transformations that preserve an infinite measure. Schmidt and Walters generalised it in 1982 to the nonsingular actions of locally compact
groups {cite:p}`SchmidtWalters1982`. This is reported in the article of Hawkins and Silva (p. 99 of {cite}`HawkinsSilva1998`); we have not
seen the two older papers. Hawkins and Silva define mild mixing by the condition on sets of
{prf:ref}`prop-rigid-functions-and-rigid-sets`(b), for properly ergodic actions, that is, for ergodic actions whose measure is not
concentrated on an orbit, and they also call it the absence of rigid factors. They state the theorem of Schmidt and Walters that such an
action is mildly mixing if and only if its product with every properly ergodic nonsingular action is ergodic (p. 100 of
{cite}`HawkinsSilva1998`). This theorem is not used here.

The monograph of Kechris of 2010 treats the classes of the ergodic, the weakly mixing, the mildly mixing, and the mixing transformations by
means of the unitary operators on the space $L^2_0(\mu)$, and it says that all inclusions between them are proper (p. 10 of
{cite}`Kechris2010`). It defines the same classes for the actions of countable infinite groups (p. 62 of {cite}`Kechris2010`) and for their
unitary representations, where the mixing ones are those whose coefficients vanish at infinity (pp. 79 and 217 of {cite}`Kechris2010`). For
an atomless space it proves that the weakly mixing actions form a $G_\delta$ set (Proposition 12.1, p. 84 of {cite}`Kechris2010`). It also
contains the statements that the mixing actions form a Borel set and the mildly mixing actions a coanalytic set, and that the latter is not
a Borel set if the group has an element of infinite order (p. 74 of {cite}`Kechris2010`). For unitary representations the class of the
mixing ones is $\boldsymbol{\Pi}^0_3$ (p. 218 of {cite}`Kechris2010`).

A preprint of Lupini on the conjugacy of mixing actions, which has not been refereed, uses several facts of this page for countable groups.
It uses that an action is weakly mixing if, along some sequence, its Koopman operators converge weakly to $0$ on the functions with integral
$0$ (Section 3, p. 10 of {cite}`LupiniMixingActions2026`), and that a mixing action has no nonconstant rigid functions (Section 6, p. 15 of
{cite}`LupiniMixingActions2026`). It determines the sets that are invariant under an infinite normal subgroup in the product of a Bernoulli
action with an arbitrary action of the quotient group (Section 6, p. 16 of {cite}`LupiniMixingActions2026`), and it states that the actions
that are mixing of a given order, or of every order, form Borel sets (Section 7, p. 19 of {cite}`LupiniMixingActions2026`). The argument of
{prf:ref}`prop-correlations-along-arbitrary-sequences` is a step in one of its proofs (Section 10, p. 27 of
{cite}`LupiniMixingActions2026`), and it notes that the mildly mixing actions form a coanalytic set (Section 10, p. 28 of
{cite}`LupiniMixingActions2026`). Its order of mixing is the number of sets, and so it is larger by $1$ than the order here.

% formalisation-note

The formalisation links on this page point to Tau Ceti. Mathlib has no definition of mixing. The file
`TauCeti/Dynamics/Ergodic/Action/Mixing/Order.lean` has mixing of order $k$ for the actions of topological groups, the filter that belongs
to the spread tuples, the criterion with a generating ring of sets, and the factors. The files `Mixing.lean` and `Mixing/L2.lean` in the
directory `TauCeti/Dynamics/Ergodic/Action` have, for order $1$ and for mixing along a filter, the products of two actions, a change of the
acting group, the implication to weak mixing, and the condition with real square integrable functions. The estimate of
{prf:ref}`lem-correlations-and-distances-of-sets` is there in two parts, for the intersections in
`TauCeti/MeasureTheory/OuterMeasure/SymmDiff.lean` and for the products in `TauCeti/Analysis/Normed/Ring/ProdSubProd.lean`. Bernoulli
actions of groups and Ledrappier's example are in `TauCeti/Probability/Ergodic/Bernoulli/Mixing/Order.lean` and in
`TauCeti/Examples/Dynamics/Ergodic/Mixing/Ledrappier.lean` (all by the Tau Ceti contributors). The criterion with sequences, infinite
products for the higher orders, subgroups of finite index, the limits along sequences that do not spread, the products with arbitrary
actions, rigid functions and mild mixing, and everything about the space of actions are not in these files.
