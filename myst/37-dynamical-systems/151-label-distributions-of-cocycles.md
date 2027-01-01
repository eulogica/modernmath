(sec-label-distributions-of-cocycles)=
# Label distributions of cocycles

A cocycle attaches to every move of a point under a group action a label in a second group, and the label distributions of the cocycle say
how likely each label is when the point is chosen at random. This page is about cocycles for which these distributions become nearly
invariant under translations when the moving element of the group tends to infinity, and about cocycles for which every label occurs between
points of every set of positive measure. For example, let the integers act by the shift on the two-sided sequences of tosses of a fair coin,
and let the label of a move by $n$ steps be the number of heads among the $n$ tosses that are passed. This number has a binomial
distribution, which for large $n$ nearly agrees with its translate by $1$. If the labels act on a second probability space $Y$ and this
action is ergodic, then the skew product with the fibre $Y$ is mixing, even if the action on $Y$ is not.

This page contains, as its main results, the theorem that every free action of a countably infinite amenable group on a standard Borel space
that preserves a probability measure has, for every countable amenable group $\Gamma$, a cocycle with values in $\Gamma$ for which the label
distributions are asymptotically invariant and all labels occur ({prf:ref}`thm-cocycle-with-all-directions-estimate`); the theorem that, for
amenable groups, a certain mixing base, and the generic cocycle, every isomorphism between skew products with ergodic actions on the fibres
carries the base to the base ({prf:ref}`thm-recovery-of-the-base-of-a-skew-product`), after which the action on the fibre can be recovered
up to an automorphism of the group of labels if it is faithful and has a closed image ({prf:ref}`prop-recovery-of-the-fibre-group` and
{prf:ref}`cor-skew-products-determine-the-fibre-action`); and the theorem that for free actions of a countably infinite amenable group the
asymptotic invariance holds for the generic cocycle with values in a countable amenable group if the FC-centre is infinite and the action is
mixing, and fails for the generic cocycle with values in $\mathbb{Z}$ if the FC-centre is finite
({prf:ref}`thm-generic-label-estimate-and-fc-centre`).

It also contains the definitions of label distributions and of their asymptotic invariance ({prf:ref}`def-label-distribution`), with rules
for them ({prf:ref}`prop-rules-for-label-distributions`); the return property ({prf:ref}`def-return-property`), a criterion for it on a
dense family of sets ({prf:ref}`lem-returns-on-a-dense-family`), and returns by elements outside a given finite set
({prf:ref}`prop-returns-outside-finite-sets`); the invariance of both properties under passage to a cohomologous cocycle
({prf:ref}`prop-label-distributions-of-cohomologous-cocycles`); the equivalence of the return property with the ergodicity of the counting
extension ({prf:ref}`prop-return-property-and-the-counting-extension`); examples
({prf:ref}`ex-constant-cocycles-and-finite-groups-of-labels`, {prf:ref}`ex-number-of-heads`, and
{prf:ref}`ex-fc-centre-and-generic-cocycles`); finite approximations of hyperfinite actions
({prf:ref}`def-strictly-free-hyperfinite-action`, {prf:ref}`prop-strictly-free-part-of-an-action`, and
{prf:ref}`lem-enlarging-admissible-relations`) and the independent choice of labels on the classes of a finite relation
({prf:ref}`lem-independent-labels` and {prf:ref}`lem-coboundaries-with-almost-invariant-labels`); the return property of the generic cocycle
({prf:ref}`lem-generic-returns`) and the invariance of its label distributions along a subsequence ({prf:ref}`lem-generic-label-estimate`);
the consequences for twisted representations ({prf:ref}`prop-twisted-representations-and-label-distributions`) and for the mixing of skew
products ({prf:ref}`prop-mixing-of-skew-products-by-label-distributions`); the kernel of a cocycle with the return property
({prf:ref}`lem-infinite-kernel-classes`); and three tools, namely the matching of sets of equal measure along the orbits of an ergodic
action ({prf:ref}`lem-matching-along-orbits`), Borel colourings of graphs of bounded degree
({prf:ref}`lem-borel-colouring-of-bounded-degree-graphs`), and returns in two coordinates at once
({prf:ref}`lem-returns-for-twisted-squares`).

**Conventions.** The conventions are those of [](#sec-cocycles-and-skew-products). In particular $\mathbb{N}=\{0,1,2,\dots\}$, the letters
$G$ and $\Gamma$ stand for countable groups with the identity element $e$, a countable set may be finite, groups act from the left, and a
group acts on a probability space by *automorphisms* if it acts by measurable maps that preserve the measure. If $G$ acts on $X$, then
$g^{-1}A=\{x\in X:gx\in A\}$. Cocycles are as in {prf:ref}`def-cocycle-of-an-action`. Two cocycles $c$ and $c'$ are identified if, for every
$g$, $c(g,x)=c'(g,x)$ for almost every $x$, and every cocycle is identified with a strict one ({prf:ref}`prop-strict-cocycles`(2)). The set
$Z^1(G,X;\Gamma)$ of the cocycles has the topology of {prf:ref}`prop-space-of-cocycles`: the sets

$$
\{c'\in Z^1(G,X;\Gamma):\mu(\{x\in X:c'(g,x)\neq c(g,x)\})<\varepsilon\text{ for all }g\in G_0\}
$$

with finite $G_0\subseteq G$ and $\varepsilon>0$ form a basis of the neighbourhoods of $c$. If $X$ is a standard Borel space, the space
$Z^1(G,X;\Gamma)$ is Polish.

In $\ell^1(\Gamma)$ we use the convolution $(m*m')(h)=\sum_{k\in\Gamma}m(hk^{-1})m'(k)$, for which $\delta_h*\delta_k=\delta_{hk}$ and
$\|m*m'\|_1\leq\|m\|_1\|m'\|_1$. So $m*\delta_k$ is the translate $h\mapsto m(hk^{-1})$ of $m$ from the right. Functions and sequences on a
group *vanish at infinity* and *tend to infinity* in the sense of {prf:ref}`def-spread-tuples`: a function $\varphi$ on $G$ vanishes at
infinity if for every $\varepsilon>0$ there are only finitely many $g\in G$ with $|\varphi(g)|\geq\varepsilon$. A family $\mathcal{D}$ of
measurable subsets of a probability space $(X,\mu)$ is called *dense* if for every measurable set $A\subseteq X$ and every $\varepsilon>0$
there is $D\in\mathcal{D}$ with $\mu(A\mathbin{\triangle}D)<\varepsilon$. On a standard Borel space there is, for every probability measure
on the Borel sets, a countable algebra of Borel sets that is dense: a countable algebra that generates the Borel sets
({prf:ref}`prop-countably-generated`(3) and {prf:ref}`thm-approximation-by-generators`). The words meagre and comeagre are as in
{prf:ref}`def-baire-property`. A property holds for *the generic cocycle* if the cocycles with this property form a comeagre set. Hilbert
spaces are complex, and $L^2_0(\mu)$ is the space of the functions in $L^2(\mu)$ with the integral $0$. Mixing and weakly mixing actions are
as in {prf:ref}`def-mixing-action` and {prf:ref}`def-weakly-mixing-action`, for groups with the discrete topology.

(sec-label-distributions-and-returns)=
## Label distributions and returns

:::{prf:definition} Label distributions
:label: def-label-distribution

Let a countable group $G$ act on a probability space $(X,\mu)$ by automorphisms, and let $c$ be a cocycle with values in the countable group
$\Gamma$.

1. For $p\in\mathbb{C}[G]$ and measurable sets $A,B\subseteq X$ the *label distribution* of $c$ for $p$, $A$, and $B$ is the element
   $M_c(p;A,B)$ of $\ell^1(\Gamma)$ with

   $$
     M_c(p;A,B)(h)=\sum_{g\in G}p(g)\,\mu(\{x\in A:gx\in B,\ c(g,x)=h\})\qquad(h\in\Gamma),
   $$

   as in {prf:ref}`prop-matrix-coefficients-and-labels`. In particular

   $$
     M_c(\delta_g;A,B)(h)=\mu(\{x\in A:gx\in B,\ c(g,x)=h\}).
   $$
1. For $k\in\Gamma$ the number

   $$
     \|M_c(p;A,B)*(\delta_e-\delta_k)\|_1=\sum_{h\in\Gamma}|M_c(p;A,B)(h)-M_c(p;A,B)(hk^{-1})|
   $$

   is the *defect* of invariance of $M_c(p;A,B)$ under the right translation by $k$.
1. The cocycle $c$ has *asymptotically invariant label distributions* if for all measurable sets $A,B\subseteq X$ and every $k\in\Gamma$ the
   function

   $$
     g\longmapsto\|M_c(\delta_g;A,B)*(\delta_e-\delta_k)\|_1
   $$

   on $G$ vanishes at infinity, that is, if for every $\varepsilon>0$ it is at least $\varepsilon$ for only finitely many $g\in G$.
:::

The function $M_c(\delta_g;A,B)$ is not negative, and its sum is $\mu(A\cap g^{-1}B)$. For $A=B=X$ it is the law of the label $c(g,x)$ of a
random point $x$. If two cocycles are identified, then they have the same label distributions. If $G$ is finite, then every cocycle has
asymptotically invariant label distributions, because every function on $G$ vanishes at infinity.

:::{prf:proposition} Rules for label distributions
:label: prop-rules-for-label-distributions

Let a countable group $G$ act on a probability space $(X,\mu)$ by automorphisms, and let $c$ be a cocycle with values in a countable group
$\Gamma$.

1. Let $p\in\mathbb{C}[G]$ and $k\in\Gamma$, and let $A,B,A',B'\subseteq X$ be measurable. Then

   $$
     \|M_c(p;A,B)*(\delta_e-\delta_k)\|_1\leq2\sum_{g\in G}|p(g)|\,\mu(A\cap g^{-1}B)\leq2\|p\|_1,
   $$

   and the numbers $\|M_c(p;A,B)*(\delta_e-\delta_k)\|_1$ and $\|M_c(p;A',B')*(\delta_e-\delta_k)\|_1$ differ by at most
   $2\|p\|_1\bigl(\mu(A\mathbin{\triangle}A')+\mu(B\mathbin{\triangle}B')\bigr)$.
1. Let $\mathcal{D}$ be a dense family of measurable subsets of $X$. If the function $g\mapsto\|M_c(\delta_g;A,B)*(\delta_e-\delta_k)\|_1$
   vanishes at infinity for all $A,B\in\mathcal{D}$ and $k\in\Gamma$, then $c$ has asymptotically invariant label distributions. If
   $p_1,p_2,\dots$ is a sequence in $\mathbb{C}[G]$ with $\sup_j\|p_j\|_1<\infty$ and $\|M_c(p_j;A,B)*(\delta_e-\delta_k)\|_1\to0$ for all
   $A,B\in\mathcal{D}$ and $k\in\Gamma$, then the same holds for all measurable sets $A,B\subseteq X$ and all $k\in\Gamma$.
1. For $m\in\ell^1(\Gamma)$ and $k,k'\in\Gamma$ we have $\|m*(\delta_e-\delta_{k^{-1}})\|_1=\|m*(\delta_e-\delta_k)\|_1$ and

   $$
     \|m*(\delta_e-\delta_{kk'})\|_1\leq\|m*(\delta_e-\delta_k)\|_1+\|m*(\delta_e-\delta_{k'})\|_1.
   $$

   So in {prf:ref}`def-label-distribution`(3) and in item (2) it suffices to consider the elements $k$ of a set that generates the group
   $\Gamma$.
1. For $g\in G$, $h,k\in\Gamma$, and measurable sets $A,B\subseteq X$

   $$
     \begin{aligned}
     M_c(\delta_{g^{-1}};B,A)(h)&=M_c(\delta_g;A,B)(h^{-1}),\\
     \|(\delta_e-\delta_k)*M_c(\delta_g;A,B)\|_1&=\|M_c(\delta_{g^{-1}};B,A)*(\delta_e-\delta_{k^{-1}})\|_1.
     \end{aligned}
   $$

   So if $c$ has asymptotically invariant label distributions, then the function $g\mapsto\|(\delta_e-\delta_k)*M_c(\delta_g;A,B)\|_1$
   vanishes at infinity as well.
:::

:::{prf:proof}
(1) We have $\|\delta_e-\delta_k\|_1\leq2$. So the statements follow from the two estimates in
{prf:ref}`prop-matrix-coefficients-and-labels`(1).

(2) Let $A$ and $B$ be measurable, let $k\in\Gamma$, and let $\varepsilon>0$. Choose $A',B'\in\mathcal{D}$ with
$\mu(A\mathbin{\triangle}A')<\varepsilon$ and $\mu(B\mathbin{\triangle}B')<\varepsilon$. By (1) the defects of $M_c(\delta_g;A,B)$ and
$M_c(\delta_g;A',B')$ under $k$ differ by at most $4\varepsilon$, for every $g\in G$, and the latter is less than $\varepsilon$ for all but
finitely many $g$. So the former is less than $5\varepsilon$ for all but finitely many $g$. In the second statement let $s=\sup_j\|p_j\|_1$.
The two defects for $p_j$ differ by at most $4s\varepsilon$, and the one for $A'$ and $B'$ tends to $0$.

(3) Convolution with $\delta_{k'}$ from the right is an isometry of $\ell^1(\Gamma)$. The equations
$\delta_e-\delta_{k^{-1}}=-(\delta_e-\delta_k)*\delta_{k^{-1}}$ and
$\delta_e-\delta_{kk'}=(\delta_e-\delta_{k'})+(\delta_e-\delta_k)*\delta_{k'}$ give the assertions. Hence the elements $k$ for which the
defects in question tend to $0$ form a subgroup of $\Gamma$.

(4) We have $c(g^{-1},gx)=c(g,x)^{-1}$ for almost every $x$ ({prf:ref}`prop-strict-cocycles`(1)). The map $x\mapsto gx$ preserves $\mu$, and
so

$$
\begin{aligned}
M_c(\delta_{g^{-1}};B,A)(h)&=\mu(\{x\in X:gx\in B,\ x\in A,\ c(g^{-1},gx)=h\})\\
&=\mu(\{x\in A:gx\in B,\ c(g,x)=h^{-1}\})\\
&=M_c(\delta_g;A,B)(h^{-1}).
\end{aligned}
$$

For $m\in\ell^1(\Gamma)$ let $m^\vee(h)=m(h^{-1})$. The map $m\mapsto m^\vee$ is an isometry of $\ell^1(\Gamma)$ with
$(m*m')^\vee=m'^\vee*m^\vee$ and $\delta_k^\vee=\delta_{k^{-1}}$. With $m=M_c(\delta_g;A,B)$ this gives
$((\delta_e-\delta_k)*m)^\vee=M_c(\delta_{g^{-1}};B,A)*(\delta_e-\delta_{k^{-1}})$. If $g$ runs through the complement of a finite set, then
so does $g^{-1}$.
:::

:::{prf:definition} Return property
:label: def-return-property

Let a countable group $G$ act on a probability space $(X,\mu)$ by automorphisms, and let $c$ be a cocycle with values in the countable group
$\Gamma$. An element $k\in\Gamma$ is an *essential value* of $c$ if for every measurable set $A\subseteq X$ with $\mu(A)>0$ there is $g\in
G$ with

$$
\mu(\{x\in A:gx\in A,\ c(g,x)=k\})>0.
$$ (eq-return-property)

The cocycle $c$ has the *return property* if every element of $\Gamma$ is an essential value of $c$, that is, if for every measurable set
$A\subseteq X$ with $\mu(A)>0$ and every $k\in\Gamma$ there is $g\in G$ with {eq}`eq-return-property`.
:::

The return property depends only on the class of $c$ in $Z^1(G,X;\Gamma)$. The element $e$ is an essential value of every cocycle, since
$g=e$ satisfies {eq}`eq-return-property` for $k=e$. If $G$ is infinite, if the fixed points of every $g\neq e$ form a null set in a standard
Borel space, and if $c$ has the return property, then {prf:ref}`prop-returns-outside-finite-sets` gives returns with the label $e$ that move
the points.

:::{prf:lemma} Returns on a dense family
:label: lem-returns-on-a-dense-family

Let a countable group $G$ act on a probability space $(X,\mu)$ by automorphisms, let $c$ be a cocycle with values in a countable group
$\Gamma$, and let $\mathcal{D}$ be a dense family of measurable subsets of $X$. Suppose that for every $A\in\mathcal{D}$ with $\mu(A)>0$ and
every $k\in\Gamma$ there are countably many different elements $g_1,g_2,\dots$ of $G$ and disjoint measurable sets $A_1,A_2,\dots\subseteq
A$ such that the sets $g_1A_1,g_2A_2,\dots$ are disjoint subsets of $A$, $c(g_i,x)=k$ for almost every $x\in A_i$, and

$$
\sum_i\mu(A_i)\geq\tfrac12\mu(A).
$$

Then $c$ has the return property.
:::

:::{prf:proof}
Let $A'\subseteq X$ be measurable with $\mu(A')>0$, and let $k\in\Gamma$. Choose $A\in\mathcal{D}$ with
$\mu(A\mathbin{\triangle}A')<\mu(A')/10$. Then $\mu(A)>9\mu(A')/10>0$. Let $g_i$ and $A_i$ be as in the hypothesis. The points $x$ of
$\bigcup_iA_i$ with $x\notin A'$ form a set of measure at most $\mu(A\setminus A')$. The points $x\in A_i$ with $g_ix\notin A'$ are mapped
by $g_i$ into $g_iA_i\setminus A'$, and these sets are disjoint subsets of $A\setminus A'$. So for all $i$ together they have at most the
measure $\mu(A\setminus A')$. Hence

$$
\begin{aligned}
\sum_i\mu(\{x\in A_i:x\in A',\ g_ix\in A'\})&\geq\tfrac12\mu(A)-2\mu(A\mathbin{\triangle}A')\\
&>\tfrac9{20}\mu(A')-\tfrac4{20}\mu(A')>0,
\end{aligned}
$$

and one of the summands is positive. For this $i$ the element $g_i$ satisfies {eq}`eq-return-property` for the set $A'$.
:::

:::{prf:proposition} Returns outside finite sets
:label: prop-returns-outside-finite-sets

Let $G$ be a countably infinite group that acts on a standard Borel space $X$ by Borel maps that preserve the probability measure $\mu$ on
the Borel sets of $X$, and suppose that $\mu(\{x\in X:gx=x\})=0$ for every $g\neq e$. Let $c$ be a cocycle with values in a countable group
$\Gamma$ that has the return property. Then for every Borel set $A\subseteq X$ with $\mu(A)>0$, every $k\in\Gamma$, and every finite set
$K\subseteq G$ there is $g\in G\setminus K$ with

$$
\mu(\{x\in A:gx\in A,\ c(g,x)=k\})>0.
$$
:::

:::{prf:proof}
We may assume that $c$ is strict and that $e\in K$.

We first show the following: for every Borel set $D\subseteq X$ with $\mu(D)>0$ and every finite set $K'\subseteq G\setminus\{e\}$ there is
a Borel set $D'\subseteq D$ with $\mu(D')>0$ such that no $x\in D'$ and $h\in K'$ satisfy $hx\in D'$. Let $\mathcal{U}$ be a countable
algebra of Borel sets that separates the points of $X$ ({prf:ref}`prop-countably-generated`). Almost every $x\in D$ satisfies $hx\neq x$ for
all $h\in K'$. For such an $x$ there is $U\in\mathcal{U}$ that contains $x$ and none of the finitely many points $hx$ with $h\in K'$, namely
an intersection of finitely many members of $\mathcal{U}$. So $D$ is, up to a null set, the union of the countably many sets

$$
D_U=\{x\in D:x\in U,\ hx\notin U\text{ for all }h\in K'\}\qquad(U\in\mathcal{U}),
$$

and one of them has positive measure. The set $D'=D_U\subseteq U$ has the desired property.

Let $A'\subseteq A$ be such a set for $D=A$ and $K'=K\setminus\{e\}$. If $g\neq e$ and $\mu(\{x\in A':gx\in A'\})>0$, then $g\notin K$.

Let $k\neq e$. By the return property there is $g\in G$ with $\mu(\{x\in A':gx\in A',\ c(g,x)=k\})>0$. Since $c(e,x)=e\neq k$, we have
$g\neq e$, and so $g\notin K$.

Let $k=e$ and $\Gamma\neq\{e\}$. Choose $k'\in\Gamma$ with $k'\neq e$, and then $g_1\in G$ such that the set $D=\{x\in A':g_1x\in A',\
c(g_1,x)=k'\}$ has positive measure. Then $g_1\neq e$. Let $D'\subseteq D$ be a Borel set of positive measure with $D'\cap
g_1^{-1}D'=\emptyset$, which exists by what we have shown first. Choose $g_2\in G$ such that $D''=\{x\in D':g_2x\in D',\ c(g_2,x)=k'\}$ has
positive measure, and let $g=g_2g_1^{-1}$. The set $g_1D''$ is contained in $A'$ and has positive measure. For $z\in D''$ and $x=g_1z$ we
have $gx=g_2z\in D'\subseteq A'$ and

$$
c(g,x)=c(g_2,z)\,c(g_1^{-1},g_1z)=c(g_2,z)\,c(g_1,z)^{-1}=k'k'^{-1}=e.
$$

Moreover $x=g_1z\notin D'$ since $z\in D'$, while $gx\in D'$. So $gx\neq x$, hence $g\neq e$, and therefore $g\notin K$.

Let $\Gamma=\{e\}$. Suppose that $\mu(\{x\in A:gx\in A\})=0$ for every $g\in G\setminus K$. Then $\mu(A'\cap g^{-1}A')=0$ for every $g\neq
e$, by the choice of $A'$ for $g\in K$. So $\mu(gA'\cap hA')=\mu(A'\cap g^{-1}hA')=0$ for all $g\neq h$ in $G$, and infinitely many sets of
the same positive measure $\mu(A')$ are disjoint up to null sets. This is impossible in a probability space.
:::

:::{prf:proposition} Cohomologous cocycles
:label: prop-label-distributions-of-cohomologous-cocycles

Let a countable group $G$ act on a probability space $(X,\mu)$ by automorphisms, let $c$ be a cocycle with values in a countable group
$\Gamma$, let $b\colon X\to\Gamma$ be a measurable map, and let $(b\cdot c)(g,x)=b(gx)c(g,x)b(x)^{-1}$.

1. If $c$ has the return property, then so has $b\cdot c$.
1. If $c$ has asymptotically invariant label distributions, then so has $b\cdot c$.
:::

:::{prf:proof}
(1) Let $A\subseteq X$ be measurable with $\mu(A)>0$, and let $k\in\Gamma$. There is $u\in\Gamma$ such that $A_u=\{x\in A:b(x)=u\}$ has
positive measure. By the return property of $c$ there is $g\in G$ such that the set of the points $x\in A_u$ with $gx\in A_u$ and
$c(g,x)=u^{-1}ku$ has positive measure. For these points $(b\cdot c)(g,x)=u\,u^{-1}ku\,u^{-1}=k$.

(2) Let $A,B\subseteq X$ be measurable, let $k\in\Gamma$, and let $\varepsilon>0$. For $u,v\in\Gamma$ let $A_u=\{x\in A:b(x)=u\}$ and
$B_v=\{x\in B:b(x)=v\}$. For $x\in A_u$ with $gx\in B_v$ we have $(b\cdot c)(g,x)=v\,c(g,x)\,u^{-1}$. Hence

$$
M_{b\cdot c}(\delta_g;A,B)=\sum_{u,v\in\Gamma}\delta_v*M_c(\delta_g;A_u,B_v)*\delta_{u^{-1}},
$$

where the norms of the summands are the numbers $\mu(A_u\cap g^{-1}B_v)$, whose sum is $\mu(A\cap g^{-1}B)$. Choose a finite set
$S\subseteq\Gamma$ with $\mu(\{x:b(x)\notin S\})<\varepsilon$. The summands for which $u\notin S$ or $v\notin S$ have norms with the sum at
most $\mu(\{x:b(x)\notin S\})+\mu(\{x:b(gx)\notin S\})<2\varepsilon$. For $u,v\in S$ we have
$\delta_{u^{-1}}*(\delta_e-\delta_k)=(\delta_e-\delta_{u^{-1}ku})*\delta_{u^{-1}}$, and so

$$
\|\delta_v*M_c(\delta_g;A_u,B_v)*\delta_{u^{-1}}*(\delta_e-\delta_k)\|_1=\|M_c(\delta_g;A_u,B_v)*(\delta_e-\delta_{u^{-1}ku})\|_1.
$$

This is less than $\varepsilon/(|S|^2+1)$ for all but finitely many $g\in G$. So $\|M_{b\cdot
c}(\delta_g;A,B)*(\delta_e-\delta_k)\|_1<5\varepsilon$ for all but finitely many $g\in G$.
:::

:::{prf:proposition} The return property and the counting extension
:label: prop-return-property-and-the-counting-extension

Let a countable group $G$ act on a probability space $(X,\mu)$ by automorphisms, let the action be ergodic, and let $c$ be a strict cocycle
with values in a countable group $\Gamma$. Then $c$ has the return property if and only if its counting extension is ergodic, that is, if
the action $g(x,h)=(gx,c(g,x)h)$ of $G$ on $X\times\Gamma$ is ergodic for the product of $\mu$ and the counting measure.
:::

:::{prf:proof}
Let $\lambda$ be the counting measure of $\Gamma$. The group $G$ is countable. So an action of $G$ by automorphisms is ergodic if and only
if every invariant measurable set is null or conull ({prf:ref}`cor-ergodicity-and-invariant-sets-for-actions`).

Let $c$ have the return property, and let $W\subseteq X\times\Gamma$ be measurable and invariant. For $h\in\Gamma$ let $W_h=\{x\in
X:(x,h)\in W\}$. The invariance says that, for all $g\in G$, $x\in X$, and $h\in\Gamma$,

$$
x\in W_h\iff gx\in W_{c(g,x)h}.
$$ (eq-sections-of-an-invariant-set)

Suppose that $\mu(W_h\setminus W_{h'})>0$ for some $h,h'\in\Gamma$. By the return property there are $g\in G$ and a point $x$ such that $x$
and $gx$ belong to $W_h\setminus W_{h'}$ and $c(g,x)=h'h^{-1}$. Then $gx\in W_{h'}$ by {eq}`eq-sections-of-an-invariant-set`, a
contradiction. So all sets $W_h$ are equal almost everywhere to $W_e$, and by {eq}`eq-sections-of-an-invariant-set` the set $W_e$ is almost
invariant under $G$. Since the action on $X$ is ergodic, $W_e$ is null or conull, and so $W$ is null or conull.

Conversely, let the counting extension be ergodic, let $A\subseteq X$ be measurable with $\mu(A)>0$, and let $k\in\Gamma$. The set
$\bigcup_{g\in G}g(A\times\{e\})$ is invariant and has positive measure, and so it is conull. So there is $g\in G$ with
$(\mu\otimes\lambda)\bigl(g(A\times\{e\})\cap(A\times\{k\})\bigr)>0$. Since $g(x,e)=(gx,c(g,x))$, this number is $\mu(\{x\in A:gx\in A,\
c(g,x)=k\})$.
:::

By {prf:ref}`thm-ergodicity-from-the-counting-extension` the skew product by such a cocycle is ergodic as soon as the action on the fibre
is.

:::{prf:example} Constant cocycles and finite groups of labels
:label: ex-constant-cocycles-and-finite-groups-of-labels

Let $G$ be infinite and act on a probability space $(X,\mu)$ by automorphisms.

1. Let $\varphi\colon G\to\Gamma$ be a homomorphism, and let $c(g,x)=\varphi(g)$. Then $M_c(\delta_g;X,X)=\delta_{\varphi(g)}$, and
   $\|M_c(\delta_g;X,X)*(\delta_e-\delta_k)\|_1=2$ for every $k\neq e$ and every $g\in G$. So if $\Gamma\neq\{e\}$, then $c$ does not have
   asymptotically invariant label distributions. In particular this holds for the constant cocycle with the value $e$, which has only the
   essential value $e$. By {prf:ref}`prop-label-distributions-of-cohomologous-cocycles` no coboundary with values in a group
   $\Gamma\neq\{e\}$ has either of the two properties.
1. Skew products can be mixing for some fibres although the label distributions are not asymptotically invariant. Let $\Gamma=G$, and let
   $c(g,x)=g$. The skew product by $c$ is the action $g(x,y)=(gx,gy)$. If the actions on $X$ and on $Y$ are mixing, then it is mixing
   ({prf:ref}`thm-products-of-mixing-actions`).
1. Let $\Gamma$ be finite with $n$ elements. A cocycle $c$ with values in $\Gamma$ has asymptotically invariant label distributions if and
   only if for all measurable sets $A,B\subseteq X$ the function

   $$
     g\longmapsto\sum_{h\in\Gamma}\Bigl|\mu(\{x\in A:gx\in B,\ c(g,x)=h\})-\tfrac1n\mu(A\cap g^{-1}B)\Bigr|
   $$

   vanishes at infinity, that is, if the labels are nearly uniformly distributed. For let $m=M_c(\delta_g;A,B)$, and let
   $u=\frac1n\sum_{k\in\Gamma}\delta_k$. Then $m*u$ is constant with the value $\frac1n\mu(A\cap g^{-1}B)$, and
   $m-m*u=\frac1n\sum_{k\in\Gamma}m*(\delta_e-\delta_k)$. Conversely $m*(\delta_e-\delta_k)=(m-m*u)*(\delta_e-\delta_k)$, because
   $u*\delta_k=u$.
:::

:::{prf:example} The number of heads
:label: ex-number-of-heads

Let $X=\{0,1\}^{\mathbb{Z}}$ with the product $\mu$ of the measures that give the mass $\frac12$ to $0$ and to $1$. Let $\mathbb{Z}$ act by
$(n\omega)_i=\omega_{i+n}$, and let $c$ be the cocycle of the function $\omega\mapsto\omega_0$ with values in $\Gamma=\mathbb{Z}$
({prf:ref}`def-cocycle-of-a-function`). So for $n\geq1$

$$
c(n,\omega)=\omega_0+\omega_1+\dots+\omega_{n-1},\qquad c(-n,\omega)=-(\omega_{-n}+\dots+\omega_{-1}).
$$

1. The cocycle $c$ has asymptotically invariant label distributions. By {prf:ref}`prop-rules-for-label-distributions`(2) and (3) it suffices
   to consider $k=1$ and sets $A,B$ that depend only on the coordinates $\omega_i$ with $|i|\leq l$, for some $l\in\mathbb{N}$, because
   these sets form an algebra that generates the Borel sets, and so a dense family ({prf:ref}`thm-approximation-by-generators`). Let
   $n>2l+1$. Whether $\omega\in A$ and $n\omega\in B$ depends only on the coordinates $\omega_i$ with $|i|\leq l$ or $|i-n|\leq l$. The
   remaining coordinates $\omega_{l+1},\dots,\omega_{n-l-1}$ are independent of these. Their sum has the binomial law $\beta_{n-2l-1}$,
   where $\beta_j(i)=\binom ji2^{-j}$ for $0\leq i\leq j$, and it differs from $c(n,\omega)$ by a function of the other coordinates. So
   $M_c(\delta_n;A,B)$ is a sum of translates of $\beta_{n-2l-1}$, each multiplied by a number that is not negative, and these numbers have
   the sum $\mu(A\cap(-n)B)\leq1$. The sequence $i\mapsto\beta_j(i)$ increases up to its maximum and then decreases. Therefore

   $$
     \|M_c(\delta_n;A,B)*(\delta_0-\delta_1)\|_1\leq\|\beta_{n-2l-1}*(\delta_0-\delta_1)\|_1=2\max_i\beta_{n-2l-1}(i).
   $$

   This tends to $0$ for $n\to\infty$. Indeed the maximum does not increase with $j$, because $\beta_{j+1}=\beta_j*\beta_1$, and for $j=2r$
   it is $\binom{2r}r4^{-r}=\prod_{i=1}^r(1-\frac1{2i})$, which tends to $0$ since $\sum_i\frac1{2i}=\infty$. The case of $n\to-\infty$
   follows by {prf:ref}`prop-rules-for-label-distributions`(4), since the group $\mathbb{Z}$ of labels is abelian.
1. The cocycle $c$ does not have the return property. For the set $A=\{\omega:\omega_{-1}=\omega_0=1\}$ we have $c(n,\omega)\geq1$ and
   $c(-n,\omega)\leq-1$ for all $\omega\in A$ and $n\geq1$. So the label $0$ occurs on $A$ only for $n=0$. The set of the fixed points of
   every $n\neq0$ is a null set. So by {prf:ref}`prop-returns-outside-finite-sets`, with $K=\{0\}$, the cocycle does not have the return
   property.
:::

(sec-independent-labels-on-finite-relations)=
## Independent labels on finite relations

The cocycles with asymptotically invariant label distributions are constructed on larger and larger finite equivalence relations. This
subsection collects the steps of the construction. The proofs of the main results need two kinds of information about each step: which
labels occur between different classes of the old relation, and that nothing changes inside these classes.

:::{prf:definition} Strictly free hyperfinite actions and admissible relations
:label: def-strictly-free-hyperfinite-action

Let $G$ be a countable group that acts on a standard Borel space $X$ by Borel maps that preserve a probability measure $\mu$ on the Borel
sets of $X$, and let $E=\{(gx,x):g\in G,\ x\in X\}$ be its orbit equivalence relation.

1. The action is *strictly free* if $gx\neq x$ for all $x\in X$ and all $g\in G$ with $g\neq e$. It is *hyperfinite* if $E$ is hyperfinite.
   An *exhaustion* of $E$ is then a sequence $E_0\subseteq E_1\subseteq\cdots$ of finite Borel equivalence relations on $X$ with
   $E=\bigcup_nE_n$.
1. Let the action be strictly free and hyperfinite, and let $(E_n)$ be an exhaustion of $E$. An equivalence relation $F$ on $X$ is
   *admissible* for $(E_n)$ if it is a Borel subset of $X\times X$, if $F\subseteq E_n$ for some $n$, and if the set

   $$
     K_F=\{g\in G:gx\mathrel Fx\text{ for some }x\in X\}
   $$

   is finite. The elements of $K_F$ are the *displacements* of $F$.
:::

The relation of equality is admissible, with $K_F=\{e\}$. For an admissible relation we have $e\in K_F$ and $K_F^{-1}=K_F$, and the class of
$x$ is contained in the set $\{gx:g\in K_F\}$. So every class has at most $|K_F|$ points.

:::{prf:proposition} The strictly free part of an action
:label: prop-strictly-free-part-of-an-action

Let $G$ be a countable group that acts on a standard Borel space $X$ by Borel maps that preserve the probability measure $\mu$ on the Borel
sets of $X$, and suppose that $\mu(\{x\in X:gx=x\})=0$ for every $g\neq e$.

1. If $G$ is infinite, then $\mu$ is atomless.
1. If $G$ is amenable, then there is an invariant Borel set $X_0\subseteq X$ with $\mu(X_0)=1$ such that the action of $G$ on $X_0$ is
   strictly free and hyperfinite.
1. Let $X_0\subseteq X$ be an invariant Borel set with $\mu(X_0)=1$, and let $\Gamma$ be a countable group. The restriction of cocycles to
   $G\times X_0$ is a homeomorphism from $Z^1(G,X;\Gamma)$ onto $Z^1(G,X_0;\Gamma)$. A cocycle has the return property, or asymptotically
   invariant label distributions, if and only if its restriction has.
:::

:::{prf:proof}
(1) The space $X$ is countably separated ({prf:ref}`prop-countably-generated`). If $\mu$ had an atom, there would be a point $x$ with
$\mu(\{x\})>0$ ({prf:ref}`prop-atoms-of-measures`(3)). Then $gx\neq x$ for all $g\neq e$ by hypothesis, and the infinitely many points $gx$
with $g\in G$ would all have the same positive measure, which is impossible.

(2) Let $X_1=\{x\in X:gx\neq x\text{ for all }g\neq e\}$. This is a Borel set with $\mu(X_1)=1$. It is invariant, because $ghx=hx$ implies
$(h^{-1}gh)x=x$. By {prf:ref}`thm-hyperfinite-almost-everywhere`(2), applied to the action on the standard Borel space $X_1$, there is an
invariant Borel set $X_0\subseteq X_1$ with $\mu(X_0)=1$ on which the orbit equivalence relation is hyperfinite.

(3) Every cocycle over $X_0$ is the restriction of a cocycle over $X$, which has the value $e$ outside $X_0$. The measures that occur in the
metric of {prf:ref}`prop-space-of-cocycles`, in the label distributions, and in {eq}`eq-return-property` do not change if null sets are
removed.
:::

So a statement about the return property, the label distributions, or meagre sets of cocycles that is proved for strictly free hyperfinite
actions holds for every action of a countable amenable group as in this proposition.

:::{prf:lemma} Enlarging admissible relations
:label: lem-enlarging-admissible-relations

Let $G$ be a countably infinite group with a strictly free hyperfinite action on $(X,\mu)$ as in
{prf:ref}`def-strictly-free-hyperfinite-action`, let $(E_n)$ be an exhaustion of its orbit equivalence relation, let $G_0\subseteq G$ be
finite, and let $\varepsilon>0$.

1. Let $F$ be an admissible relation, and let $s\in\mathbb{N}$. There is an admissible relation $P\supseteq F$ with $\mu(\{x:gx\mathrel
   Px\})>1-\varepsilon$ for every $g\in G_0$ and $\mu(\{x:|[x]_P|\geq s\})>1-\varepsilon$. In particular for every admissible relation $F$
   and every $\varepsilon'>0$ there is an admissible relation $P\supseteq F$ with $\int|[x]_P|^{-1/2}\,d\mu(x)<\varepsilon'$ and
   $\mu(\{x:gx\mathrel Px\})>1-\varepsilon$ for every $g\in G_0$.
1. Let $c$ be a strict cocycle with values in a countable group $\Gamma$. There are an admissible relation $F$ and a Borel map $d\colon
   X\to\Gamma$ with only finitely many values such that $c(g,x)=d(gx)d(x)^{-1}$ for all $g\in G$ and $x\in X$ with $gx\mathrel Fx$, and
   $\mu(\{x:gx\mathrel Fx\})>1-\varepsilon$ for every $g\in G_0$.
:::

:::{prf:proof}
(1) Let $F\subseteq E_m$, and let $h_0,h_1,\dots$ be a sequence that runs over $G$. Since $E=\bigcup_nE_n$, the measure of
$\{x:gx\mathrel{E_n}x\}$ tends to $1$ for every $g\in G$. All orbits are infinite, and so $|[x]_{E_n}|\to\infty$ for every $x$. Hence there
is $n\geq m$ with $\mu(\{x:gx\mathrel{E_n}x\})>1-\varepsilon/2$ for all $g\in G_0$ and $\mu(\{x:|[x]_{E_n}|\geq s\})>1-\varepsilon/2$. For
$l\in\mathbb{N}$ let $W_l$ be the set of the points $x$ such that for all $u,v\in[x]_{E_n}$ there is $i\leq l$ with $u=h_iv$. By freeness
$W_l$ is the set of the $x$ such that for all $g,h\in G$ with $gh^{-1}\notin\{h_0,\dots,h_l\}$ not both of $gx$ and $hx$ belong to
$[x]_{E_n}$. So $W_l$ is a Borel set. It is a union of $E_n$-classes, the sets $W_l$ increase with $l$, and their union is $X$, because the
classes of $E_n$ are finite. Choose $l$ with $\mu(W_l)>1-\varepsilon/2$, and let $P$ be the relation that agrees with $E_n$ on $W_l$ and
with $F$ on $X\setminus W_l$:

$$
x\mathrel Py\iff\bigl(x\mathrel{E_n}y\text{ and }x\in W_l\bigr)\text{ or }x\mathrel Fy.
$$

Since $F\subseteq E_n$, and since $W_l$ is a union of $E_n$-classes, this is a Borel equivalence relation with $F\subseteq P\subseteq E_n$.
Its displacements belong to $K_F\cup\{h_0,\dots,h_l\}$. So $P$ is admissible. On $W_l$ the classes of $P$ and of $E_n$ agree, and so the two
estimates hold. For the last statement let $\varepsilon\leq\varepsilon'/2$ and $s>4\varepsilon'^{-2}$, which we may assume. Then the
integrand is at most $1$ everywhere and less than $\varepsilon'/2$ on the set where $|[x]_P|\geq s$, and the integral is less than
$\varepsilon'$.

(2) By {prf:ref}`prop-approximation-by-coboundaries`(1), applied with $\varepsilon/3$, there are a finite Borel equivalence relation
$F'\subseteq E$, a finite set $K\subseteq G$, and a Borel map $d\colon X\to\Gamma$ with finitely many values such that $gx\mathrel{F'}x$
implies $g\in K$ and $c(g,x)=d(gx)d(x)^{-1}$, and $\mu(\{x:gx\mathrel{F'}x\})\geq1-\varepsilon/3$ for $g\in G_0$. Choose $n$ with
$\mu(\{x:gx\mathrel{E_n}x\})>1-\varepsilon/3$ for $g\in G_0$. The relation $F=F'\cap E_n$ has the desired properties.
:::

:::{prf:lemma} Independent labels
:label: lem-independent-labels

Let $G$ be a countable group with a strictly free action on a standard Borel space $X$ by Borel maps that preserve the atomless probability
measure $\mu$ on the Borel sets of $X$, and let $E$ be its orbit equivalence relation. Let $F\subseteq P\subseteq E$ be finite Borel
equivalence relations on $X$ such that every class of $F$ has at most $M$ points. Let $\Gamma$ be a countable group, let $d\colon
X\to\Gamma$ be a Borel map with a finite set $D$ of values, let $L\subseteq\Gamma$ be finite and not empty, and let $\mathcal{T}$ be a
finite family of Borel subsets of $X$. Then there is a Borel map $r\colon X\to L$ that is constant on every class of $F$ such that the map
$d'\colon X\to\Gamma$, $d'(x)=d(x)r(x)$, has the following properties for all $k\in\Gamma$ and $\eta\in[0,1]$ with

$$
|L\mathbin{\triangle}a^{-1}kaL|\leq\eta\,|L|\qquad\text{for every }a\in D.
$$ (eq-almost-invariant-finite-set)

1. For $g\in G$ and $A,B\in\mathcal{T}$ let $S=\{x\in A:gx\in B,\ gx\mathrel Px,\text{ and not }gx\mathrel Fx\}$, and let $m(h)=\mu(\{x\in
   S:d'(gx)d'(x)^{-1}=h\})$ for $h\in\Gamma$. Then $\|m*(\delta_e-\delta_k)\|_1\leq\eta\,\mu(S)$.
1. For $A\in\mathcal{T}$ there are a Borel set $A_0\subseteq A$ and an injective Borel map $\theta\colon A_0\to A$ with $\theta(x)\mathrel
   Px$ and $d'(\theta(x))d'(x)^{-1}=k$ for all $x\in A_0$ and

   $$
     \mu(A_0)\geq(1-\eta)\mu(A)-2|D||L|M^{1/2}\int|[x]_P|^{-1/2}\,d\mu(x).
   $$
:::

:::{prf:proof}
*The map $r$.* By {prf:ref}`prop-criteria-for-pmp-equivalence-relations`(1) and (2) the relation $E$ preserves $\mu$, and so does $P$. Let
$Z$ be a Borel transversal of $P$ with the position maps of {prf:ref}`prop-finite-subrelations-and-transversals`(1), which we write as
$x_1,\dots,x_s$ on the set of the points $z\in Z$ whose class has $s$ points. By part (3) of that proposition, applied to the map that
assigns to $x$ the value $d(x)$ and the set of the $A\in\mathcal{T}$ with $x\in A$, there is a partition of $Z$ into countably many Borel
sets $Q$ on each of which the number $s$, the values $a_i=d(x_i(z))$, and the sets $I_A=\{i:x_i(z)\in A\}$ with $A\in\mathcal{T}$ are
constant, and on which there are $g_1,\dots,g_s\in G$ with $x_i(z)=g_iz$. We divide every such $Q$ further, into finitely many Borel sets,
such that also the set of the pairs $(i,j)$ with $x_i(z)\mathrel Fx_j(z)$ is constant. So on $Q$ the positions $1,\dots,s$ are divided into
$t$ blocks, one for each class of $F$ in the class of $z$. We number the blocks, and let $\kappa(i)\in\{1,\dots,t\}$ be the number of the
block of $i$. All these data depend on $Q$. By the freeness of the action,

$$
gx_i(z)=x_j(z)\iff g=g_jg_i^{-1}\qquad(z\in Q,\ g\in G).
$$ (eq-unique-displacement)

Let $\Lambda$ be the disjoint union of the finite sets $L^t$ with $t\geq1$, which is countable. By
{prf:ref}`prop-finite-subrelations-and-transversals`(4) there is a Borel map $\omega\colon X\to\Lambda$ that is constant on the classes of
$P$ such that, for every $Q$ and with $t=t(Q)$,

$$
\mu(\{z\in Q:\omega(z)=w\})=|L|^{-t}\mu(Q)\qquad(w\in L^t).
$$ (eq-uniform-words)

So $\omega(z)\in L^t$ for almost every $z\in Q$. For $z\in Q$ with $\omega(z)=(w_1,\dots,w_t)\in L^t$ let $r(x_i(z))=w_{\kappa(i)}$. On the
classes of the remaining points $z\in Q$, whose union is a null set, let $r$ have one constant value in $L$. This defines a Borel map
$r\colon X\to L$ that is constant on the classes of $F$. For the normalised restriction of $\mu$ to $Q$ the components $w_1,\dots,w_t$ of
$\omega$ are independent and uniformly distributed in $L$. Now let $k$ and $\eta$ satisfy {eq}`eq-almost-invariant-finite-set`.

(1) By {eq}`eq-unique-displacement` the set $S$ is the disjoint union of the sets $x_i(Q)$ for the pairs $(Q,i)$ with $i\in I_A$ for which
there is a $j\in I_B$ with $g=g_jg_i^{-1}$ and $\kappa(i)\neq\kappa(j)$; this $j$ is unique. Fix such $Q$, $i$, and $j$, and let $a=a_i$ and
$b=a_j$. For $x=x_i(z)$ we have $d'(gx)d'(x)^{-1}=b\,w_{\kappa(j)}w_{\kappa(i)}^{-1}a^{-1}$. The map $x_i$ preserves the measure
({prf:ref}`prop-finite-subrelations-and-transversals`(2)), and so the part of $m$ that comes from $x_i(Q)$ is

$$
m_{Q,i}=\frac{\mu(Q)}{|L|^2}\sum_{r',l\in L}\delta_{b\,r'l^{-1}a^{-1}}.
$$

We have $l^{-1}a^{-1}k=(a^{-1}k^{-1}al)^{-1}a^{-1}$. Therefore, for every $r'\in L$,

$$
\Bigl(\sum_{l\in L}\delta_{b\,r'l^{-1}a^{-1}}\Bigr)*(\delta_e-\delta_k)=\sum_{l\in L}\delta_{b\,r'l^{-1}a^{-1}}-\sum_{l\in a^{-1}k^{-1}aL}\delta_{b\,r'l^{-1}a^{-1}},
$$

and the norm of this element is $|L\mathbin{\triangle}a^{-1}k^{-1}aL|=|a^{-1}kaL\mathbin{\triangle}L|\leq\eta|L|$. Hence
$\|m_{Q,i}*(\delta_e-\delta_k)\|_1\leq\eta\,\mu(Q)=\eta\,\mu(x_i(Q))$. The sum over all pairs $(Q,i)$ gives (1).

(2) Let $z\in Q$ with $\omega(z)\in L^t$. For $a\in D$ and $l\in L$ let $N_{a,l}(z)$ be the number of the positions $i\in I_A$ with $a_i=a$
and $r(x_i(z))=l$. Let $L_a=\{l\in L:a^{-1}kal\in L\}$. For $l\in L_a$ and $l'=a^{-1}kal$ we match the first $\min(N_{a,l}(z),N_{a,l'}(z))$
positions that are counted by $N_{a,l}(z)$, in their order, with the first positions that are counted by $N_{a,l'}(z)$. If $i$ is matched
with $i'$, let $x_i(z)\in A_0$ and $\theta(x_i(z))=x_{i'}(z)$. Then

$$
d'(x_{i'}(z))=al'=kal=k\,d'(x_i(z)).
$$

The sets of positions that belong to different pairs $(a,l)$ are disjoint. Since $l\mapsto a^{-1}kal$ is injective, no position is used
twice as a partner. So $\theta$ is injective. The matching depends only on $Q$ and on $\omega(z)$, which takes countably many values. So
$A_0$ and $\theta$ are Borel.

It remains to estimate the measure of $A_0$. Fix $Q$ and $a\in D$. Let $n_a$ be the number of the $i\in I_A$ with $a_i=a$, and for $1\leq
q\leq t$ let $n_{a,q}$ be the number of those $i$ among them with $\kappa(i)=q$. So $n_{a,q}\leq M$ and $\sum_qn_{a,q}=n_a\leq s$. For the
normalised measure on $Q$ the function $N_{a,l}=\sum_{q=1}^tn_{a,q}1_{\{w_q=l\}}$ has the mean $n_a/|L|$, and by independence its variance
is at most $\sum_qn_{a,q}^2\leq Mn_a\leq Ms$. So the mean of $|N_{a,l}-n_a/|L||$ is at most $(Ms)^{1/2}$. We have

$$
\min(N_{a,l},N_{a,l'})\geq\frac{n_a}{|L|}-\Bigl|N_{a,l}-\frac{n_a}{|L|}\Bigr|-\Bigl|N_{a,l'}-\frac{n_a}{|L|}\Bigr|.
$$

Since $L\setminus L_a=L\setminus a^{-1}k^{-1}aL$, the inequality {eq}`eq-almost-invariant-finite-set` gives $|L_a|\geq(1-\eta)|L|$. The sum
over $l\in L_a$ shows that the mean over $Q$ of the number of the matched positions $i$ with $a_i=a$ is at least
$(1-\eta)n_a-2|L|(Ms)^{1/2}$. The sum over $a\in D$ gives

$$
\int_Q|A_0\cap[z]_P|\,d\mu(z)\geq\int_Q\Bigl((1-\eta)|A\cap[z]_P|-2|D||L|M^{1/2}|[z]_P|^{1/2}\Bigr)d\mu(z).
$$

We sum over $Q$ and apply {prf:ref}`prop-finite-subrelations-and-transversals`(2) to the functions $1_{A_0}$, $1_A$, and
$x\mapsto|[x]_P|^{-1/2}$. The sum of the last function over the points of a class with $s$ points is $s^{1/2}$. So the integrals over $Z$
are $\mu(A_0)$, $\mu(A)$, and $\int|[x]_P|^{-1/2}d\mu(x)$, and the estimate follows.
:::

For given finite sets $D,T\subseteq\Gamma$ and $\eta>0$ there is a finite set $L\neq\emptyset$ with {eq}`eq-almost-invariant-finite-set` for
all $k\in T$ if $\Gamma$ is amenable ({prf:ref}`def-folner` and {prf:ref}`thm-reiter-folner-amenable`, applied to the elements $a^{-1}ka$).
On this page the amenability of the group of labels is used only for the choice of such sets.

:::{prf:lemma} Coboundaries with almost invariant labels
:label: lem-coboundaries-with-almost-invariant-labels

Let $G$ be a countably infinite group with a strictly free hyperfinite action on $(X,\mu)$ as in
{prf:ref}`def-strictly-free-hyperfinite-action`, let $(E_n)$ be an exhaustion of its orbit equivalence relation, let $\Gamma$ be a countable
amenable group, let $F$ be an admissible relation, and let $d\colon X\to\Gamma$ be a Borel map with finitely many values. Let $\mathcal{T}$
be a finite family of Borel subsets of $X$, let $T\subseteq\Gamma$ and $G_0\subseteq G$ be finite, and let $\eta\in(0,1)$. Then there are an
admissible relation $P\supseteq F$ with $\mu(\{x:gx\mathrel Px\})>1-\eta$ for every $g\in G_0$ and a Borel map $r\colon X\to\Gamma$ with
finitely many values that is constant on every class of $F$ such that $d'(x)=d(x)r(x)$ has the following properties.

1. If $gx\mathrel Fx$, then $d'(gx)d'(x)^{-1}=d(gx)d(x)^{-1}$.
1. For $g\in G$, $A,B\in\mathcal{T}$, and $k\in T$ let $S$ be the set of the $x\in A$ with $gx\in B$ and $gx\mathrel Px$ for which
   $gx\mathrel Fx$ does not hold, and let $m(h)=\mu(\{x\in S:d'(gx)d'(x)^{-1}=h\})$ for $h\in\Gamma$. Then
   $\|m*(\delta_e-\delta_k)\|_1\leq\eta\,\mu(S)$.
1. For $A\in\mathcal{T}$ with $\mu(A)>0$ and $k\in T$ there are finitely many different elements $g_1,\dots,g_n$ of $G$ and disjoint Borel
   sets $A_1,\dots,A_n\subseteq A$ with $\sum_i\mu(A_i)>(1-2\eta)\mu(A)$ such that the sets $g_1A_1,\dots,g_nA_n$ are disjoint subsets of
   $A$ and, for all $i$ and all $x\in A_i$, $g_ix\mathrel Px$ and $d'(g_ix)d'(x)^{-1}=k$.
:::

:::{prf:proof}
Let $D$ be the set of the values of $d$. Since $\Gamma$ is amenable, there is a finite set $L\subseteq\Gamma$, not empty, such that
$|L\mathbin{\triangle}a^{-1}kaL|\leq\eta|L|$ for all $a\in D$ and $k\in T$. Let $\varepsilon'>0$ be so small that
$2|D||L||K_F|^{1/2}\varepsilon'<\eta\,\mu(A)$ for all $A\in\mathcal{T}$ with $\mu(A)>0$. By {prf:ref}`lem-enlarging-admissible-relations`(1)
there is an admissible relation $P\supseteq F$ with $\int|[x]_P|^{-1/2}d\mu(x)<\varepsilon'$ and $\mu(\{x:gx\mathrel Px\})>1-\eta$ for $g\in
G_0$. The measure $\mu$ is atomless ({prf:ref}`prop-strictly-free-part-of-an-action`(1)), and the classes of $F$ have at most $|K_F|$
points. Let $r$ be the map of {prf:ref}`lem-independent-labels`, with $M=|K_F|$. Then (1) holds because $r$ is constant on the classes of
$F$, and (2) is the first part of that lemma. Let $A$ and $k$ be as in (3), and let $A_0$ and $\theta$ be as in the second part of the
lemma. Then $\mu(A_0)>(1-2\eta)\mu(A)$. Every $x\in A_0$ has exactly one $g\in K_P$ with $\theta(x)=gx$. The set $K_P$ is finite. For the
elements $g_1,\dots,g_n$ of $K_P$ the sets $A_i=\{x\in A_0:\theta(x)=g_ix\}$ have the properties in (3), because $\theta$ is injective.
:::

(sec-generic-cocycles-and-labels)=
## Generic cocycles

:::{prf:lemma} Returns of the generic cocycle
:label: lem-generic-returns

Let $G$ be a countably infinite group with a strictly free hyperfinite action on $(X,\mu)$ as in
{prf:ref}`def-strictly-free-hyperfinite-action`, and let $\Gamma$ be a countable amenable group. The set of the cocycles in
$Z^1(G,X;\Gamma)$ that have the return property is comeagre.
:::

:::{prf:proof}
Let $\mathcal{D}$ be a countable dense algebra of Borel sets. For $A\in\mathcal{D}$ with $\mu(A)>0$ and $k\in\Gamma$ let $O_{A,k}$ be the
set of the cocycles $c$ for which there are different elements $g_1,\dots,g_n$ of $G$ and disjoint Borel sets $A_1,\dots,A_n\subseteq A$
such that $g_1A_1,\dots,g_nA_n$ are disjoint subsets of $A$, $c(g_i,x)=k$ for almost every $x\in A_i$, and $\sum_i\mu(A_i)>\frac12\mu(A)$.
By {prf:ref}`lem-returns-on-a-dense-family` every cocycle in the intersection of these countably many sets has the return property. So it
suffices to show that $O_{A,k}$ is open and dense ({prf:ref}`prop-comeagre`).

Let $c\in O_{A,k}$ with $g_i$ and $A_i$ as above, and let $\varepsilon=\sum_i\mu(A_i)-\frac12\mu(A)$. If $\mu(\{x:c'(g_i,x)\neq
c(g_i,x)\})<\varepsilon/n$ for $i=1,\dots,n$, then the sets $\{x\in A_i:c'(g_i,x)=k\}$ show that $c'\in O_{A,k}$. So $O_{A,k}$ is open.

Let $c_0$ be a strict cocycle, let $G_0\subseteq G$ be finite, and let $\varepsilon>0$. By {prf:ref}`lem-enlarging-admissible-relations`(2)
there are an admissible relation $F$ and a Borel map $d$ with finitely many values such that $c_0(g,x)=d(gx)d(x)^{-1}$ if $gx\mathrel Fx$,
and $\mu(\{x:gx\mathrel Fx\})>1-\varepsilon$ for $g\in G_0$. We apply {prf:ref}`lem-coboundaries-with-almost-invariant-labels` with
$\mathcal{T}=\{A\}$, $T=\{k\}$, and $\eta=\frac18$. The coboundary $c(g,x)=d'(gx)d'(x)^{-1}$ agrees with $c_0$ if $gx\mathrel Fx$, and so
$\mu(\{x:c(g,x)\neq c_0(g,x)\})<\varepsilon$ for $g\in G_0$. By part (3) of the lemma $c\in O_{A,k}$. So $O_{A,k}$ is dense.
:::

:::{prf:lemma} Label distributions of the generic cocycle
:label: lem-generic-label-estimate

Let $G$ be a countably infinite group with a strictly free hyperfinite action on $(X,\mu)$ as in
{prf:ref}`def-strictly-free-hyperfinite-action`, let $\Gamma$ be a countable amenable group, and let $\mathcal{D}$ be a countable family of
Borel subsets of $X$. Let $q\geq1$, and for $1\leq i\leq q$ let $p_1^{(i)},p_2^{(i)},\dots$ be a sequence in $\mathbb{C}[G]$ with

$$
\lim_{j\to\infty}p_j^{(i)}(g)=0\qquad\text{for every }g\in G.
$$

Then there is a comeagre set of cocycles $c\in Z^1(G,X;\Gamma)$ for which there are numbers $j_1<j_2<\cdots$ such that, for all
$A,B\in\mathcal{D}$, $k\in\Gamma$, and $1\leq i\leq q$,

$$
\lim_{n\to\infty}\bigl\|M_c(p_{j_n}^{(i)};A,B)*(\delta_e-\delta_k)\bigr\|_1=0.
$$ (eq-label-estimate-along-a-subsequence)

If $\mathcal{D}$ is dense and the numbers $\|p_j^{(i)}\|_1$ are bounded, then {eq}`eq-label-estimate-along-a-subsequence` holds for these
$c$ and $j_n$ and for all Borel sets $A,B\subseteq X$, $k\in\Gamma$, and $1\leq i\leq q$.
:::

:::{prf:proof}
Let $\mathcal{D}_1\subseteq\mathcal{D}_2\subseteq\cdots$ and $\Gamma_1\subseteq\Gamma_2\subseteq\cdots$ be finite sets with the unions
$\mathcal{D}$ and $\Gamma$. For $n\geq1$ let $O_n$ be the set of the cocycles $c$ for which there is $j\geq n$ with

$$
\bigl\|M_c(p_j^{(i)};A,B)*(\delta_e-\delta_k)\bigr\|_1<\frac1n\qquad\text{for all }A,B\in\mathcal{D}_n,\ k\in\Gamma_n,\text{ and }1\leq i\leq q.
$$

The set $O_n$ is open, because $c\mapsto M_c(p;A,B)$ is continuous ({prf:ref}`prop-matrix-coefficients-and-labels`(2)). We show that it is
dense. Let $c_0$ be a strict cocycle, let $G_0\subseteq G$ be finite, and let $\varepsilon>0$. Let $F$ and $d$ be as in
{prf:ref}`lem-enlarging-admissible-relations`(2) for $c_0$, $G_0$, and $\varepsilon$. The set $K_F$ is finite. So there is $j\geq n$ with

$$
2\sum_{g\in K_F}|p_j^{(i)}(g)|<\frac1{4n}\qquad(1\leq i\leq q).
$$

Let $C=1+\max_i\|p_j^{(i)}\|_1$ and $\eta=1/(8Cn)$. We apply {prf:ref}`lem-coboundaries-with-almost-invariant-labels` with
$\mathcal{T}=\mathcal{D}_n$, $T=\Gamma_n$, this number $\eta$, and a finite set that contains all $g$ with $p_j^{(i)}(g)\neq0$ for some $i$
in the place of $G_0$. Let $P$ and $d'$ be as there, and let $c(g,x)=d'(gx)d'(x)^{-1}$. By part (1) of the lemma, $c$ agrees with $c_0$ if
$gx\mathrel Fx$, and so $\mu(\{x:c(g,x)\neq c_0(g,x)\})<\varepsilon$ for $g\in G_0$.

Let $p$ be one of the elements $p_j^{(i)}$, and let $A,B\in\mathcal{D}_n$ and $k\in\Gamma_n$. We divide $M_c(p;A,B)$ into three parts,
according to whether $gx\mathrel Fx$; or $gx\mathrel Px$, but not $gx\mathrel Fx$; or not $gx\mathrel Px$. In the first part only the
elements $g\in K_F$ contribute, and so the defect of this part is at most $2\sum_{g\in K_F}|p(g)|<\frac1{4n}$. The defect of the second part
is at most $\sum_g|p(g)|\eta\leq C\eta$ by {prf:ref}`lem-coboundaries-with-almost-invariant-labels`(2). The third part has at most the norm
$\sum_g|p(g)|\eta$, and so its defect is at most $2C\eta$. The sum is less than $\frac1{4n}+3C\eta=\frac1{4n}+\frac3{8n}<\frac1n$. So $c\in
O_n$, and $O_n$ is dense.

By {prf:ref}`prop-comeagre` the set $\bigcap_nO_n$ is comeagre. Let $c$ belong to it. We choose $j_1<j_2<\cdots$ one after another: given
$j_{l-1}$, let $n=\max(l,j_{l-1}+1)$, with $j_0=0$, and let $j_l\geq n$ be a number $j$ as in the definition of $O_n$. For
$A,B\in\mathcal{D}_l$ and $k\in\Gamma_l$ the defects of $M_c(p_{j_l}^{(i)};A,B)$ under $k$ are then less than $\frac1l$. This proves
{eq}`eq-label-estimate-along-a-subsequence`. The last statement is {prf:ref}`prop-rules-for-label-distributions`(2).
:::

The norms $\|p_j^{(i)}\|_1$ in {prf:ref}`lem-generic-label-estimate` need not be bounded for the first statement, and
{prf:ref}`thm-recovery-of-the-base-of-a-skew-product` applies it to a sequence for which no bound is assumed. The numbers $j_n$ depend on
$c$, but not on $A$, $B$, $k$, and $i$.

(sec-cocycle-with-invariant-label-distributions)=
## A cocycle with asymptotically invariant label distributions

The estimate in {prf:ref}`lem-generic-label-estimate` concerns a subsequence, and the example of the finitary permutations below shows that
the generic cocycle can fail to have asymptotically invariant label distributions ({prf:ref}`ex-fc-centre-and-generic-cocycles`). A cocycle
that has them can be constructed directly.

:::{prf:theorem} Existence of cocycles with asymptotically invariant label distributions
:label: thm-cocycle-with-all-directions-estimate

Let $G$ be a countably infinite group with a strictly free hyperfinite action on $(X,\mu)$ as in
{prf:ref}`def-strictly-free-hyperfinite-action`, and let $\Gamma$ be a countable amenable group. Let $q\geq1$, and for $1\leq i\leq q$ let
$p_1^{(i)},p_2^{(i)},\dots$ be a sequence in $\mathbb{C}[G]$ with $\lim_jp_j^{(i)}(g)=0$ for every $g\in G$. Let $\mathcal{D}$ be a
countable family of Borel subsets of $X$. Then there is a strict cocycle $c$ with values in $\Gamma$ with the following properties.

1. The cocycle $c$ has the return property.
1. It has asymptotically invariant label distributions: for all Borel sets $A,B\subseteq X$ and every $k\in\Gamma$ the function
   $g\mapsto\|M_c(\delta_g;A,B)*(\delta_e-\delta_k)\|_1$ vanishes at infinity.
1. There are numbers $j_1<j_2<\cdots$ such that, for all $A,B\in\mathcal{D}$, $k\in\Gamma$, and $1\leq i\leq q$,

   $$
     \lim_{n\to\infty}\bigl\|M_c(p_{j_n}^{(i)};A,B)*(\delta_e-\delta_k)\bigr\|_1=0.
   $$

Moreover, the cocycles with the properties (1) and (2) form a dense subset of $Z^1(G,X;\Gamma)$.
:::

:::{prf:proof}
*The construction.* We may enlarge $\mathcal{D}$ and assume that it is a countable dense algebra of Borel sets. Let
$\mathcal{D}_1\subseteq\mathcal{D}_2\subseteq\cdots$ and $\Gamma_1\subseteq\Gamma_2\subseteq\cdots$ and $G_1\subseteq G_2\subseteq\cdots$ be
finite sets with the unions $\mathcal{D}$, $\Gamma$, and $G$. Fix an exhaustion of the orbit equivalence relation $E$. We define admissible
relations $F_0\subseteq F_1\subseteq\cdots$, Borel maps $d_n\colon X\to\Gamma$ with finitely many values, and numbers $j_n$ and $\eta_n$.
Let $F_0$ be the relation of equality, let $d_0$ be constant with the value $e$, and let $j_0=0$ and $\eta_0=\frac18$. Let $n\geq1$, and
suppose that $F_{n-1}$ and $d_{n-1}$ are given. Let $K_{n-1}$ be the finite set of the displacements of $F_{n-1}$. We choose

- (a) a number $j_n>j_{n-1}$ with $2\sum_{g\in K_{n-1}}|p_{j_n}^{(i)}(g)|<2^{-n}$ for $1\leq i\leq q$;
- (b) a number $\eta_n$ with $0<\eta_n<\min(\eta_{n-1},2^{-n})$ and $\eta_n\|p_{j_n}^{(i)}\|_1<2^{-n}$ for $1\leq i\leq q$;
- (c) the relation $F_n=P\supseteq F_{n-1}$ and the map $r_n=r$ of {prf:ref}`lem-coboundaries-with-almost-invariant-labels` for $F_{n-1}$,
  $d_{n-1}$, $\mathcal{T}=\mathcal{D}_n$, $T=\Gamma_n$, $G_0=G_n$, and $\eta=\eta_n$, and the map $d_n=d_{n-1}r_n$.

By part (1) of the lemma, $d_n(y)d_n(x)^{-1}=d_{n-1}(y)d_{n-1}(x)^{-1}$ if $y\mathrel{F_{n-1}}x$. So there is a Borel map $\widetilde c$ on
$F_\infty=\bigcup_nF_n$ with $\widetilde c(y,x)=d_n(y)d_n(x)^{-1}$ for $y\mathrel{F_n}x$, and $\widetilde c(z,x)=\widetilde c(z,y)\widetilde
c(y,x)$ for points of the same class of $F_\infty$. Let $X_0$ be the set of the points $x$ with $gx\mathrel{F_\infty}x$ for all $g\in G$.
Since $\mu(\{x:gx\mathrel{F_n}x\})>1-2^{-n}$ for $g\in G_n$, we have $\mu(X_0)=1$. The set $X_0$ consists of the $x$ whose classes for
$F_\infty$ and $E$ agree, and so it is invariant under $G$. Let $c(g,x)=\widetilde c(gx,x)$ for $x\in X_0$ and $c(g,x)=e$ for $x\notin X_0$.
Then $c$ is a strict cocycle, and for every $g\in G$ and almost every $x\in X$ we have $gx\mathrel{F_\infty}x$, and
$c(g,x)=d_n(gx)d_n(x)^{-1}$ for all $n$ with $gx\mathrel{F_n}x$.

*The estimate for one step.* For $g\in G$, $n\geq1$, and Borel sets $A,B\subseteq X$ let $m_{g,n}$ be the function on $\Gamma$ with

$$
m_{g,n}(h)=\mu(\{x\in A:gx\in B,\ gx\mathrel{F_n}x,\text{ not }gx\mathrel{F_{n-1}}x,\text{ and }c(g,x)=h\}),
$$

and let $s_{g,n}$ be the measure of the set of all $x\in X$ with $gx\mathrel{F_n}x$ for which $gx\mathrel{F_{n-1}}x$ does not hold. Then
$\sum_{n\geq1}s_{g,n}\leq1$ for every $g$. By part (2) of {prf:ref}`lem-coboundaries-with-almost-invariant-labels`

$$
\|m_{g,n}*(\delta_e-\delta_k)\|_1\leq\eta_n\,s_{g,n}\qquad\text{for }A,B\in\mathcal{D}_n\text{ and }k\in\Gamma_n.
$$ (eq-defect-of-one-step)

(2) Let $A,B\in\mathcal{D}$, $k\in\Gamma$, and $\varepsilon>0$. Choose $n$ with $A,B\in\mathcal{D}_n$, $k\in\Gamma_n$, and
$\eta_n<\varepsilon$. Let $g\in G\setminus K_n$. Then $gx\mathrel{F_l}x$ holds for no $x$ and no $l\leq n$, but $gx\mathrel{F_\infty}x$ for
almost every $x$. So $M_c(\delta_g;A,B)=\sum_{l>n}m_{g,l}$. By {eq}`eq-defect-of-one-step` its defect under $k$ is at most
$\sum_{l>n}\eta_ls_{g,l}\leq\eta_n<\varepsilon$. So the function in (2) vanishes at infinity for $A,B\in\mathcal{D}$, and by
{prf:ref}`prop-rules-for-label-distributions`(2) for all Borel sets.

(3) Let $A,B\in\mathcal{D}_n$, let $k\in\Gamma_n$, and let $p=p_{j_n}^{(i)}$. We divide $M_c(p;A,B)$ into the part of the pairs $(g,x)$ with
$gx\mathrel{F_{n-1}}x$ and the parts $\sum_gp(g)m_{g,l}$ with $l\geq n$. In the first part only the elements $g\in K_{n-1}$ contribute, and
so its defect is less than $2^{-n}$ by (a). The sets $A$ and $B$ belong to $\mathcal{D}_l$ and $k$ belongs to $\Gamma_l$ for all $l\geq n$.
So by {eq}`eq-defect-of-one-step` the defect of the sum of the other parts is at most

$$
\sum_{g\in G}|p(g)|\sum_{l\geq n}\eta_ls_{g,l}\leq\eta_n\|p\|_1<2^{-n}.
$$

Hence $\|M_c(p_{j_n}^{(i)};A,B)*(\delta_e-\delta_k)\|_1<2^{1-n}$ for all sufficiently large $n$ if $A,B\in\mathcal{D}$ and $k\in\Gamma$ are
given.

(1) Let $A\in\mathcal{D}$ with $\mu(A)>0$, let $k\in\Gamma$, and choose $n$ with $A\in\mathcal{D}_n$ and $k\in\Gamma_n$. By part (3) of
{prf:ref}`lem-coboundaries-with-almost-invariant-labels` there are different elements $g_1,\dots,g_l$ of $G$ and disjoint Borel sets
$A_1,\dots,A_l\subseteq A$ such that $g_1A_1,\dots,g_lA_l$ are disjoint subsets of $A$, $g_ix\mathrel{F_n}x$ and $d_n(g_ix)d_n(x)^{-1}=k$
for $x\in A_i$, and $\sum_i\mu(A_i)>(1-2\eta_n)\mu(A)>\frac12\mu(A)$. For almost every $x\in A_i$ this means that $c(g_i,x)=k$. So $c$ has
the return property by {prf:ref}`lem-returns-on-a-dense-family`.

*Density.* The properties (1) and (2) pass to all cocycles that are cohomologous to $c$
({prf:ref}`prop-label-distributions-of-cohomologous-cocycles`), and these are dense in $Z^1(G,X;\Gamma)$
({prf:ref}`prop-approximation-by-coboundaries`(3)).
:::

By {prf:ref}`prop-strictly-free-part-of-an-action` there are cocycles with the properties in
{prf:ref}`thm-cocycle-with-all-directions-estimate` for every action of a countably infinite amenable group on a standard Borel space by
Borel maps that preserve a probability measure, if the fixed points of every $g\neq e$ form a null set. The action need not be ergodic.

(sec-skew-products-by-labels)=
## Skew products and their bases

:::{prf:proposition} Twisted representations
:label: prop-twisted-representations-and-label-distributions

Let a countable group $G$ act on a probability space $(X,\mu)$ by automorphisms, let $c$ be a cocycle with values in a countable group
$\Gamma$, and let $\mathcal{D}$ be a dense family of measurable subsets of $X$. Let $\tau$ be a unitary representation of $\Gamma$ on a
Hilbert space $H$ in which only the vector $0$ is invariant, and let $V_\tau$ be the representation of $G$ on $L^2(\mu;H)$ twisted by $c$
and $\tau$, that is, $(V_\tau(g)f)(gx)=\tau(c(g,x))f(x)$.

1. Let $p_1,p_2,\dots$ be a sequence in $\mathbb{C}[G]$ with $\sup_n\|V_\tau(p_n)\|<\infty$ and with
   $\|M_c(p_n;A,B)*(\delta_e-\delta_k)\|_1\to0$ for all $A,B\in\mathcal{D}$ and $k\in\Gamma$. Then $V_\tau(p_n)\to0$ in the weak operator
   topology.
1. Let $a_1,a_2,\dots$ be a sequence in $\mathbb{C}[G]$ such that the sequence $p_n=a_n^{*}*a_n$ satisfies the hypotheses of (1). Then
   $V_\tau(a_n)\to0$ in the strong operator topology.
1. If $c$ has asymptotically invariant label distributions, then $V_\tau$ is a mixing representation, that is, all functions
   $g\mapsto\langle V_\tau(g)f,f'\rangle$ with $f,f'\in L^2(\mu;H)$ vanish at infinity.
:::

:::{prf:proof}
By {prf:ref}`prop-matrix-coefficients-and-labels`(5) the vectors $1_A\otimes(v-\tau(k)v)$ with $A\in\mathcal{D}$, $v\in H$, and $k\in\Gamma$
span a dense subspace of $L^2(\mu;H)$. By part (4) of that proposition, for $p\in\mathbb{C}[G]$, $A,B\in\mathcal{D}$, $v,w\in H$, and
$k\in\Gamma$,

$$
|\langle V_\tau(p)(1_A\otimes(v-\tau(k)v)),1_B\otimes w\rangle|\leq\|M_c(p;A,B)*(\delta_e-\delta_k)\|_1\,\|v\|\,\|w\|.
$$ (eq-coefficients-and-defects)

(1) By {eq}`eq-coefficients-and-defects` the numbers $\langle V_\tau(p_n)f,f'\rangle$ tend to $0$ if $f$ and $f'$ are linear combinations of
the vectors $1_A\otimes(v-\tau(k)v)$. These linear combinations are dense, and the operators $V_\tau(p_n)$ are uniformly bounded. So the
numbers tend to $0$ for all $f,f'\in L^2(\mu;H)$.

(2) We have $\|V_\tau(a_n)f\|^2=\langle V_\tau(a_n)^{*}V_\tau(a_n)f,f\rangle=\langle V_\tau(p_n)f,f\rangle\to0$ for every $f$.

(3) By {eq}`eq-coefficients-and-defects` with $p=\delta_g$ the function $g\mapsto\langle V_\tau(g)f,f'\rangle$ vanishes at infinity if $f$
and $f'$ are among the vectors $1_A\otimes(v-\tau(k)v)$. By {prf:ref}`lem-coefficients-that-vanish-at-infinity`, applied first to $f$ and
then to $f'$, this holds for all $f$ and $f'$.
:::

:::{prf:proposition} Mixing of skew products
:label: prop-mixing-of-skew-products-by-label-distributions

Let a countable group $G$ act on a probability space $(X,\mu)$ by automorphisms, let $c$ be a strict cocycle with values in a countable
group $\Gamma$, and let $\Gamma$ act on a probability space $(Y,\nu)$ by automorphisms such that this action is ergodic.

1. If the action on $X$ is mixing and $c$ has asymptotically invariant label distributions, then the skew product $g(x,y)=(gx,c(g,x)y)$ is
   mixing for $\mu\otimes\nu$.
1. Let $\pi$ be the Koopman representation of the action on $X$, let $\mathcal{D}$ be a dense family of measurable subsets of $X$, and let
   $(g_n)$ be a sequence in $G$ with $\langle\pi(g_n)f,f'\rangle\to0$ for all $f,f'\in L^2_0(\mu)$ and
   $\|M_c(\delta_{g_n};A,B)*(\delta_e-\delta_k)\|_1\to0$ for all $A,B\in\mathcal{D}$ and $k\in\Gamma$. Then the skew product is weakly
   mixing.
:::

:::{prf:proof}
By {prf:ref}`prop-twisted-representation-of-a-skew-product`(3) the space of the functions in $L^2(\mu\otimes\nu)$ with the integral $0$ is
the orthogonal sum of $L^2_0(\mu)$ and $L^2(\mu;L^2_0(\nu))$. Both are invariant under the Koopman representation of the skew product, which
is $\pi$ on the first summand and $V_{\kappa_0}$ on the second, where $\kappa_0$ is the Koopman representation of $\Gamma$ on $L^2_0(\nu)$.
Since the action on $Y$ is ergodic, only the constant functions in $L^2(\nu)$ are invariant ({prf:ref}`thm-ergodicity-and-fixed-vectors`),
and so only the vector $0$ is invariant for $\kappa_0$.

(1) The coefficients of $\pi$ on $L^2_0(\mu)$ vanish at infinity by {prf:ref}`prop-mixing-by-koopman-coefficients`, and those of
$V_{\kappa_0}$ by {prf:ref}`prop-twisted-representations-and-label-distributions`(3). So the coefficients of the sum vanish at infinity, and
the skew product is mixing by {prf:ref}`prop-mixing-by-koopman-coefficients`.

(2) The operators $V_{\kappa_0}(g_n)$ are unitary. So they tend to $0$ in the weak operator topology by
{prf:ref}`prop-twisted-representations-and-label-distributions`(1). Hence the Koopman operators of $g_n$ for the skew product tend to $0$
weakly on the space of the functions with the integral $0$, and the skew product is weakly mixing by
{prf:ref}`prop-weak-mixing-by-koopman-operators`(1).
:::

{prf:ref}`prop-mixing-of-skew-products-by-label-distributions` asks nothing but ergodicity of the action on $Y$. For $\Gamma=\mathbb{Z}$
this can be, for example, an ergodic rotation of the circle, which is not weakly mixing.

:::{prf:theorem} Recovering the base of a skew product
:label: thm-recovery-of-the-base-of-a-skew-product

Let $G$ be a countably infinite group, and let the action of $G$ on the standard Borel space $X$ with the probability measure $\mu$, the
space $H_1\subseteq L^2_0(\mu)$, the representation $\sigma$ on $H_1$, and the elements $a_j$ and $p_j=a_j^{*}*a_j$ of $\mathbb{C}[G]$ be as
in {prf:ref}`cor-mixing-gaussian-action-disjoint-from-the-regular-representation`, where $X$ is called $B$. For a cocycle $c$ over this
action with values in a countable group $\Gamma$ consider the following condition: there are a dense family $\mathcal{D}$ of Borel subsets
of $X$ and numbers $j_1<j_2<\cdots$ such that

$$
\lim_{n\to\infty}\|M_c(p_{j_n};A,B)*(\delta_e-\delta_k)\|_1=0\qquad\text{for all }A,B\in\mathcal{D}\text{ and }k\in\Gamma.
$$ (eq-condition-for-the-recovery-of-the-base)

1. Let $c$ satisfy {eq}`eq-condition-for-the-recovery-of-the-base`, and let $\tau$ be a unitary representation of $\Gamma$ in which only the
   vector $0$ is invariant. Then $V_\tau(a_{j_n})\to0$ in the strong operator topology, and $V_\tau$ is disjoint from $\sigma$.
1. Let $c$ and $c'$ be strict cocycles over the action on $X$ with values in the countable groups $\Gamma$ and $\Gamma'$ that satisfy
   {eq}`eq-condition-for-the-recovery-of-the-base`, each with its own family and its own numbers. Let $\Gamma$ and $\Gamma'$ act ergodically
   by automorphisms on the probability spaces $(Y,\nu)$ and $(Y',\nu')$. Then for every isomorphism modulo null sets $\psi\colon X\times
   Y\to X\times Y'$ from the skew product by $c$ to the skew product by $c'$ there is an isomorphism modulo null sets $R\colon X\to X$ of
   the action on $X$ with itself such that the first coordinate of $\psi(x,y)$ is $R(x)$ for almost every $(x,y)$.
1. Let $G$ and $\Gamma$ be amenable. The cocycles $c\in Z^1(G,X;\Gamma)$ with the following properties form a comeagre set: $c$ has the
   return property, $c$ satisfies {eq}`eq-condition-for-the-recovery-of-the-base`, and for every ergodic action of $\Gamma$ on a probability
   space $(Y,\nu)$ by automorphisms the skew product by a strict cocycle identified with $c$ is weakly mixing, and the fixed points of every
   $g\neq e$ form a null set in it.
1. Let $G$ and $\Gamma$ be amenable. There is a strict cocycle $c$ with values in $\Gamma$ that has the return property and asymptotically
   invariant label distributions and satisfies {eq}`eq-condition-for-the-recovery-of-the-base`. For every ergodic action of $\Gamma$ on a
   probability space $(Y,\nu)$ by automorphisms the skew product by $c$ is mixing, and the fixed points of every $g\neq e$ form a null set
   in it.
:::

:::{prf:proof}
(1) We have $\|V_\tau(p_j)\|\leq1$ for every $j$ by {prf:ref}`cor-mixing-gaussian-action-disjoint-from-the-regular-representation`(4). So
$V_\tau(a_{j_n})\to0$ strongly by {prf:ref}`prop-twisted-representations-and-label-distributions`(2). Let $J\colon H_1\to L^2(\mu;H)$ be an
intertwiner from $\sigma$ to $V_\tau$, where $H$ is the space of $\tau$. Then $J\sigma(a)=V_\tau(a)J$ for every $a\in\mathbb{C}[G]$. Since
$\sigma(a_j)\to1$ strongly, for every $\xi\in H_1$

$$
J\xi=\lim_{n\to\infty}J\sigma(a_{j_n})\xi=\lim_{n\to\infty}V_\tau(a_{j_n})J\xi=0.
$$

So the only intertwiner is $0$, and the representations are disjoint ({prf:ref}`prop-disjoint-representations`(2)).

(2) Let $\kappa_0$ and $\kappa_0'$ be the Koopman representations of $\Gamma$ on $L^2_0(\nu)$ and of $\Gamma'$ on $L^2_0(\nu')$. Only the
vector $0$ is invariant for them, because the actions are ergodic ({prf:ref}`thm-ergodicity-and-fixed-vectors`). By
{prf:ref}`prop-twisted-representation-of-a-skew-product`(3) the Koopman representation of the skew product by $c$ is equivalent to
$V_{\kappa_0}$ on the orthogonal complement of the space of the functions of $x$ alone, and so $\sigma$ is disjoint from it by (1). The same
holds for $c'$. The space $H_1$ generates the Borel sets of $X$ modulo null sets. So
{prf:ref}`prop-recovering-a-factor-from-a-disjoint-subspace`(4), applied to the group $G$, to the projections $X\times Y\to X$ and $X\times
Y'\to X$, and to $S=S'=H_1$, gives $R$.

(3) By {prf:ref}`cor-mixing-gaussian-action-disjoint-from-the-regular-representation`(1) and {prf:ref}`prop-strictly-free-part-of-an-action`
we may replace $X$ by an invariant Borel set of measure $1$ on which the action is strictly free and hyperfinite. Let $(g_j)$ be a sequence
in $G$ that tends to infinity, and let $\mathcal{D}$ be a countable dense algebra of Borel sets. We have $\sup_g|p_j(g)|\to0$, and
$\delta_{g_j}(g)=0$ for every $g\in G$ and all large $j$. So {prf:ref}`lem-generic-label-estimate` applies to the two sequences $(p_j)$ and
$(\delta_{g_j})$. By this lemma, {prf:ref}`lem-generic-returns`, and {prf:ref}`prop-comeagre` there is a comeagre set of cocycles $c$ that
have the return property and for which there are $j_1<j_2<\cdots$ such that {eq}`eq-condition-for-the-recovery-of-the-base` and
$\|M_c(\delta_{g_{j_n}};A,B)*(\delta_e-\delta_k)\|_1\to0$ hold for all $A,B\in\mathcal{D}$ and $k\in\Gamma$. The action on $X$ is mixing,
and the sequence $(g_{j_n})$ tends to infinity. So $\langle\pi(g_{j_n})f,f'\rangle\to0$ for $f,f'\in L^2_0(\mu)$
({prf:ref}`prop-mixing-by-koopman-coefficients`), and {prf:ref}`prop-mixing-of-skew-products-by-label-distributions`(2) shows that the skew
products are weakly mixing. The statement on the fixed points is {prf:ref}`prop-skew-product-preserves-the-measure`(2).

(4) After the same replacement of $X$ we apply {prf:ref}`thm-cocycle-with-all-directions-estimate` to the sequence $(p_j)$ and to a
countable dense algebra $\mathcal{D}$. Then {prf:ref}`prop-mixing-of-skew-products-by-label-distributions`(1) and
{prf:ref}`prop-skew-product-preserves-the-measure`(2) give the last statement.
:::

In parts (3) and (4) of {prf:ref}`thm-recovery-of-the-base-of-a-skew-product` the cocycle is chosen first, and it serves for all ergodic
actions of $\Gamma$ at once.

:::{prf:proposition} Recovering the action on the fibre
:label: prop-recovery-of-the-fibre-group

Let a countable group $G$ act on the standard Borel spaces $X_1$ and $X_2$ by Borel maps that preserve the probability measures $\mu_1$ and
$\mu_2$. For $i\in\{1,2\}$ let $c_i$ be a strict cocycle of the action on $X_i$ with values in the countable group $\Gamma_i$ that has the
return property, let $\Gamma_i$ act on a standard Borel space $Y_i$ by Borel maps that preserve the probability measure $\nu_i$, and let
$\rho_i\colon\Gamma_i\to\operatorname{Aut}(Y_i,\nu_i)$ be the corresponding homomorphism. Let $\psi\colon X_1\times Y_1\to X_2\times Y_2$ be
an isomorphism modulo null sets from the skew product by $c_1$ to the skew product by $c_2$ that has the form

$$
\psi(x,y)=(R(x),\Phi(x)y)\qquad\text{for almost every }(x,y),
$$

with $R\in\operatorname{Iso}(X_1,X_2)$ and a measurable map $\Phi\colon X_1\to\operatorname{Iso}(Y_1,Y_2)$. Let
$\varphi\in\operatorname{Iso}(Y_1,Y_2)$ be a point of the support of the image of $\mu_1$ under $\Phi$, for the weak topology of the Polish
space $\operatorname{Iso}(Y_1,Y_2)$. Such points exist.

1. We have $\varphi\rho_1(\Gamma_1)\varphi^{-1}\subseteq\overline{\rho_2(\Gamma_2)}$ and
   $\varphi^{-1}\rho_2(\Gamma_2)\varphi\subseteq\overline{\rho_1(\Gamma_1)}$, with closures in the weak topologies of
   $\operatorname{Aut}(Y_2,\nu_2)$ and $\operatorname{Aut}(Y_1,\nu_1)$.
1. If $\rho_1$ and $\rho_2$ are injective and their images are closed, then there is exactly one isomorphism of groups
   $\theta\colon\Gamma_1\to\Gamma_2$ with

   $$
     \varphi\,\rho_1(k)\,\varphi^{-1}=\rho_2(\theta(k))\qquad(k\in\Gamma_1).
   $$
:::

:::{prf:proof}
Write $g(x,y)=(gx,\rho_i(c_i(g,x))y)$ for the skew products. Let $g\in G$. We have $\psi(g(x,y))=g\psi(x,y)$ for almost every $(x,y)$, that
is,

$$
\bigl(R(gx),\Phi(gx)\rho_1(c_1(g,x))y\bigr)=\bigl(gR(x),\rho_2(c_2(g,R(x)))\Phi(x)y\bigr)
$$

for almost every $(x,y)$, because $g$ preserves null sets. Here $(x,y)\mapsto\Phi(x)y$ stands for a measurable choice of representatives
({prf:ref}`lem-evaluation-has-a-borel-version`). By {prf:ref}`thm-tonelli` the equation holds for almost every $x$ and, given $x$, for
almost every $y$. So there is a set $X_1'\subseteq X_1$ of measure $1$ such that for all $x\in X_1'$ and $g\in G$ we have $R(gx)=gR(x)$ and,
in $\operatorname{Iso}(Y_1,Y_2)$,

$$
\Phi(gx)\,\rho_1(c_1(g,x))=\rho_2(c_2(g,R(x)))\,\Phi(x).
$$ (eq-field-of-isomorphisms)

The space $\operatorname{Iso}(Y_1,Y_2)$ is Polish. So the support of the image of $\mu_1$ is not empty
({prf:ref}`prop-locally-finite-measures`(3)), and the point $\varphi$ of the support has a basis $W_1\supseteq W_2\supseteq\cdots$ of open
neighbourhoods. The sets $D_n=\Phi^{-1}(W_n)$ satisfy $\mu_1(D_n)>0$.

(1) Let $k\in\Gamma_1$. By the return property of $c_1$ there are, for every $n$, an element $g_n\in G$ and a point $x_n\in X_1'\cap D_n$
with $g_nx_n\in D_n$ and $c_1(g_n,x_n)=k$. By {eq}`eq-field-of-isomorphisms`

$$
\Phi(g_nx_n)\,\rho_1(k)\,\Phi(x_n)^{-1}\in\rho_2(\Gamma_2).
$$

Since $\Phi(g_nx_n)\to\varphi$ and $\Phi(x_n)\to\varphi$, and since composition and inversion are continuous
({prf:ref}`thm-automorphism-group-is-polish`(2)), the left side tends to $\varphi\rho_1(k)\varphi^{-1}$, which therefore belongs to the
closure of $\rho_2(\Gamma_2)$.

Let $k\in\Gamma_2$, and let $D_n'=\{u\in X_2:R^{-1}(u)\in D_n\}$, which has the measure $\mu_2(D_n')=\mu_1(D_n)>0$. By the return property
of $c_2$ there is $g_n\in G$ such that the set of the $u\in D_n'$ with $g_nu\in D_n'$ and $c_2(g_n,u)=k$ has positive measure. Since $R$
preserves the measure and $R^{-1}(g_nR(x))=g_nx$ for almost every $x$, there is a point $x_n\in X_1'\cap D_n$ with $g_nx_n\in D_n$ and
$c_2(g_n,R(x_n))=k$. By {eq}`eq-field-of-isomorphisms`

$$
\Phi(g_nx_n)^{-1}\,\rho_2(k)\,\Phi(x_n)\in\rho_1(\Gamma_1),
$$

and the left side tends to $\varphi^{-1}\rho_2(k)\varphi$.

(2) By (1) the map $k\mapsto\varphi\rho_1(k)\varphi^{-1}$ is an injective homomorphism from $\Gamma_1$ into $\rho_2(\Gamma_2)$. It is onto
$\rho_2(\Gamma_2)$, because $\varphi^{-1}\rho_2(\Gamma_2)\varphi\subseteq\rho_1(\Gamma_1)$. So
$\theta(k)=\rho_2^{-1}(\varphi\rho_1(k)\varphi^{-1})$ defines the desired isomorphism, and it is the only one since $\rho_2$ is injective.
:::

On standard Borel spaces every isomorphism that carries the base to the base has the form that {prf:ref}`prop-recovery-of-the-fibre-group`
assumes ({prf:ref}`prop-conjugacy-over-a-factor`(2)).

:::{prf:corollary} Skew products determine the action on the fibre
:label: cor-skew-products-determine-the-fibre-action

Let $G$ be a countably infinite group with the action on $(X,\mu)$ of {prf:ref}`thm-recovery-of-the-base-of-a-skew-product`, let $\Gamma$ be
a countable group, and let $c$ be a strict cocycle with values in $\Gamma$ that has the return property and satisfies
{eq}`eq-condition-for-the-recovery-of-the-base`. For an action $\rho$ of $\Gamma$ on a standard Borel space $Y$ by Borel maps that preserve
a probability measure $\nu$ let $X\ltimes\rho$ be the skew product $g(x,y)=(gx,\rho(c(g,x))y)$ of $G$ on $X\times Y$.

1. Let $\rho_1$ and $\rho_2$ be ergodic actions of $\Gamma$ of this kind on $(Y_1,\nu_1)$ and $(Y_2,\nu_2)$ such that the homomorphisms
   $\Gamma\to\operatorname{Aut}(Y_i,\nu_i)$ are injective and have closed images. If $X\ltimes\rho_1$ and $X\ltimes\rho_2$ are isomorphic
   modulo null sets, then there are an automorphism $\theta$ of the group $\Gamma$ and an element $\varphi\in\operatorname{Iso}(Y_1,Y_2)$
   with $\varphi\rho_1(k)\varphi^{-1}=\rho_2(\theta(k))$ for all $k\in\Gamma$.
1. If $\rho_1$ and $\rho_2$ are isomorphic modulo null sets, then so are $X\ltimes\rho_1$ and $X\ltimes\rho_2$.
1. Let $(Y,\nu)$ be a standard Borel space with a probability measure on its Borel sets. The map $\rho\mapsto X\ltimes\rho$ from
   $\operatorname{Act}_\Gamma(Y,\nu)$ to $\operatorname{Act}_G(X\times Y,\mu\otimes\nu)$ is continuous.
:::

:::{prf:proof}
(1) Let $\psi$ be an isomorphism modulo null sets from $X\ltimes\rho_1$ to $X\ltimes\rho_2$. By
{prf:ref}`thm-recovery-of-the-base-of-a-skew-product`(2) there is $R\in\operatorname{Iso}(X,X)$ such that the first coordinate of
$\psi(x,y)$ is $R(x)$ almost everywhere. So $\psi$ carries the class of $A\times Y_1$ to the class of $R(A)\times Y_2$, for every Borel set
$A\subseteq X$, and by {prf:ref}`prop-conjugacy-over-a-factor`(2) it has the form $\psi(x,y)=(R(x),\Phi(x)y)$ almost everywhere, with a
measurable map $\Phi\colon X\to\operatorname{Iso}(Y_1,Y_2)$. Now {prf:ref}`prop-recovery-of-the-fibre-group`(2), with $X_1=X_2=X$ and
$c_1=c_2=c$, gives $\theta$ and $\varphi$.

(2) This is {prf:ref}`prop-factor-maps-of-skew-products`(1).

(3) If two actions $\rho$ and $\rho'$ define the same homomorphism to $\operatorname{Aut}(Y,\nu)$, then $X\ltimes\rho$ and $X\ltimes\rho'$
define the same homomorphism to $\operatorname{Aut}(X\times Y,\mu\otimes\nu)$. So the map is defined. The two spaces are metrisable
({prf:ref}`prop-space-of-actions-of-a-countable-group`(2)). If $\rho_n\to\rho$, then $\nu(\rho_n(h)B\mathbin{\triangle}\rho(h)B)\to0$ for
all $h\in\Gamma$ and all Borel sets $B\subseteq Y$, and {prf:ref}`prop-continuity-of-skew-products-in-the-fibre-map`(2) gives the
convergence of the skew products for every $g\in G$.
:::

If $G$ and $\Gamma$ are amenable, then the generic cocycle has the properties that {prf:ref}`cor-skew-products-determine-the-fibre-action`
assumes, and there is a cocycle with these properties for which all skew products with ergodic actions of $\Gamma$ are mixing
({prf:ref}`thm-recovery-of-the-base-of-a-skew-product`(3) and (4)).

:::{prf:lemma} The kernel of a cocycle with the return property
:label: lem-infinite-kernel-classes

Let $G$ be a countably infinite group with a strictly free action on a standard Borel space $X$ by Borel maps that preserve the probability
measure $\mu$ on the Borel sets of $X$, let $E$ be its orbit equivalence relation, and let $c$ be a strict cocycle with values in a
countable group $\Gamma$ that has the return property. The *kernel* of $c$ is the relation

$$
N_c=\{(gx,x):x\in X,\ g\in G,\ c(g,x)=e\}=\{(y,x)\in E:\widetilde c(y,x)=e\},
$$

where $\widetilde c(gx,x)=c(g,x)$.

1. The kernel is a countable Borel equivalence relation, and it preserves $\mu$. If $E$ is hyperfinite, then $N_c$ is hyperfinite.
1. The class $[x]_{N_c}$ is infinite for almost every $x\in X$.
1. There are Borel sets $X=A_0\supseteq A_1\supseteq A_2\supseteq\cdots$ with $\mu(A_n)\to0$ such that every $A_n$ meets every class of
   $N_c$.
:::

:::{prf:proof}
(1) Since $\widetilde c$ is a cocycle of $E$, the relation $N_c$ is an equivalence relation. It is a Borel subset of $E$, and $E$ preserves
$\mu$. So $N_c$ preserves $\mu$ ({prf:ref}`prop-criteria-for-pmp-equivalence-relations`(1) and (2)). If $E$ is the union of the finite Borel
equivalence relations $E_0\subseteq E_1\subseteq\cdots$, then $N_c$ is the union of the relations $N_c\cap E_n$.

(2) Let $W$ be the set of the points $x$ for which $[x]_{N_c}$ is finite. The set of the $x$ whose class has at least $n$ points is Borel,
because it is the union, over the sets of $n$ elements of $G$, of the sets of the points $x$ with $c(g,x)=e$ for all elements $g$ of the
set. So $W$ is a Borel set, and it is a union of classes of $N_c$. Suppose that $\mu(W)>0$. The relation that agrees with $N_c$ on $W$ and
with equality on $X\setminus W$ is a finite Borel equivalence relation. By {prf:ref}`prop-finite-subrelations-and-transversals`(1) it has a
Borel transversal $Z$. The set $A=Z\cap W$ contains exactly one point of every class of $N_c$ in $W$. So $W$ is contained in the union of
the countably many sets $gA$, and $\mu(A)>0$. By {prf:ref}`prop-returns-outside-finite-sets`, with $k=e$ and $K=\{e\}$, there are $g\neq e$
and $x\in A$ with $gx\in A$ and $c(g,x)=e$. Then $gx$ and $x$ are different points of $A$ in the same class of $N_c$, a contradiction.

(3) This follows from (1), (2), and {prf:ref}`prop-small-complete-sections`(2).
:::

(sec-generic-cocycles-and-the-fc-centre)=
## Generic cocycles and the FC-centre

Whether the generic cocycle has asymptotically invariant label distributions depends on the FC-centre $\mathrm{FC}(G)$, the normal subgroup
of the elements of $G$ with only finitely many conjugates ({prf:ref}`def-fc-centre`). The proof uses three tools.

:::{prf:lemma} Matching along orbits
:label: lem-matching-along-orbits

Let a countable group $G$ act on a standard Borel space $X$ by Borel maps such that the action preserves the probability measure $\mu$ on
the Borel sets of $X$ and is ergodic, and let $A,B\subseteq X$ be Borel sets with $\mu(A)=\mu(B)$. Then there are Borel sets $A'\subseteq A$
and $B'\subseteq B$ with $\mu(A\setminus A')=\mu(B\setminus B')=0$ and a bijective Borel map $\theta\colon A'\to B'$ such that for every
$x\in A'$ there is $g\in G$ with $\theta(x)=gx$.
:::

:::{prf:proof}
Let $g_0,g_1,\dots$ be a sequence that runs over $G$. Let $A_0=A$ and $B_0=B$, and given Borel sets $A_n\subseteq A$ and $B_n\subseteq B$ of
the same measure let

$$
T_n=\{x\in A_n:g_nx\in B_n\},\qquad A_{n+1}=A_n\setminus T_n,\qquad B_{n+1}=B_n\setminus g_nT_n.
$$

The sets $T_n$ are disjoint, and so are the sets $g_nT_n$. Let $A'=\bigcup_nT_n$ and $B'=\bigcup_ng_nT_n$, and let $\theta(x)=g_nx$ for
$x\in T_n$. This is a bijective Borel map from $A'$ onto $B'$, and the sets $A''=A\setminus A'$ and $B''=B\setminus B'$ have the same
measure. Suppose that this measure is positive. The set $\bigcup_ng_nA''$ is invariant and has positive measure. So it is conull, and there
is $n$ with $\mu(g_nA''\cap B'')>0$. Hence there is $x\in A''$ with $g_nx\in B''$. Since $A''\subseteq A_n$ and $B''\subseteq B_n$, we have
$x\in T_n\subseteq A'$, a contradiction.
:::

:::{prf:lemma} Borel colourings of graphs of bounded degree
:label: lem-borel-colouring-of-bounded-degree-graphs

Let $E$ be a countable Borel equivalence relation on a standard Borel space $X$, let $\Theta\subseteq E$ be a symmetric Borel set that
contains no pair $(x,x)$, and let $\Delta\in\mathbb{N}$ be such that for every $x\in X$ there are at most $\Delta$ points $y$ with
$(x,y)\in\Theta$. Then there is a Borel map $\chi\colon X\to\{0,1,\dots,\Delta\}$ with $\chi(x)\neq\chi(y)$ for all $(x,y)\in\Theta$.
:::

:::{prf:proof}
The points $y$ with $(x,y)\in\Theta$ are called the neighbours of $x$. By {prf:ref}`thm-feldman-moore` there is a countable group $G$ that
acts on $X$ by Borel maps and whose orbit equivalence relation is $E$. Let $U_0,U_1,\dots$ be the members of a countable algebra of Borel
sets that separates the points of $X$ ({prf:ref}`prop-countably-generated`). For every $x$ there is $n$ such that $U_n$ contains $x$ and
none of the finitely many neighbours of $x$. Let $n(x)$ be the least such $n$. The set

$$
\{x\in U_n:gx\notin U_n\text{ for all }g\in G\text{ with }(x,gx)\in\Theta\}
$$

is a Borel set for every $n$. So the sets $X_n=\{x:n(x)=n\}$ are Borel sets. No two points of $X_n$ are neighbours, because both belong to
$U_n$. We define $\chi$ on $X_0$, $X_1$, … one after another. For $x\in X_n$ let $\chi(x)$ be the least number in $\{0,\dots,\Delta\}$ that
is not the value of $\chi$ at a neighbour of $x$ in $X_0\cup\dots\cup X_{n-1}$. There is one, since $x$ has at most $\Delta$ neighbours. The
map $\chi$ is Borel, because its definition involves only the countably many points $gx$ with $g\in G$. Two neighbours $x\in X_n$ and $y\in
X_l$ satisfy $n\neq l$, say $l<n$, and then $\chi(x)\neq\chi(y)$ by the choice of $\chi(x)$.
:::

Let $N=\mathrm{FC}(G)$. For $g\in G$ let $\operatorname{Ad}_g$ be the automorphism $h\mapsto ghg^{-1}$ of $N$, and let $C$ be the set of the
maps $\alpha\colon N\to N$ such that for every finite set $S\subseteq N$ there is $g\in G$ with $\alpha(h)=ghg^{-1}$ for all $h\in S$. By
{prf:ref}`prop-fc-centre`(3) the elements of $C$ are automorphisms of $N$, and $C$ is compact for the topology of pointwise convergence.

:::{prf:lemma} Returns in two coordinates
:label: lem-returns-for-twisted-squares

Let $G$ be a countably infinite group with a strictly free hyperfinite action on $(X,\mu)$ as in
{prf:ref}`def-strictly-free-hyperfinite-action` that is mixing, let its FC-centre $N$ be infinite, and let $\Gamma$ be a countable amenable
group. Let $C$ be the compact group of automorphisms of $N$ of {prf:ref}`prop-fc-centre`(3).

1. For $\alpha\in C$ the action $h\cdot_\alpha(x,y)=(hx,\alpha(h)y)$ of $N$ on $X\times X$ preserves $\mu\otimes\mu$, and it is mixing and
   ergodic.
1. For a strict cocycle $c$ of the action of $G$ on $X$ with values in $\Gamma$ and for $\alpha\in C$ the map

   $$
     c^\alpha(h,(x,y))=\bigl(c(h,x),c(\alpha(h),y)\bigr)\qquad(h\in N,\ x,y\in X)
   $$

   is a strict cocycle of the action in (1) with values in $\Gamma\times\Gamma$.
1. The cocycles $c\in Z^1(G,X;\Gamma)$ for which $c^\alpha$ has the return property for every $\alpha\in C$ form a comeagre set.
:::

:::{prf:proof}
(1) The homomorphisms $h\mapsto h$ and $h\mapsto\alpha(h)$ from $N$ to $G$ are injective. So the actions $(h,x)\mapsto hx$ and
$(h,x)\mapsto\alpha(h)x$ of $N$ on $X$ are mixing ({prf:ref}`prop-mixing-of-infinite-subgroups`(1)). Their product is mixing
({prf:ref}`thm-products-of-mixing-actions`), and it is ergodic because $N$ is infinite ({prf:ref}`thm-mixing-implies-ergodicity`).

(2) For $h,h'\in N$ we have $c(hh',x)=c(h,h'x)c(h',x)$ and $c(\alpha(hh'),y)=c(\alpha(h),\alpha(h')y)c(\alpha(h'),y)$.

(3) Let $\mathcal{D}$ be a countable dense algebra of Borel subsets of $X$ that generates the Borel sets, and let $\mathcal{R}$ be the
countable algebra of the finite unions of sets $A\times B$ with $A,B\in\mathcal{D}$. By {prf:ref}`thm-approximation-by-generators` it is
dense in the Borel sets of $X\times X$ for $\mu\otimes\mu$. For $W\in\mathcal{R}$ with $(\mu\otimes\mu)(W)>0$ and $k,l\in\Gamma$ let $O$ be
the set of the pairs $(c,\alpha)\in Z^1(G,X;\Gamma)\times C$ for which there are different elements $h_1,\dots,h_n\in N$ and disjoint Borel
sets $W_1,\dots,W_n\subseteq W$ such that the sets $h_i\cdot_\alpha W_i$ are disjoint subsets of $W$,

$$
c(h_i,x)=k\ \text{ and }\ c(\alpha(h_i),y)=l\qquad\text{for almost every }(x,y)\in W_i,
$$

and $\sum_i(\mu\otimes\mu)(W_i)>\frac12(\mu\otimes\mu)(W)$. Let $O'$ be the set of the $c$ with $\{c\}\times C\subseteq O$. If $c$ belongs
to the set $O'$ for all $W\in\mathcal{R}$ of positive measure and all $k,l\in\Gamma$, then $c^\alpha$ has the return property for every
$\alpha\in C$, by {prf:ref}`lem-returns-on-a-dense-family`. So by {prf:ref}`prop-comeagre` it suffices to show that $O'$ is open and dense.

*The set $O'$ is open.* Let $(c,\alpha)\in O$, let $h_i$ and $W_i$ be as above, and let
$\varepsilon=\sum_i(\mu\otimes\mu)(W_i)-\frac12(\mu\otimes\mu)(W)$. Let $\alpha'\in C$ satisfy $\alpha'(h_i)=\alpha(h_i)$ for all $i$, and
let $c'$ satisfy

$$
\mu(\{x:c'(h,x)\neq c(h,x)\})<\frac{\varepsilon}{2n}\qquad\text{for }h\in\{h_1,\dots,h_n,\alpha(h_1),\dots,\alpha(h_n)\}.
$$

Then the sets $\{(x,y)\in W_i:c'(h_i,x)=k,\ c'(\alpha(h_i),y)=l\}$ show that $(c',\alpha')\in O$. These pairs $(c',\alpha')$ form a
neighbourhood of $(c,\alpha)$. So $O$ is open. Since $C$ is compact, $O'$ is open by the tube lemma ({prf:ref}`thm-tube-lemma`).

*The set $O'$ is dense.* Let $c_0$ be a strict cocycle, let $G_0\subseteq G$ be finite, and let $\varepsilon>0$. Let $F$ and $d$ be as in
{prf:ref}`lem-enlarging-admissible-relations`(2) for $c_0$, $G_0$, and $\varepsilon$, and let $D$ be the finite set of the values of $d$.
The group $\Gamma$ is amenable. So there is a finite set $L\subseteq\Gamma$, not empty, such that $L\mathbin{\triangle}a^{-1}kaL$ and
$L\mathbin{\triangle}a^{-1}laL$ have at most $\frac18|L|$ elements for every $a\in D$. Choose a finite partition $\mathcal{Q}$ of $X$ into
Borel sets such that $W$ is a union of sets $Q\times Q'$ with $Q,Q'\in\mathcal{Q}$ and such that $d$ has a constant value $a_Q$ on every
$Q\in\mathcal{Q}$. The relation $F$ preserves $\mu$, and $\mu$ is atomless. We apply {prf:ref}`prop-finite-subrelations-and-transversals`(3)
to $F$ and to the map that assigns to $x$ the member of $\mathcal{Q}$ that contains $x$, and then part (4) of that proposition with the set
$L$ and equal weights. They give a Borel map $r\colon X\to L$ that is constant on the classes of $F$ such that

$$
\mu(\{x\in Q:r(x)=u\})=\frac{\mu(Q)}{|L|}\qquad(Q\in\mathcal{Q},\ u\in L),
$$ (eq-equal-cells)

because every $Q$ is a disjoint union of images of pieces of the transversal under position maps. Let $d'(x)=d(x)r(x)$ and
$c(g,x)=d'(gx)d'(x)^{-1}$. Then $c$ agrees with $c_0$ where $gx\mathrel Fx$, and so $\mu(\{x:c(g,x)\neq c_0(g,x)\})<\varepsilon$ for $g\in
G_0$. We show that $c\in O'$.

Let $\alpha\in C$, let $Q,Q'\in\mathcal{Q}$ with $Q\times Q'\subseteq W$, and let $a=a_Q$ and $b=a_{Q'}$. For $u,v\in L$ let

$$
W_{u,v}=\{(x,y)\in Q\times Q':r(x)=u,\ r(y)=v\}.
$$

By {eq}`eq-equal-cells` these $|L|^2$ sets have the same measure for $\mu\otimes\mu$. Let $u'=a^{-1}kau$ and $v'=b^{-1}lbv$. For at least
$(\frac78|L|)^2$ pairs $(u,v)$ both $u'$ and $v'$ belong to $L$. For these pairs {prf:ref}`lem-matching-along-orbits`, applied to the
ergodic action in (1), gives a bijective Borel map between conull parts of $W_{u,v}$ and $W_{u',v'}$ that takes every $(x,y)$ to a point
$(hx,\alpha(h)y)$ with $h\in N$. Then

$$
c(h,x)=d'(hx)d'(x)^{-1}=au'u^{-1}a^{-1}=k,\qquad c(\alpha(h),y)=bv'v^{-1}b^{-1}=l.
$$

The map $(u,v)\mapsto(u',v')$ is injective. So the maps for all these $Q$, $Q'$, $u$, and $v$ together form an injective Borel map from a
subset of $W$ into $W$, and its domain has at least the measure $\frac{49}{64}(\mu\otimes\mu)(W)$. For $h\in N$ let $W^h$ be the set of the
points of the domain at which it is given by $h$. This element is unique, because the action on $X$ is strictly free. Finitely many of the
sets $W^h$ have together more than the measure $\frac12(\mu\otimes\mu)(W)$, and they show that $(c,\alpha)\in O$. Here $c$ does not depend
on $\alpha$. So $c\in O'$.
:::

:::{prf:theorem} Generic label distributions and the FC-centre
:label: thm-generic-label-estimate-and-fc-centre

Let $G$ be a countably infinite amenable group that acts on a standard Borel space $X$ by Borel maps that preserve the probability measure
$\mu$ on the Borel sets of $X$, and suppose that $\mu(\{x\in X:gx=x\})=0$ for every $g\neq e$. Let $\Gamma$ be a countable group.

1. Let the action be mixing, let $\mathrm{FC}(G)$ be infinite, and let $\Gamma$ be amenable. Then the cocycles in $Z^1(G,X;\Gamma)$ that
   have asymptotically invariant label distributions form a comeagre set.
1. Let $\mathrm{FC}(G)$ be finite, and let there be a homomorphism from $\Gamma$ onto $\mathbb{Z}$. Then the cocycles in $Z^1(G,X;\Gamma)$
   that have asymptotically invariant label distributions form a meagre set.
:::

:::{prf:proof}
By {prf:ref}`prop-strictly-free-part-of-an-action` we may assume that the action is strictly free and hyperfinite. Let $N=\mathrm{FC}(G)$.

*Proof of (1).* By {prf:ref}`lem-returns-for-twisted-squares`(3) it suffices to show that a strict cocycle $c$ has asymptotically invariant
label distributions if $c^\alpha$ has the return property for every $\alpha\in C$. Suppose that $c$ is such a cocycle, but that it does not
have asymptotically invariant label distributions. Then there are Borel sets $A,B\subseteq X$, $k\in\Gamma$, $\delta>0$, and different
elements $g_1,g_2,\dots$ of $G$ such that the functions $m_n=M_c(\delta_{g_n};A,B)$ satisfy $\|m_n*(\delta_e-\delta_k)\|_1\geq\delta$ for
all $n$. Let $\psi_n(h)\in\{-1,0,1\}$ be the sign of $m_n(h)-m_n(hk^{-1})$. Then

$$
\delta\leq\sum_{h\in\Gamma}\psi_n(h)\bigl(m_n(h)-m_n(hk^{-1})\bigr)=\sum_{h\in\Gamma}m_n(h)\bigl(\psi_n(h)-\psi_n(hk)\bigr),
$$

that is,

$$
\int1_A(x)1_B(g_nx)\bigl(\psi_n(c(g_n,x))-\psi_n(c(g_n,x)k)\bigr)\,d\mu(x)\geq\delta\qquad(n\geq1).
$$ (eq-witness-of-a-defect)

By {prf:ref}`prop-fc-centre`(4) we may pass to a subsequence and assume that there is $\alpha\in C$ such that for every $h\in N$ we have
$g_nhg_n^{-1}=\alpha(h)$ for all sufficiently large $n$.

*Limits.* Let $\mathcal{V}$ be the space of the linear combinations of the functions $1_{A'\times B'}$ on $X\times X$ with Borel sets
$A',B'\subseteq X$. If $f\in\mathcal{V}$, then $|f|\in\mathcal{V}$, because there is a finite partition of $X$ into Borel sets such that $f$
is constant on the products of its members. For $s,t\in\Gamma$ and $f\in\mathcal{V}$ let

$$
I_n^{s,t}(f)=\int f(x,g_nx)\,\psi_n\bigl(s\,c(g_n,x)\,t^{-1}\bigr)\,d\mu(x).
$$

Let $\mathcal{D}$ be a countable dense algebra of Borel sets. After the choice of a further subsequence the limit
$\lim_nI_n^{s,t}(1_{A'\times B'})$ exists for all $s,t\in\Gamma$ and $A',B'\in\mathcal{D}$. For Borel sets $A',A'',B',B''$ the numbers
$I_n^{s,t}(1_{A'\times B'})$ and $I_n^{s,t}(1_{A''\times B''})$ differ by at most
$\mu(A'\mathbin{\triangle}A'')+\mu(B'\mathbin{\triangle}B'')$, for every $n$. So the limit exists for all Borel sets $A'$ and $B'$, and
$I^{s,t}(f)=\lim_nI_n^{s,t}(f)$ exists for every $f\in\mathcal{V}$. The action is mixing, and the elements $g_n$ are different. So
$\int|f(x,g_nx)|\,d\mu(x)\to\int|f|\,d(\mu\otimes\mu)$ for $f\in\mathcal{V}$, and hence

$$
|I^{s,t}(f)|\leq\int|f|\,d(\mu\otimes\mu).
$$

The space $\mathcal{V}$ is dense in $L^1(\mu\otimes\mu)$ ({prf:ref}`thm-density-simple-functions`(3) and
{prf:ref}`thm-approximation-by-generators`). By {prf:ref}`thm-lp-duals` there are functions $F_{s,t}\in L^\infty(\mu\otimes\mu)$ with

$$
\lim_{n\to\infty}I_n^{s,t}(f)=\int f\,F_{s,t}\,d(\mu\otimes\mu)\qquad(s,t\in\Gamma,\ f\in\mathcal{V}).
$$ (eq-limit-densities)

*The behaviour under $N$.* Let $h\in N$ and $s,t\in\Gamma$. We claim that

$$
F_{s,t}(hx,\alpha(h)y)=F_{s\,c(\alpha(h),y),\,t\,c(h,x)}(x,y)\qquad\text{for almost every }(x,y).
$$ (eq-equivariance-of-the-limits)

Let $n$ be so large that $g_nh=\alpha(h)g_n$. The cocycle identity gives

$$
\begin{aligned}
c(g_n,hx)&=c(g_nh,x)\,c(h,x)^{-1}=c(\alpha(h)g_n,x)\,c(h,x)^{-1}\\
&=c(\alpha(h),g_nx)\,c(g_n,x)\,c(h,x)^{-1}.
\end{aligned}
$$

Let $f=1_{A'\times B'}$, and let $f_h(x,y)=f(hx,\alpha(h)y)$, which is the indicator function of $h^{-1}A'\times\alpha(h)^{-1}B'$. Since
$x\mapsto hx$ preserves $\mu$, and since $g_nhx=\alpha(h)g_nx$,

$$
\begin{aligned}
I_n^{s,t}(f)&=\int f(hx,g_nhx)\,\psi_n\bigl(s\,c(g_n,hx)\,t^{-1}\bigr)\,d\mu(x)\\
&=\int f_h(x,g_nx)\,\psi_n\bigl(s\,c(\alpha(h),g_nx)\,c(g_n,x)\,c(h,x)^{-1}t^{-1}\bigr)\,d\mu(x)\\
&=\sum_{u,v\in\Gamma}I_n^{sv,tu}\bigl(f_h1_{P_u\times R_v}\bigr),
\end{aligned}
$$

where $P_u=\{x:c(h,x)=u\}$ and $R_v=\{y:c(\alpha(h),y)=v\}$. For a finite set $S\subseteq\Gamma$ the summands with $u\notin S$ or $v\notin
S$ have together at most the absolute value $\mu(\{x:c(h,x)\notin S\})+\mu(\{y:c(\alpha(h),y)\notin S\})$, for every $n$, and this is small
for large $S$. So we may pass to the limit in every summand, and by {eq}`eq-limit-densities`

$$
\begin{aligned}
\int f\,F_{s,t}\,d(\mu\otimes\mu)&=\sum_{u,v\in\Gamma}\int f_h1_{P_u\times R_v}F_{sv,tu}\,d(\mu\otimes\mu)\\
&=\int f_h(x,y)\,F_{s\,c(\alpha(h),y),\,t\,c(h,x)}(x,y)\,d(\mu\otimes\mu)(x,y).
\end{aligned}
$$

The left side is $\int f_h(x,y)F_{s,t}(hx,\alpha(h)y)\,d(\mu\otimes\mu)(x,y)$, because the action of $N$ in
{prf:ref}`lem-returns-for-twisted-squares`(1) preserves $\mu\otimes\mu$. If $A'$ and $B'$ run through all Borel sets, then the functions
$f_h$ run through the indicator functions of all products of Borel sets. Their linear combinations are dense in $L^1(\mu\otimes\mu)$, and
this proves {eq}`eq-equivariance-of-the-limits`.

*The contradiction.* We claim that $F_{s,t}=F_{sl,tk'}$ almost everywhere for all $s,t,k',l\in\Gamma$. Otherwise there is an open disc
$U\subseteq\mathbb{C}$ with rational radius and with a centre with rational coordinates such that the set $W=\{F_{s,t}\in U,\
F_{sl,tk'}\notin U\}$ has positive measure. By the return property of $c^\alpha$ there is $h\in N$ such that the set of the $(x,y)\in W$
with $(hx,\alpha(h)y)\in W$, $c(h,x)=k'$, and $c(\alpha(h),y)=l$ has positive measure. For almost every such $(x,y)$ equation
{eq}`eq-equivariance-of-the-limits` gives $F_{s,t}(hx,\alpha(h)y)=F_{sl,tk'}(x,y)$. The left side belongs to $U$, because
$(hx,\alpha(h)y)\in W$, and the right side does not, because $(x,y)\in W$. This is a contradiction.

The left side of {eq}`eq-witness-of-a-defect` is $I_n^{e,e}(1_{A\times B})-I_n^{e,k^{-1}}(1_{A\times B})$. By {eq}`eq-limit-densities` it
tends to $\int_{A\times B}(F_{e,e}-F_{e,k^{-1}})\,d(\mu\otimes\mu)$, which is $0$ by the last claim with $s=t=l=e$ and $k'=k^{-1}$. This
contradicts $\delta>0$.

*Proof of (2).* Let $q\colon\Gamma\to\mathbb{Z}$ be a homomorphism onto $\mathbb{Z}$, let $k\in\Gamma$ with $q(k)=1$, and let $m=|N|$. For a
finite set $K'\subseteq G$ let $O_{K'}$ be the set of the cocycles $c$ for which there is $g\in G\setminus K'$ with

$$
\|M_c(\delta_g;X,X)*(\delta_e-\delta_k)\|_1>\frac1m.
$$

This set is open ({prf:ref}`prop-matrix-coefficients-and-labels`(2)). A cocycle that belongs to $O_{K'}$ for all finite sets $K'$ does not
have asymptotically invariant label distributions. There are only countably many finite sets $K'$. So it suffices to show that $O_{K'}$ is
dense ({prf:ref}`prop-comeagre`).

Let $c_0$ be a strict cocycle, let $G_0\subseteq G$ be finite, and let $\varepsilon>0$. Let $F$ and $d$ be as in
{prf:ref}`lem-enlarging-admissible-relations`(2) for $c_0$, $G_0$, and $\varepsilon$, and let $K=K_F$. By
{prf:ref}`prop-moving-finite-sets-by-conjugation` there is $g\in G\setminus(K'\cup K)$ with

$$
g(K\setminus N)g^{-1}\cap K=\emptyset.
$$ (eq-conjugates-outside-the-displacements)

Since $g\notin K$, the points $x$ and $gx$ belong to different classes of $F$ for every $x\in X$. Moreover, for any two classes $Q$ and $Q'$
of $F$,

$$
|\{x\in Q:gx\in Q'\}|\leq m.
$$ (eq-number-of-parallel-edges)

For let $x$ and $x'$ belong to this set. Then $x'=hx$ with $h\in K$, and $gx'=(ghg^{-1})gx$ with $ghg^{-1}\in K$. So $h\in N$ by
{eq}`eq-conjugates-outside-the-displacements`, and there are at most $m$ such points $x'$.

*Colours.* We call a class $Q'$ of $F$ a successor of the class $Q$ if there is $x\in Q$ with $gx\in Q'$. Then $Q'\neq Q$. Every class has
at most $|K|$ points, and so it has at most $|K|$ successors and is a successor of at most $|K|$ classes. Let $Z$ be a Borel transversal of
$F$ ({prf:ref}`prop-finite-subrelations-and-transversals`(1)), and let $\Theta$ be the set of the pairs of different points $z,z'\in Z$ such
that one of the classes $[z]_F$ and $[z']_F$ is a successor of the other one, or both are successors of the same class. This is a symmetric
Borel subset of $E$, where $E$ is the orbit equivalence relation, because it is described by conditions on the countably many points $hz$
with $h\in G$. Every $z\in Z$ has at most $2|K|+|K|^2$ neighbours for $\Theta$. By {prf:ref}`lem-borel-colouring-of-bounded-degree-graphs`,
applied to the relation $E\cap(Z\times Z)$, there is a Borel map $\chi$ from $X$ to a finite set $J$ that is constant on the classes of $F$
such that every class has another colour than its successors, and different successors of the same class have different colours.

For $x\in X$ and $j\in J$ let

$$
\beta_j(x)=\{q(d(gu))-q(d(u)):u\in[x]_F,\ \chi(gu)=j\}\subseteq\mathbb{Z}.
$$

The class of $x$ has at most one successor of the colour $j$. So $\beta_j(x)$ has at most $m$ elements by {eq}`eq-number-of-parallel-edges`.
Let $\rho\in\mathbb{N}$ be the maximum of the numbers $|q(a)-q(b)|$ for values $a$ and $b$ of $d$. All elements of $\beta_j(x)$ have at most
the absolute value $\rho$. So the map $x\mapsto(\chi(x),(\beta_j(x))_{j\in J})$ takes only finitely many values. It is a Borel map that is
constant on the classes of $F$. We number its values, and let $i(x)\in\{1,\dots,t\}$ be the number of its value at $x$. Let $w=2\rho+3$, and
choose $\gamma_1,\dots,\gamma_t\in\Gamma$ with $q(\gamma_i)=2^iw$. Let

$$
d'(x)=d(x)\gamma_{i(x)},\qquad c(g',x)=d'(g'x)d'(x)^{-1}\qquad(g'\in G,\ x\in X).
$$

Then $c$ agrees with $c_0$ where $g'x\mathrel Fx$, and so $\mu(\{x:c(g',x)\neq c_0(g',x)\})<\varepsilon$ for $g'\in G_0$. We show that $c\in
O_{K'}$.

*Clusters.* Let $\lambda$ be the law of $x\mapsto q(c(g,x))$ on $\mathbb{Z}$, which is the image of $M_c(\delta_g;X,X)$ under $q$. We have

$$
q(c(g,x))=q(d(gx))-q(d(x))+w\bigl(2^{i(gx)}-2^{i(x)}\bigr).
$$

Here $i(gx)\neq i(x)$, because $\chi(gx)\neq\chi(x)$. Let $i\neq i'$ be numbers in $\{1,\dots,t\}$, and let $T_{i,i'}$ be the set of the
values of $q(c(g,\cdot))$ at the points $x$ with $i(x)=i$ and $i(gx)=i'$. The number $i'$ determines the colour $j=\chi(gx)$, and $i$
determines the set $\beta_j(x)$. So $T_{i,i'}$ has at most $m$ elements, and all of them have at most the distance $\rho$ from
$w(2^{i'}-2^i)$. For different pairs $(i,i')$ the numbers $2^{i'}-2^i$ are different: the sign of this number says which of $i$ and $i'$ is
larger, the largest power of $2$ that divides it is $2^{\min(i,i')}$, and then its absolute value determines $\max(i,i')$. So the numbers
$w(2^{i'}-2^i)$ have distances of at least $w=2\rho+3$, and elements of different sets $T_{i,i'}$ have distances of at least $3$.

Let $T=T_{i,i'}$ be one of these sets with $\lambda(T)>0$, and let $[T]$ be the set of the integers from $\min T$ to $\max T+1$. The sets
$[T]$ are disjoint, and $\lambda$ vanishes at $\min T-1$ and at $\max T+1$. Since $T$ has at most $m$ elements, there is $n_0\in T$ with
$\lambda(\{n_0\})\geq\lambda(T)/m$. Hence

$$
\sum_{n\in[T]}|\lambda(\{n\})-\lambda(\{n-1\})|\geq2\lambda(\{n_0\})\geq\frac2m\lambda(T).
$$

The sum over all $T$ gives $\|\lambda*(\delta_0-\delta_1)\|_1\geq\frac2m$. The map $q_*\colon\ell^1(\Gamma)\to\ell^1(\mathbb{Z})$ that takes
$\delta_h$ to $\delta_{q(h)}$ is a homomorphism for the convolution with the norm at most $1$, and it takes
$M_c(\delta_g;X,X)*(\delta_e-\delta_k)$ to $\lambda*(\delta_0-\delta_1)$. So
$\|M_c(\delta_g;X,X)*(\delta_e-\delta_k)\|_1\geq\frac2m>\frac1m$. Since $g\notin K'$, we have $c\in O_{K'}$.
:::

In part (2) of {prf:ref}`thm-generic-label-estimate-and-fc-centre` the action need not be mixing, and $\Gamma$ need not be amenable. If
$\Gamma$ is amenable there, for example if $\Gamma=\mathbb{Z}$, then the meagre set is dense, by
{prf:ref}`thm-cocycle-with-all-directions-estimate` and {prf:ref}`prop-strictly-free-part-of-an-action`.

:::{prf:example} Integers, dihedral groups, and finitary permutations
:label: ex-fc-centre-and-generic-cocycles

Let $G$ act on a standard Borel space by Borel maps that preserve a probability measure, such that the fixed points of every $g\neq e$ form
a null set and the action is mixing, and let $\Gamma=\mathbb{Z}$.

1. Let $G=\mathbb{Z}$. This group is amenable: for finitely many given elements and a given $\varepsilon$ the set $\{0,1,\dots,r\}$ with
   large $r$ satisfies the condition of {prf:ref}`def-folner`. Since $\mathrm{FC}(G)=G$ ({prf:ref}`ex-fc-centre`(1)), the generic cocycle
   has asymptotically invariant label distributions. By {prf:ref}`lem-generic-returns` and {prf:ref}`prop-strictly-free-part-of-an-action`
   it also has the return property. The cocycle that counts heads has the first property, but not the second one
   ({prf:ref}`ex-number-of-heads`).
1. Let $G$ be the infinite dihedral group, which consists of the maps $n\mapsto n+k$ and $n\mapsto-n+k$ of $\mathbb{Z}$. Its FC-centre is
   the infinite group of the translations ({prf:ref}`ex-fc-centre`(3)). The group $G$ is amenable: for finitely many given elements and a
   given $\varepsilon$ the set of the maps $n\mapsto\pm n+k$ with $|k|\leq r$ satisfies the condition of {prf:ref}`def-folner` if $r$ is
   large. So again the generic cocycle has asymptotically invariant label distributions.
1. Let $G$ be the group of all permutations of $\mathbb{N}$ that move only finitely many points. It is the union of an increasing sequence
   of finite groups. So it is amenable, because one of these finite groups contains given elements $g_1,\dots,g_l$ and is invariant under
   their left translations ({prf:ref}`thm-reiter-folner-amenable`). Its FC-centre is trivial ({prf:ref}`ex-fc-centre`(2)). So the generic
   cocycle does not have asymptotically invariant label distributions, although it has the return property. The cocycles that have both
   properties are dense by {prf:ref}`thm-cocycle-with-all-directions-estimate`.
:::

% history

Parthasarathy and Schmidt defined in 1977 the essential values of a cocycle of an ergodic nonsingular action with values in a locally
compact abelian group, and they credit this notion to Krieger (Definition 2.3, p. 40 of {cite}`ParthasarathySchmidt1977`). They state, with
a reference to Schmidt's lectures on cocycles {cite:p}`Schmidt1977`, that the essential values form a closed subgroup, which is the same for
cohomologous cocycles (p. 40 of {cite}`ParthasarathySchmidt1977`). They proved that for an ergodic hyperfinite action the cocycles for which
every element of the group is an essential value form a dense $G_\delta$ set (Theorem 4.8, p. 47 of {cite}`ParthasarathySchmidt1977`). In a
remark they say, again with a reference to these lectures, that for one ergodic automorphism these are the cocycles whose skew product with
the group is ergodic (Remark 4.9, p. 47 of {cite}`ParthasarathySchmidt1977`). This is the statement of
{prf:ref}`prop-return-property-and-the-counting-extension` for $G=\mathbb{Z}$ and abelian groups of labels.

Skew products that are mixing for every ergodic automorphism of the fibre occur in a paper of Meilijson of 1974. He showed that for certain
functions on a Bernoulli shift the skew product is even a Kolmogorov automorphism whenever the automorphism on the fibre is ergodic (pp.
266–267 of {cite}`Meilijson1974`); compare {prf:ref}`ex-number-of-heads`. In 1980 Ornstein and Weiss announced that the actions of countable
amenable groups are hyperfinite up to null sets (Theorem 6, p. 163 of {cite}`OrnsteinWeiss1980`), which makes the constructions on finite
relations available for all these groups. In 1998 Danilenko proved a theorem of the same kind as that of Parthasarathy and Schmidt for
cocycles of ergodic hyperfinite equivalence relations of type II with values in amenable groups (Theorem 4.2(ii), pp. 140–141 of
{cite}`Danilenko1998`). For countable groups of labels it contains {prf:ref}`lem-generic-returns` for ergodic actions. Borel colourings of
Borel graphs were studied by Kechris, Solecki, and Todorcevic in 1999, and {prf:ref}`lem-borel-colouring-of-bounded-degree-graphs` is a
result of theirs (Proposition 4.6, p. 13 of {cite}`KechrisSoleckiTodorcevic1999`). Lemańczyk and Parreau treated in 2012 the question which
mixing properties pass from the base to a skew product (pp. 763–764 of {cite}`LemanczykParreau2012`).

The definition of asymptotically invariant label distributions and the main results of this page come from a preprint of Lupini, which has
not been refereed: the estimates for the generic cocycle (Lemmas 3 and 4, pp. 6–8 of {cite}`LupiniMixingActions2026`), the cocycle with
asymptotically invariant label distributions (Proposition 5, pp. 8–9 of {cite}`LupiniMixingActions2026`), the recovery of the base and of
the action on the fibre (pp. 9–10 of {cite}`LupiniMixingActions2026`), the theorem on the FC-centre (Proposition 6, pp. 11–12 of
{cite}`LupiniMixingActions2026`), and the statement on the kernel of a cocycle, which is a step of a proof there (Proposition 11, pp. 19–20
of {cite}`LupiniMixingActions2026`). The preprint assumes in the estimates and in the construction of the cocycle that the action is
ergodic. The proofs on this page count labels on the classes of finite relations and do not use this hypothesis. In the preprint the skew
products serve to reduce the isomorphism problem of ergodic transformations to that of free weakly mixing, and also of free mixing, actions
of any given countably infinite amenable group.
