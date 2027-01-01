(sec-extensions-over-sparse-subrelations)=
# Extensions over sparse subrelations

An extension over a subrelation attaches an independent copy of a probability space to every class of a smaller equivalence relation inside
the orbits of a group action, and lets the group permute these copies and move their points. It is also called the action co-induced from
the subrelation. For example, let $T$ be an automorphism of a probability space $B$ without periodic points, and let $S$ be an automorphism
of a probability space $Y$. Every orbit of $T$ consists of two orbits of $T^2$. The extension that belongs to the orbits of $T^2$ and to $S$
has one copy of $Y$ for each of the two halves of an orbit, and it is the automorphism $(x,y_0,y_1)\mapsto(Tx,y_1,Sy_0)$ of $B\times Y\times
Y$. If one attaches a copy of $Y$ to every single point of an orbit, the result is a product with a Bernoulli action. If one attaches only
one copy to the whole orbit, the result is a skew product.

This page is about subrelations between these extremes. They have infinite classes, but these classes are so thin that the extension of a
mixing action is mixing for every action on $Y$, even for the trivial one. Still, the points return so often along the classes that, for a
suitable action on $B$ and for many actions on $Y$, the action on $Y$ can be recovered from the extension.

This page contains, as its main results, the existence of such subrelations inside every free mixing action of a countably infinite group,
with labels in an arbitrary countable amenable group ({prf:ref}`lem-sparse-hyperfinite-subrelation`); the theorem that the extension
determines, up to an isomorphism, the group of automorphisms of $Y$ by which the labels act, and so it determines a faithful action on $Y$
up to an automorphism of the group of labels, for a certain mixing base and under a mixing condition on the action on $Y$, even if only the
restriction to a subgroup of finite index is known and even after products with compact actions and with Bernoulli actions
({prf:ref}`thm-recovery-of-the-coordinate-action`), and its form for actions of a quotient group
({prf:ref}`cor-recovery-of-an-action-of-a-quotient-group`); the mixing of the extension, with bounds that do not depend on the action on $Y$
({prf:ref}`prop-extension-mixing-of-every-order`); and the computation of the Koopman representation off the base, which is the countably
infinite multiple of the regular representation ({prf:ref}`prop-koopman-representation-of-the-extension`).

It also contains the definitions of labelled subrelations, of sparseness, and of controlled returns ({prf:ref}`def-labelled-subrelation`),
with their first consequences ({prf:ref}`prop-classes-of-a-labelled-subrelation`); the definition of the extension
({prf:ref}`def-extension-over-a-subrelation`), examples ({prf:ref}`ex-extensions-over-extreme-subrelations`), its elementary properties and
its continuity in the action on $Y$ ({prf:ref}`prop-extension-free-and-continuous`), and the statement that all actions on $Y$ are embedded
in this way as a closed set of actions of $G$ ({prf:ref}`prop-extension-map-is-a-closed-embedding`); the uniform continuity of correlations
({prf:ref}`prop-uniform-continuity-of-correlations`); the Rokhlin entropy of the extension
({prf:ref}`prop-rokhlin-entropy-of-the-extension`); products with compact and with regular actions ({prf:ref}`def-auxiliary-factors`) and
the recovery of the base from them ({prf:ref}`prop-extension-recovers-its-base`); returns in the presence of a compact action
({prf:ref}`prop-returns-with-a-compact-factor`); and the weak limits of the operators that permute the coordinates of a product and move
their points ({prf:ref}`def-mixing-off-a-sigma-algebra` and {prf:ref}`lem-weak-limits-of-permuted-koopman-operators`).

**Conventions.** We write $\mathbb{N}=\{0,1,2,\dots\}$. Groups are countable and discrete, a countable set may be finite, $e$ is the
identity element, and groups act from the left. A *standard probability space* is a standard Borel space with a probability measure on its
Borel sets. A group acts on it *by Borel maps that preserve the measure* if it acts and every element acts by such a map. Then
$g^{-1}(A)=\{x:gx\in A\}$. The action is *strictly free* if $gx\neq x$ for all points $x$ and all $g\neq e$
({prf:ref}`def-strictly-free-hyperfinite-action`). If an action satisfies $gx\neq x$ only for almost every $x$, for every $g\neq e$, then it
is strictly free on the invariant Borel set of the points $x$ with $gx\neq x$ for all $g\neq e$, which has measure $1$. Mixing of order $k$
is about $k+1$ sets ({prf:ref}`def-mixing-of-higher-order-for-actions`). Functions on a group vanish at infinity, and sequences in a group
tend to infinity, in the sense of {prf:ref}`def-spread-tuples`. A function in $\ell^2(G)$ vanishes at infinity.

The spaces $L^2$ are complex, $L^2_0(\mu)$ is the space of the functions in $L^2(\mu)$ with the integral $0$, and for a $\sigma$-algebra
$\mathcal{A}$ of measurable sets $L^2(\mu,\mathcal{A})$ is the closed subspace of the functions in $L^2(\mu)$ that are equal almost
everywhere to an $\mathcal{A}$-measurable function. The Koopman representation of an action is $(\pi(g)f)(x)=f(g^{-1}x)$
({prf:ref}`def-koopman-representation`). The regular representation of $G$ is $\lambda$, and its multiples are $\lambda^{(I)}$
({prf:ref}`def-regular-representation`). For standard probability spaces $X$ and $X'$ the set $\operatorname{Iso}(X,X')$ of the
isomorphisms, in which maps that are equal almost everywhere are identified, carries the weak topology
({prf:ref}`def-automorphism-group-of-a-probability-space`). The Polish space $\operatorname{Act}_\Gamma(Y,\nu)$ consists of the
homomorphisms from $\Gamma$ to $\operatorname{Aut}(Y,\nu)$, and every one of them is given by an action of $\Gamma$ on $Y$ by Borel maps
({prf:ref}`prop-space-of-actions-of-a-countable-group`). We denote such an action and the homomorphism by the same letter $\rho$, and we
write $\rho(k)y$ for the image of $y$ under $k$.

(sec-esr-subrelations)=
## Sparse labelled subrelations

:::{prf:definition} Labelled subrelations
:label: def-labelled-subrelation

Let $G$ be a countably infinite group with a strictly free action on a standard Borel space $B$ by Borel maps that preserve the probability
measure $\mu$ on the Borel sets of $B$, let $E=\{(gx,x):g\in G,\ x\in B\}$ be its orbit equivalence relation, and let $\Gamma$ be a
countable group.

1. A *labelled subrelation* of $E$ with labels in $\Gamma$ is a pair $(F,\widetilde c)$ of an equivalence relation $F\subseteq E$ on $B$
   that is a Borel subset of $B\times B$ and of a cocycle $\widetilde c\colon F\to\Gamma$. The *label* of a pair $(y,x)\in F$ is $\widetilde
   c(y,x)$. The *weight* of $F$ is the function

   $$
     w_F\colon G\to[0,1],\qquad w_F(g)=\mu(\{x\in B:gx\mathrel Fx\}).
   $$
1. The labelled subrelation is *sparse* if it has the following three properties:

   - (a) every class of $E$ contains infinitely many classes of $F$;
   - (b) $\sum_{g\in G}w_F(g)^2<\infty$;
   - (c) for every finite set $U\subseteq G$ there is a finite set $D\subseteq G$ such that, for all $g\in G\setminus D$, all $u,v\in U$,
     and all $x\in B$,

     $$
       gx\mathrel Fx\quad\text{and}\quad vgx\mathrel Fux\qquad\text{imply}\qquad ux\mathrel Fx.
     $$
1. The labelled subrelation has *controlled returns* if for every Borel set $A\subseteq B$ with $\mu(A)>0$, every $k\in\Gamma$, every finite
   set $D\subseteq G$, and every map $q\colon G\to Q$ to a finite set $Q$ there are a Borel set $A_0\subseteq A$ with
   $\mu(A_0)>\frac12\mu(A)$ and an injective Borel map $\vartheta\colon A_0\to A$ such that for every $x\in A_0$ there are $a_1,a_2\in G$
   with

   $$
     \begin{gathered}
     \vartheta(x)=a_2a_1^{-1}x,\qquad q(a_1)=q(a_2),\qquad a_2a_1^{-1}\notin D,\\
     \vartheta(x)\mathrel Fx,\qquad\widetilde c(\vartheta(x),x)=k.
     \end{gathered}
   $$
:::

The relation $F$ is a countable Borel equivalence relation, and it preserves $\mu$ ({prf:ref}`prop-criteria-for-pmp-equivalence-relations`).
In (c) the conclusion $ux\mathrel Fx$ implies $vgx\mathrel Fgx$ as well, since $vgx\mathrel Fux\mathrel Fx\mathrel Fgx$. So (c) says: if $x$
is moved inside its class by an element far out in $G$, and if one looks, both at $x$ and at $gx$, at the points that are reached by the
elements of $U$, then no other class of $F$ is seen from both places. In (3) the map $q$ restricts the elements that move the points. If $H$
is a subgroup of finite index in $G$ and $q(a)=a^{-1}H$, then $q(a_1)=q(a_2)$ means that $a_2a_1^{-1}\in H$. So all points of $A_0$ return
to $A$ by elements of $H$.

:::{prf:proposition} Classes of a labelled subrelation
:label: prop-classes-of-a-labelled-subrelation

Let $G$ be a countably infinite group with a strictly free action on a standard Borel space $B$ by Borel maps that preserve the probability
measure $\mu$, let $E$ be its orbit equivalence relation, and let $(F,\widetilde c)$ be a labelled subrelation of $E$ with labels in the
countable group $\Gamma$.

1. We have $w_F(e)=1$ and $w_F(g^{-1})=w_F(g)$, and $\mu(\{x\in B:vgx\mathrel Fux\})=w_F(vgu^{-1})$ for all $g,u,v\in G$.
1. If $w_F$ vanishes at infinity, then almost every class of $E$ contains infinitely many classes of $F$. More precisely, the set of the
   points $x\in B$ for which $[x]_E$ contains infinitely many classes of $F$ is an $E$-invariant Borel set of measure $1$.
1. If $(F,\widetilde c)$ has controlled returns, then for almost every $x\in B$ and all $k\in\Gamma$ there are infinitely many $g\in G$ with
   $gx\mathrel Fx$ and $\widetilde c(gx,x)=k$.
:::

:::{prf:proof}
(1) The points $x$ with $vgx\mathrel Fux$ are the points $u^{-1}x'$ such that $x'$ satisfies $vgu^{-1}x'\mathrel Fx'$. As $u$ preserves
$\mu$, this gives the last equation. The other two are the case $v=g=u=e$ and, since $F$ is symmetric, the case in which $g$, $u$, and $v$
are replaced by $e$, $g$, and $e$.

(2) Let $n\geq1$ and $\varepsilon>0$. Since $G$ is infinite and $w_F$ vanishes at infinity, one can choose $h_0,h_1,\dots,h_n\in G$ one
after another such that $w_F(h_jh_i^{-1})<\varepsilon$ for $i<j$. By (1) the set of the points $x$ with $h_jx\mathrel Fh_ix$ for some $i<j$
has a measure less than $(n+1)^2\varepsilon$. For all other points $x$ the class $[x]_E$ contains at least $n+1$ classes of $F$. As
$\varepsilon$ is arbitrary, this is so for almost every $x$. The set in question is the set of the $x$ such that for every $n$ there are
$h_0,\dots,h_n\in G$ for which the points $h_ix$ are pairwise not equivalent for $F$. So it is a Borel set, and it is $E$-invariant.

(3) Let $D\subseteq G$ be finite and $k\in\Gamma$, and let $A$ be the Borel set of the points $x$ such that every $g\in G$ with $gx\mathrel
Fx$ and $\widetilde c(gx,x)=k$ is in $D$. If $\mu(A)>0$, then controlled returns, with a set $Q$ with one point, give a point $x\in A$ and
$g\in G\setminus D$ with $gx\mathrel Fx$ and $\widetilde c(gx,x)=k$, which is a contradiction. So $\mu(A)=0$. There are only countably many
pairs $(D,k)$.
:::

:::{prf:lemma} Sparse hyperfinite subrelations
:label: lem-sparse-hyperfinite-subrelation

Let $G$ be a countably infinite group with a strictly free action on a standard Borel space $B$ by Borel maps that preserve the probability
measure $\mu$ on the Borel sets of $B$, let the action be mixing, and let $\Gamma$ be a countable amenable group. There is a $G$-invariant
Borel set $B_0\subseteq B$ with $\mu(B_0)=1$ such that the orbit equivalence relation of the action of $G$ on $B_0$ has a labelled
subrelation $(F,\widetilde c)$ with labels in $\Gamma$ that is sparse and has controlled returns, for which $F$ is hyperfinite and

$$
\sum_{g\in G}w_F(g)^2\leq2.
$$
:::

:::{prf:proof}
The relation $F$ is the union of an increasing sequence of finite relations. In every step many classes of equal shape are joined to larger
classes, by elements of $G$ that lie outside a finite set of forbidden elements, and the labels are distributed evenly.

*Preparations.* The measure $\mu$ is atomless ({prf:ref}`prop-strictly-free-part-of-an-action`(1)). Let $U_1\subseteq U_2\subseteq\cdots$ be
finite sets with the union $G$ such that $e\in U_n=U_n^{-1}$. Let $\mathcal{D}$ be a countable algebra that generates the Borel sets of $B$
({prf:ref}`prop-countably-generated`(3)). For every Borel set $A$ and every $\varepsilon>0$ there is $A'\in\mathcal{D}$ with
$\mu(A\mathbin{\triangle}A')<\varepsilon$ ({prf:ref}`thm-approximation-by-generators`). Let $(A_n,k_n)_{n\geq1}$ be a sequence in
$\mathcal{D}\times\Gamma$ in which every element of $\mathcal{D}\times\Gamma$ occurs infinitely often.

A *state* is a triple $(F,K,b)$ of a finite Borel equivalence relation $F\subseteq E$, a finite set $K\subseteq G$ with $e\in K=K^{-1}$ that
contains every $g\in G$ for which there is $x\in B$ with $gx\mathrel Fx$, and a Borel map $b\colon B\to\Gamma$ with finitely many values.
The construction starts with the relation of equality, the set $\{e\}$, and the constant map $e$. It passes through stages $n=1,2,\dots$,
and stage $n$ consists of finitely many rounds, each of which changes the state. If $\mu(A_n)=0$, then stage $n$ has no rounds.

*The constants of a stage.* Let $\mu(A_n)>0$. We write $A=A_n$, $k=k_n$, and $U=U_n$. Let $(F_*,K_*,b_*)$ be the state at the beginning of
the stage, and let $D_*$ be the largest number of points in a class of $F_*$, which is at most $|K_*|$. Choose a finite set
$L\subseteq\Gamma$ with $f\geq1$ elements such that

$$
|\{r\in L:\beta^{-1}k\beta r\in L\}|\geq\tfrac34f\qquad\text{for every value }\beta\text{ of }b_*,
$$ (eq-esr-almost-invariant-labels)

and $L=\{e\}$ if $k=e$. This is possible: by the Følner condition there is a finite set $L$ with $|tL\mathbin{\triangle}L|<\frac12|L|$ for
the finitely many elements $t=\beta^{-1}k\beta$ ({prf:ref}`thm-reiter-folner-amenable`), and then $|\{r\in L:tr\in L\}|=|tL\cap
L|=|L|-\frac12|tL\mathbin{\triangle}L|\geq\frac34|L|$. Let $m$ be an integer with $m>1024\,nf$.

Let $Z_*$ be a Borel transversal of $F_*$ ({prf:ref}`prop-finite-subrelations-and-transversals`(1)). The *pattern* of $z\in Z_*$ consists of
the set $\{h\in G:hz\mathrel{F_*}z\}\subseteq K_*$, of the map $h\mapsto b_*(hz)$ on this set, and of the subset of the $h$ with $hz\in A$.
There are only finitely many patterns. Let $N$ be their number. The set $Z_\pi$ of the $z\in Z_*$ with the pattern $\pi$ is a Borel set. For
a pattern $\pi$ we denote the first set by $D_\pi$, the map by $h\mapsto\beta_h$, and the subset by $J_\pi$. So the class of $z\in Z_\pi$ is
$\{hz:h\in D_\pi\}$, it has $|D_\pi|\leq D_*$ points because the action is strictly free, and $hz\in A$ for $h\in D_\pi$ if and only if
$h\in J_\pi$. Finally let

$$
\delta=\frac{\mu(A)}{8ND_*},\qquad\Delta=|U|(mD_*)^2,\qquad\eta=\min\Big\{\frac{\delta^m}{2^{m-1}(\Delta+1)},\ \frac{2^{-n}}{m^2D_*^2}\Big\}>0 .
$$

*A round.* In the stage the patterns are treated one after another. For the pattern $\pi$ there is a Borel set $Z\subseteq Z_\pi$ of
*unused* points, which is $Z_\pi$ at first, and the current state $(F,K,b)$ satisfies

$$
[z]_F=\{hz:h\in D_\pi\}\quad\text{and}\quad b(hz)=\beta_h\qquad(z\in Z,\ h\in D_\pi).
$$ (eq-esr-unused-classes)

If $\mu(Z)\leq\delta$, the treatment of $\pi$ ends. Let $\mu(Z)>\delta$, and write $D=D_\pi$. The set $P=UKU$ is finite, $P=P^{-1}$, and
$K\subseteq P$. We choose $s_1=e,s_2,\dots,s_m\in G$ such that

$$
\begin{aligned}
\mu(W)&>\frac{\delta^m}{2^{m-1}}&&\text{for }W=\bigcap_{i=1}^ms_i^{-1}(Z),\\
h's_js_i^{-1}h^{-1}&\notin P&&\text{for }h,h'\in D\text{ and }i\neq j.
\end{aligned}
$$ (eq-esr-choice-of-positions)

Let $s_1,\dots,s_{j-1}$ be chosen, and let $W_{j-1}=\bigcap_{i<j}s_i^{-1}(Z)$. Since $P=P^{-1}$, the second condition for the pairs $(i,j)$
and $(j,i)$ with $i<j$ says that $s_j$ is outside the finite sets $h'^{-1}Phs_i$. Since the action is mixing, $\mu(W_{j-1}\cap
s^{-1}(Z))>\frac12\mu(W_{j-1})\mu(Z)>\frac\delta2\mu(W_{j-1})$ for all but finitely many $s\in G$. So $s_j$ exists, and
$\mu(W)>(\delta/2)^{m-1}\delta$.

For $z\in W$ let $Q_z=\{hs_iz:h\in D,\ 1\leq i\leq m\}$. The points $s_iz$ are in $Z$. By {eq}`eq-esr-choice-of-positions` and since $e\in
P$, the classes of these $m$ points for $F$ are different. So $Q_z$ is the union of $m$ classes of $F$ and has $m|D|$ points. Let $\Theta$
be the set of the pairs $(z,z')$ of different points of $W$ with $UQ_z\cap Q_{z'}\neq\varnothing$. If $uhs_iz=h's_jz'$ with $u\in U$, then
$z'=gz$ for one of the at most $\Delta$ elements $g=s_j^{-1}h'^{-1}uhs_i$. Conversely, whether $(z,gz)\in\Theta$ for $z,gz\in W$ with $g\neq
e$ depends only on $g$, because the action is strictly free. So $\Theta$ is a Borel set, and for every $z$ there are at most $\Delta$ points
$z'$ with $(z,z')\in\Theta$. Since $U=U^{-1}$, the set $\Theta$ is symmetric. By {prf:ref}`lem-borel-colouring-of-bounded-degree-graphs` $W$
is the union of $\Delta+1$ disjoint Borel sets that contain no two different points $z,z'$ with $(z,z')\in\Theta$. One of them has a measure
of at least $\mu(W)/(\Delta+1)\geq\eta$. Since $\mu$ is atomless, this set has a Borel subset $V$ with $\mu(V)=\eta$, and $V$ is the
disjoint union of Borel sets $V_r$ of equal measure, one for every $r=(r_1,\dots,r_m)\in L^m$ ({prf:ref}`cor-atomless-partitions`(1)). We
have

$$
UQ_z\cap Q_{z'}=\varnothing\qquad\text{for }z,z'\in V\text{ with }z\neq z',
$$ (eq-esr-separated-blocks)

and in particular $Q_z\cap Q_{z'}=\varnothing$. The next state $(F',K',b')$ is defined as follows. For every $z\in V$ the $m$ classes in
$Q_z$ are joined to one class of $F'$, and the other classes of $F$ are classes of $F'$. The set $K'$ is the union of $K$ and of the finite
set of the elements $h's_js_i^{-1}h^{-1}$ with $h,h'\in D$ and $i\neq j$. Finally

$$
b'(hs_iz)=b(hs_iz)\,r_i=\beta_hr_i\qquad(z\in V_r,\ h\in D,\ 1\leq i\leq m),
$$

and $b'=b$ at all other points. This is a state. The set of unused points is replaced by $Z'=Z\setminus\bigcup_is_iV$. The sets $s_iV$ are
disjoint subsets of $Z$, and so $\mu(Z')=\mu(Z)-m\eta$. If $z\in Z'$, then the class of $z$ for $F$ is not contained in a set $Q_{z'}$ with
$z'\in V$, because otherwise $z$ would be equivalent for $F_*$ to a point $s_iz'$, and both are in the transversal $Z_*$. So
{eq}`eq-esr-unused-classes` holds for $Z'$ and the new state. For the same reason the rounds for $\pi$ do not change the classes, and the
values of $b$ on them, of the points in $Z_{\pi'}$ for the other patterns $\pi'$. As the number $\eta$ is the same in all rounds of the
stage, the treatment of $\pi$ ends after finitely many rounds.

*Properties of the rounds.* We number the rounds of all stages in their order by $\ell=1,2,\dots$. Let $n(\ell)$ be the stage of round
$\ell$, let $(F_{\ell-1},K_{\ell-1},b_{\ell-1})$ and $(F_\ell,K_\ell,b_\ell)$ be the states before and after it, let
$P_\ell=U_{n(\ell)}K_{\ell-1}U_{n(\ell)}$, let $X_\ell$ be the set of the elements $h's_js_i^{-1}h^{-1}$ with $i\neq j$ of this round, and
let $\mathcal{Q}_\ell$ be the set of the sets $Q_z$ with $z\in V$.

- (A) We have $X_\ell\cap P_\ell=\varnothing$, $X_\ell\subseteq K_\ell$, and $e\in K_{\ell-1}\subseteq P_\ell\subseteq P_{\ell+1}$. So for
  $\ell<\ell'$ we have $X_\ell\subseteq K_\ell\subseteq K_{\ell'-1}\subseteq P_{\ell'}$ and $X_\ell\cap X_{\ell'}=\varnothing$.
- (B) If $gx\mathrel{F_\ell}x$ but not $gx\mathrel{F_{\ell-1}}x$, then $g\in X_\ell$, and there is $Q\in\mathcal{Q}_\ell$ with $x,gx\in Q$.
- (C) The members of $\mathcal{Q}_\ell$ are classes of $F_\ell$, and $U_{n(\ell)}Q\cap Q'=\varnothing$ for different members $Q$ and $Q'$.
- (D) If $y\mathrel{F_{\ell-1}}x$, then $b_\ell(y)b_\ell(x)^{-1}=b_{\ell-1}(y)b_{\ell-1}(x)^{-1}$, because in a round the values of $b$ on a
  class of $F_{\ell-1}$ are multiplied by the same element from the right.
- (E) With the numbers $m$ and $D_*$ of the stage $n=n(\ell)$ we have $\mu(\bigcup\mathcal{Q}_\ell)=m|D_\pi|\eta\leq2^{-n}/(mD_*)$. Every
  point is in at most one member of the sets $\mathcal{Q}_\ell$ with $n(\ell)=n$, because every class of $F_*$ is used at most once in the
  stage.

Let $F=\bigcup_\ell F_\ell$. This is an equivalence relation, and it is hyperfinite. If $y\mathrel Fx$, let $\widetilde
c(y,x)=b_\ell(y)b_\ell(x)^{-1}$ for the indices $\ell$ with $y\mathrel{F_\ell}x$. By (D) this does not depend on $\ell$, and $\widetilde c$
is a Borel map with $\widetilde c(x,z)=\widetilde c(x,y)\widetilde c(y,z)$ for equivalent points, since any three such points are equivalent
for some $F_\ell$. So $(F,\widetilde c)$ is a labelled subrelation of $E$. If $g\neq e$ and $gx\mathrel Fx$, then there is a first $\ell$
with $gx\mathrel{F_\ell}x$, and by (A) and (B) it is the only index with $g\in X_\ell$.

*The weight.* Let $\ell$ be a round of stage $n$. For $g\in X_\ell$ we have $w_F(g)\leq\mu(\bigcup\mathcal{Q}_\ell)\leq2^{-n}/(mD_*)$ by (B)
and (E), and $w_F(g)=0$ if $g\neq e$ is in no set $X_\ell$. For $x\in B$ the number of the $g$ in the union of the sets $X_\ell$ of the
stage $n$ with $gx\mathrel Fx$ is at most $(m-1)D_*$: for such $g$ the points $x$ and $gx$ are joined in a round of the stage, so that $gx$
is in the member of $\mathcal{Q}_\ell$ that contains $x$, but not in the class of $x$ for $F_{\ell-1}$, and by (E) there is at most one such
member in the whole stage. By integration, the sum of $w_F(g)$ over these $g$ is at most $(m-1)D_*$. So the sum of $w_F(g)^2$ over these $g$
is at most $2^{-n}$, and $\sum_{g\in G}w_F(g)^2\leq1+\sum_{n\geq1}2^{-n}=2$. This is (b) of {prf:ref}`def-labelled-subrelation`(2).

*Isolation.* We prove (c). Let $U'\subseteq G$ be finite, and let $n_0$ be such that $U'\subseteq U_{n_0}$. Let $D$ be the set $K$ of the
state at the beginning of stage $n_0$. Let $g\notin D$, let $u,v\in U'$, and let $x\in B$ satisfy $gx\mathrel Fx$ and $vgx\mathrel Fux$. Let
$\ell$ be the first round with $gx\mathrel{F_\ell}x$. Then $g\in X_\ell\subseteq K_\ell$. So $\ell$ belongs to a stage $n(\ell)\geq n_0$,
and $u,v\in U_{n(\ell)}$. Let $a=vgu^{-1}$, so that $vgx=aux$. If $a$ were in $K_{\ell-1}$, then $g=v^{-1}au$ would be in $P_\ell$, in
contradiction to (A). So $a\neq e$, and $aux$ and $ux$ are not equivalent for $F_{\ell-1}$. Let $\ell'\geq\ell$ be the first round with
$aux\mathrel{F_{\ell'}}ux$. Then $a\in X_{\ell'}$. If $\ell'>\ell$, then $a=vgu^{-1}\in U_{n(\ell)}K_\ell U_{n(\ell)}\subseteq P_{\ell'}$,
again in contradiction to (A). So $\ell'=\ell$. By (B) there are $Q,Q'\in\mathcal{Q}_\ell$ with $x,gx\in Q$ and $ux,vgx\in Q'$. Then $ux\in
U_{n(\ell)}Q\cap Q'$, and $Q=Q'$ by (C). So $ux$ and $x$ are in the same class of $F_\ell$, and $ux\mathrel Fx$.

*Returns to the sets $A_n$.* Let $n$ be a stage with $\mu(A_n)>0$, let $A=A_n$, $k=k_n$, and let $q$ be a map from $G$ to a set with at most
$n$ elements. We show that there are a Borel set $A'\subseteq A$ with $\mu(A')>\frac{33}{64}\mu(A)$ and an injective Borel map
$\vartheta\colon A'\to A$ such that for every $x\in A'$ there are $a_1,a_2\in G$ with $\vartheta(x)=a_2a_1^{-1}x$, $q(a_1)=q(a_2)$,
$\vartheta(x)\mathrel Fx$, $\widetilde c(\vartheta(x),x)=k$, and such that $a_2a_1^{-1}$ belongs to a set $X_\ell$ with $n(\ell)=n$.

The points of $A$ that are in no member of a set $\mathcal{Q}_\ell$ of the stage $n$ are of the form $hz$ with $h\in D_\pi$ and a point
$z\in Z_\pi$ that is still unused at the end. So they form a set of measure at most $ND_*\delta<\frac14\mu(A)$. Consider a round of the
stage, with the pattern $\pi$, the elements $s_1,\dots,s_m$, and the sets $V_r$. The points of $A$ in the sets $Q_z$ with $z\in V$ are the
points $hs_iz$ with $h\in J_\pi$. Let $h\in J_\pi$ and $r\in L^m$. We define an injective map $\tau=\tau_{h,r}$ from a subset of
$\{1,\dots,m\}$ to $\{1,\dots,m\}$ such that, for all $i$ in its domain and with $t=\beta_h^{-1}k\beta_h$,

$$
\tau(i)\neq i,\qquad q(hs_{\tau(i)})=q(hs_i),\qquad r_{\tau(i)}=t\,r_i .
$$

For $c\in q(G)$ let $I_c=\{i:q(hs_i)=c\}$ and $m_c=|I_c|$. If $k=e$, then $t=e$ and $r_i=e$ for all $i$, and $\tau$ is a cyclic permutation
on every set $I_c$ with at least two elements. Its domain has at least $m-n>\frac{11}{16}m$ elements. If $k\neq e$, then $t\neq e$. For
$c\in q(G)$ and $l\in L$ let $N_{c,l}(r)$ be the number of the $i\in I_c$ with $r_i=l$. For all $c$ and all $l\in L$ with $tl\in L$ let
$\tau$ map the $\min\{N_{c,l}(r),N_{c,tl}(r)\}$ smallest $i\in I_c$ with $r_i=l$ in their order to the smallest $j\in I_c$ with $r_j=tl$.
This is an injective map, since $l$ is determined by $r_j$.

For the average over all $r\in L^m$ of the number of elements in the domain of $\tau_{h,r}$ we use the mean square deviation

$$
f^{-m}\sum_{r\in L^m}\Big(N_{c,l}(r)-\frac{m_c}f\Big)^2=m_c\,\frac1f\Big(1-\frac1f\Big)\leq\frac{m_c}f,
$$

which holds because the functions $r\mapsto1_{\{r_i=l\}}-\frac1f$ for different $i$ are orthogonal. By {prf:ref}`prop-cauchy-schwarz` the
average of $|N_{c,l}-m_c/f|$ is at most $\sqrt{m_c/f}$. With {eq}`eq-esr-almost-invariant-labels` and $\min\{x,y\}\geq s-|x-s|-|y-s|$ the
number of elements in the domain is at least

$$
\sum_c\Big(\frac34f\cdot\frac{m_c}f-2\sum_{l\in L}\Big|N_{c,l}(r)-\frac{m_c}f\Big|\Big),
$$

and so its average is at least

$$
\frac34m-2\sum_c\sqrt{fm_c}\geq\frac34m-2\sqrt{nfm}>\frac34m-\frac m{16}=\frac{11}{16}m,
$$

by the Cauchy–Schwarz inequality for the at most $n$ elements $c$ of $q(G)$ and since $1024\,nf<m$. So in both cases the average is greater
than $\frac{11}{16}m$.

Let $A'$ be the set of the points $hs_iz$ with $h\in J_\pi$, $z\in V_r$, $r\in L^m$, and $i$ in the domain of $\tau_{h,r}$, for all rounds
of the stage, and let $\vartheta(hs_iz)=hs_jz$ with $j=\tau_{h,r}(i)$. By (C) and (E) this is a well defined injective Borel map from the
Borel set $A'\subseteq A$ to $A$. We have $\vartheta(hs_iz)=a_2a_1^{-1}hs_iz$ with $a_1=hs_i$ and $a_2=hs_j$, so that $q(a_1)=q(a_2)$ and
$a_2a_1^{-1}\in X_\ell$, where $\ell$ is the round. The label of the pair is

$$
b_\ell(hs_jz)\,b_\ell(hs_iz)^{-1}=\beta_hr_j(\beta_hr_i)^{-1}=\beta_ht\beta_h^{-1}=k.
$$

The part of $A'$ that belongs to one round and to $h\in J_\pi$ has the measure

$$
\sum_{r\in L^m}|\operatorname{dom}\tau_{h,r}|\,\mu(V_r)=\eta f^{-m}\sum_{r\in L^m}|\operatorname{dom}\tau_{h,r}|>\tfrac{11}{16}m\eta,
$$

while the points $hs_iz$ with $z\in V$ and $1\leq i\leq m$ form a set of measure $m\eta$. By summation
$\mu(A')>\frac{11}{16}\cdot\frac34\mu(A)=\frac{33}{64}\mu(A)$.

*Controlled returns.* Let $A\subseteq B$ be an arbitrary Borel set with $\mu(A)>0$, let $k\in\Gamma$, let $D\subseteq G$ be finite, and let
$q\colon G\to Q$ be a map to a finite set. Let $\varepsilon=\mu(A)/192$, and let $\widehat A\in\mathcal{D}$ satisfy
$\mu(A\mathbin{\triangle}\widehat A)<\varepsilon$. By (A) every element of $D$ is in at most one set $X_\ell$. So there is a stage $n$ with
$(A_n,k_n)=(\widehat A,k)$ and $n\geq|Q|$ such that no element of $D$ is in a set $X_\ell$ with $n(\ell)=n$. Let $\vartheta\colon
A'\to\widehat A$ be the map of the preceding paragraphs, and let $A_0=\{x\in A'\cap A:\vartheta(x)\in A\}$. The map $\vartheta$ preserves
$\mu$, since it is injective and moves the points inside the classes of the relation $E$, which preserves $\mu$
({prf:ref}`prop-criteria-for-pmp-equivalence-relations`(1)). So

$$
\mu(A_0)\geq\mu(A')-2\mu(\widehat A\setminus A)>\tfrac{33}{64}(\mu(A)-\varepsilon)-2\varepsilon>\tfrac12\mu(A),
$$

because $\frac1{64}\mu(A)=3\varepsilon>(2+\frac{33}{64})\varepsilon$. So the restriction of $\vartheta$ to $A_0$ has the properties in
{prf:ref}`def-labelled-subrelation`(3).

*The invariant set.* Since $w_F$ is in $\ell^2(G)$, it vanishes at infinity. Let $B_0$ be the set of the points $x\in B$ for which $[x]_E$
contains infinitely many classes of $F$. By {prf:ref}`prop-classes-of-a-labelled-subrelation`(2) it is an invariant Borel set of measure
$1$. The restriction of $(F,\widetilde c)$ to $B_0$ has property (a). The relation remains hyperfinite, the weight does not change, and
property (c) and the controlled returns, for Borel sets $A\subseteq B_0$, are inherited.
:::

The relation $E$ need not be hyperfinite, and $G$ need not be amenable. The amenability of $\Gamma$ is used only for
{eq}`eq-esr-almost-invariant-labels`.

(sec-esr-construction)=
## The extension

In the following definition the subrelation need not be sparse, and it may have finitely many classes in every orbit.

:::{prf:definition} Extension over a subrelation
:label: def-extension-over-a-subrelation

Let $G$ be a countably infinite group with a strictly free action on a standard Borel space $B$ by Borel maps that preserve the probability
measure $\mu$, let $E$ be its orbit equivalence relation, and let $(F,\widetilde c)$ be a labelled subrelation of $E$ with labels in the
countable group $\Gamma$. Let $N\in\{1,2,3,\dots\}\cup\{\infty\}$ be such that every class of $E$ contains exactly $N$ classes of $F$, and
let $I=\{i\in\mathbb{N}:i<N\}$. Let $g_0,g_1,g_2,\dots$ be a sequence with $\{g_n:n\in\mathbb{N}\}=G$ and $g_0=e$.

1. For $x\in B$ let $t_0(x)=e$, and for $i\in I$ with $i\geq1$ let $t_i(x)=g_n$ for the smallest $n$ such that $g_nx$ is not equivalent for
   $F$ to any of the points $t_j(x)x$ with $j<i$. The points $z_i(x)=t_i(x)x$ with $i\in I$ are the *representatives* of the classes of $F$
   in $[x]_E$, as they are seen from $x$.
1. For $g\in G$ and $x\in B$ let $\sigma(g,x)\colon I\to I$ be the map, and for $i\in I$ let $\gamma_i(g,x)\in\Gamma$ be the label, with

   $$
     z_{\sigma(g,x)(i)}(gx)\mathrel Fz_i(x),\qquad\gamma_i(g,x)=\widetilde c\big(z_{\sigma(g,x)(i)}(gx),z_i(x)\big).
   $$
1. Let $\rho$ be an action of $\Gamma$ on a standard probability space $(Y,\nu)$ by Borel maps that preserve $\nu$. The *extension of the
   action on $B$ by $\rho$ over* $(F,\widetilde c)$ is the action $X(\rho)$ of $G$ on the standard probability space $(B\times
   Y^I,\mu\otimes\nu^I)$ with

   $$
     g(x,y)=(gx,\alpha_\rho(g,x)y),\quad(\alpha_\rho(g,x)y)_{\sigma(g,x)(i)}=\rho(\gamma_i(g,x))y_i\quad(i\in I).
   $$ (eq-esr-extension)
:::

The points $z_i(x)$ form a transversal of $F$ in $[x]_E$. By construction they are pairwise not equivalent. Suppose that $g_nx$ is not
equivalent to any of them. Then $g_n$ was a candidate in every step. So the elements $t_i(x)$ with $i\in I$ are among $g_0,\dots,g_{n-1}$,
and $I$ is finite. But then the $N$ representatives meet all $N$ classes, which is a contradiction. It follows that $\sigma(g,x)$ is well
defined and that it is a permutation of $I$. The maps $t_i$, $\sigma(g,\cdot)(i)$, and $\gamma_i(g,\cdot)$ from $B$ to countable sets are
Borel, because $F$ is a Borel set and $\widetilde c$ is a Borel map. That {eq}`eq-esr-extension` defines an action is part (1) of the next
proposition. The notation $X(\rho)$ does not mention the sequence $(g_n)$, which is fixed once for $(F,\widetilde c)$ and is the same for
all $\rho$. By part (2) of the next proposition another sequence gives an isomorphic action. The *base* of $X(\rho)$ is the action on $B$.
The point $y_i$ is attached to the class of the $i$-th representative.

:::{prf:proposition} Elementary properties of the extension
:label: prop-extension-free-and-continuous

Let $B$, $\mu$, $(F,\widetilde c)$, $\Gamma$, $I$, and the sequence $(g_n)$ be as in {prf:ref}`def-extension-over-a-subrelation`, and let
$\rho$ be an action of $\Gamma$ on the standard probability space $(Y,\nu)$ by Borel maps that preserve $\nu$.

1. The maps $\alpha_\rho(g,x)$ form a cocycle of automorphisms of $(Y^I,\nu^I)$ over the action on $B$. So $X(\rho)$ is an action of $G$ by
   Borel maps that preserve $\mu\otimes\nu^I$, and the projection $(x,y)\mapsto x$ is a factor map to the action on $B$. The action
   $X(\rho)$ is strictly free.
1. For $(x,y)\in B\times Y^I$ let $f_{x,y}\colon[x]_E\to Y$ be the map with $f_{x,y}(z)=\rho(\widetilde c(z,z_i(x)))y_i$ for $z\mathrel
   Fz_i(x)$. The maps $f\colon[x]_E\to Y$ of this form are those with $f(z)=\rho(\widetilde c(z,z'))f(z')$ for all $z,z'\in[x]_E$ with
   $z\mathrel Fz'$, and $y$ is determined by $x$ and $f_{x,y}$. For $g\in G$ we have

   $$
     (x',y')=g(x,y)\qquad\text{if and only if}\qquad x'=gx\ \text{ and }\ f_{x',y'}=f_{x,y}.
   $$

   If the sequence $(g_n)$ is replaced by another one, the new action is isomorphic to $X(\rho)$ by a bijective Borel map of the form
   $(x,y)\mapsto(x,\Phi(x)y)$ that preserves $\mu\otimes\nu^I$.
1. For $i\in I$ the coordinate with the index $0$ of the point $t_i(x)(x,y)$ is $y_i$. If $gx\mathrel Fx$, then $\sigma(g,x)(0)=0$, and the
   coordinate with the index $0$ of $g(x,y)$ is $\rho(\widetilde c(gx,x))y_0$.
1. Let $\rho'$ be an action of $\Gamma$ on a standard probability space $(Y',\nu')$ by Borel maps that preserve $\nu'$, and let
   $S\in\operatorname{Iso}(Y,Y')$ satisfy $\rho'(k)=S\rho(k)S^{-1}$ in $\operatorname{Aut}(Y',\nu')$ for every $k\in\Gamma$. Then
   $(x,y)\mapsto(x,(Sy_i)_{i\in I})$ is an isomorphism modulo null sets from $X(\rho)$ to $X(\rho')$. In particular the homomorphism from
   $G$ to $\operatorname{Aut}(B\times Y^I,\mu\otimes\nu^I)$ that belongs to $X(\rho)$ depends only on the homomorphism from $\Gamma$ to
   $\operatorname{Aut}(Y,\nu)$ that belongs to $\rho$.
1. The map $\rho\mapsto X(\rho)$ from $\operatorname{Act}_\Gamma(Y,\nu)$ to $\operatorname{Act}_G(B\times Y^I,\mu\otimes\nu^I)$ is
   continuous.
:::

:::{prf:proof}
(2) For $z\mathrel Fz'\mathrel Fz_i(x)$ we have $\widetilde c(z,z_i(x))=\widetilde c(z,z')\widetilde c(z',z_i(x))$, which gives the equation
for $f=f_{x,y}$. Moreover $f_{x,y}(z_i(x))=y_i$, since $\widetilde c(z_i(x),z_i(x))=e$. So $y$ is determined by $x$ and $f_{x,y}$, and a map
$f$ that satisfies the equation is $f_{x,y}$ for $y_i=f(z_i(x))$. Let $(x',y')=g(x,y)$, and let $z\in[x]_E$. Let $z\mathrel Fz_i(x)$ and
$j=\sigma(g,x)(i)$, so that $z\mathrel Fz_j(gx)$. Then

$$
f_{x',y'}(z)=\rho(\widetilde c(z,z_j(gx)))y'_j=\rho\big(\widetilde c(z,z_j(gx))\,\widetilde c(z_j(gx),z_i(x))\big)y_i=f_{x,y}(z).
$$

Conversely let $x'=gx$ and $f_{x',y'}=f_{x,y}$. Then $(x',y')$ and $g(x,y)$ have the same first coordinate $x'$ and define the same map on
$[x']_E$. So they are equal. For the last claim let $z'_i(x)$ be the representatives for the second sequence. The number $N$ does not depend
on the sequence. The map $(x,y)\mapsto(x,y')$ with $y'_j=f_{x,y}(z'_j(x))$ for $j\in I$ assigns to $(x,y)$ the point that belongs to the
same map $f$ for the second sequence. So it is bijective and commutes with the two actions. It is a Borel map, and its inverse is of the
same form. For fixed $x$ we have $y'_j=\rho(\widetilde c(z'_j(x),z_i(x)))y_i$, where $z'_j(x)\mathrel Fz_i(x)$, and $j\mapsto i$ is a
permutation of $I$. As in the proof of (1) this is an automorphism $\Phi(x)$ of $(Y^I,\nu^I)$, and by {prf:ref}`thm-tonelli` the map
preserves $\mu\otimes\nu^I$.

(1) For fixed $g$ and $x$ the map $\alpha_\rho(g,x)$ is the composition of the map $(y_i)_i\mapsto(\rho(\gamma_i(g,x))y_i)_i$ and of a
permutation of the coordinates. The first one is bijective and preserves $\nu^I$ by {prf:ref}`prop-rules-for-infinite-products`(3), and the
second one does so by the uniqueness in {prf:ref}`thm-infinite-product-measures`. The map $(x,y)\mapsto\alpha_\rho(g,x)y$ is Borel, because
$\sigma(g,\cdot)(i)$ and $\gamma_i(g,\cdot)$ are Borel maps to countable sets. By (2) the points $g(h(x,y))$ and $(gh)(x,y)$ have the same
first coordinate $ghx$ and define the same map $f_{x,y}$ on $[x]_E$. So they are equal, and this says that
$\alpha_\rho(gh,x)=\alpha_\rho(g,hx)\alpha_\rho(h,x)$. Now {prf:ref}`prop-skew-product-preserves-the-measure`(1) gives the assertions on the
action and on the projection. If $g(x,y)=(x,y)$, then $gx=x$ and so $g=e$.

(3) Let $g=t_i(x)$. Then $gx=z_i(x)$, and the representative with the index $0$ that is seen from $gx$ is $gx$ itself. So $f_{x,y}(gx)$ is
both the coordinate of $g(x,y)$ with the index $0$ and $y_i$. If $gx\mathrel Fx$, then $z_0(gx)=gx\mathrel Fx=z_0(x)$, and the claim is
{eq}`eq-esr-extension` for $i=0$.

(4) Choose Borel maps $S\colon Y\to Y'$ and $S^-\colon Y'\to Y$ that represent $S$ and $S^{-1}$. By
{prf:ref}`prop-rules-for-infinite-products`(3) and {prf:ref}`thm-tonelli` the map $\Psi(x,y)=(x,(Sy_i)_i)$ and the map that is defined in
the same way by $S^-$ preserve the measures. They are inverse to each other almost everywhere, since $I$ is countable. For $k\in\Gamma$ we
have $S\rho(k)u=\rho'(k)Su$ for almost every $u\in Y$. As $I$ and $\Gamma$ are countable, for almost every $(x,y)$ this holds for all
$k\in\Gamma$ and all $u=y_i$, and then $\Psi(g(x,y))=g\Psi(x,y)$ for all $g\in G$ by {eq}`eq-esr-extension`. The last claim is the case in
which $S$ is the identity map of $Y$.

(5) By (4) the map is defined. The two spaces are metrisable ({prf:ref}`prop-space-of-actions-of-a-countable-group`(2)). Let $\rho_n\to\rho$
in $\operatorname{Act}_\Gamma(Y,\nu)$, let $g\in G$ and $x\in B$, and let $M=\{y\in Y^I:y_i\in M_i\text{ for }i\in J\}$ with a finite set
$J\subseteq I$ and Borel sets $M_i\subseteq Y$. The set $\alpha_\rho(g,x)M$ consists of the $y$ with
$y_{\sigma(g,x)(i)}\in\rho(\gamma_i(g,x))M_i$ for $i\in J$. Hence

$$
\nu^I\big(\alpha_{\rho_n}(g,x)M\mathbin{\triangle}\alpha_\rho(g,x)M\big)
\leq\sum_{i\in J}\nu\big(\rho_n(\gamma_i(g,x))M_i\mathbin{\triangle}\rho(\gamma_i(g,x))M_i\big)\to0.
$$

The sets $M$ of this form generate the Borel sets of $Y^I$. By {prf:ref}`prop-convergence-of-automorphisms` the left side tends to $0$ for
every Borel set $M\subseteq Y^I$. Now {prf:ref}`prop-continuity-of-skew-products-in-the-fibre-map`(1) shows that the automorphisms of
$B\times Y^I$ that are given by $g$ in the actions $X(\rho_n)$ converge to that in $X(\rho)$. This holds for every $g\in G$.
:::

By (2) the points of $B\times Y^I$ can be regarded as pairs $(x,f)$ of a point $x$ and of a map $f$ on its orbit that is equivariant along
$F$, and $G$ acts by $g(x,f)=(gx,f)$. So the extension only changes the point from which the orbit is seen.

:::{prf:example} Extreme subrelations
:label: ex-extensions-over-extreme-subrelations

Let $G$, $B$, $\mu$, $E$, $\Gamma$, and $\rho$ be as in {prf:ref}`def-extension-over-a-subrelation`.

1. Let $F$ be the relation of equality, with $\widetilde c(x,x)=e$. Then $w_F(g)=0$ for $g\neq e$, every class of $F$ is a point, and the
   maps $f$ in {prf:ref}`prop-extension-free-and-continuous`(2) are all maps $[x]_E\to Y$. For $\eta\in Y^G$ and $x\in B$ let
   $f(g^{-1}x)=\eta(g)$. If $\eta$ belongs to $f$ and to $x$, then the function that belongs to $f$ and to $hx$ is $g\mapsto
   f(g^{-1}hx)=\eta(h^{-1}g)$. So $X(\rho)$ is isomorphic to the product of the action on $B$ and of the Bernoulli action of $G$ on
   $(Y^G,\nu^G)$. It does not depend on $\rho$.
1. Let $F=E$. Then $w_F(g)=1$ for all $g$, $N=1$, and $\widetilde c(gx,x)=c(g,x)$ for a strict cocycle $c$ of the action on $B$. The
   extension is the skew product $g(x,y)=(gx,\rho(c(g,x))y)$ on $B\times Y$.
1. Let $G=\mathbb{Z}$ act by the powers of a bijective Borel map $T$ of $B$ that preserves $\mu$ and has no periodic points, let
   $F=\{(T^{2n}x,x):n\in\mathbb{Z},\ x\in B\}$, and let $\widetilde c(T^{2n}x,x)=n\in\mathbb{Z}$. Then $N=2$. Let $\rho(n)=S^n$ for a
   bijective Borel map $S$ of $Y$ that preserves $\nu$. For a sequence that begins with $0,1$ the representatives are $z_0(x)=x$ and
   $z_1(x)=Tx$. Since $z_0(Tx)=z_1(x)$ and $z_1(Tx)=T^2x$ has the label $1$ over $z_0(x)=x$, the element $1\in\mathbb{Z}$ acts by

   $$
     (x,y_0,y_1)\mapsto(Tx,y_1,Sy_0).
   $$

None of these subrelations is both sparse and has controlled returns. In (1) there are no controlled returns, because $gx\mathrel Fx$ only
for $g=e$. In (2) and (3) the subrelation is not sparse, because there are only finitely many classes of $F$ in a class of $E$.
:::

:::{prf:proposition} A closed set of extensions
:label: prop-extension-map-is-a-closed-embedding

Let $B$, $\mu$, $(F,\widetilde c)$, $\Gamma$, and $I$ be as in {prf:ref}`def-extension-over-a-subrelation`, let $(Y,\nu)$ be a standard
probability space, and let $m=\mu\otimes\nu^I$. Suppose that for every $k\in\Gamma$ there is $g\in G$ such that the set $A=\{x\in
B:gx\mathrel Fx,\ \widetilde c(gx,x)=k\}$ satisfies $\mu(A)>0$. This is so if $(F,\widetilde c)$ has controlled returns. Then

$$
m\Big((A\times Y^I)\cap\big(g_\rho^{-1}(\widehat M)\mathbin{\triangle}g_{\rho'}^{-1}(\widehat M)\big)\Big)
=\mu(A)\,\nu\big(\rho(k)^{-1}(M)\mathbin{\triangle}\rho'(k)^{-1}(M)\big)
$$ (eq-esr-distance-of-inputs)

for such $k$, $g$, and $A$, for all $\rho,\rho'\in\operatorname{Act}_\Gamma(Y,\nu)$ and all Borel sets $M\subseteq Y$, where $\widehat
M=\{(x,y):y_0\in M\}$ and where $g_\rho$ and $g_{\rho'}$ are the maps by which $g$ acts in $X(\rho)$ and in $X(\rho')$. The map $\rho\mapsto
X(\rho)$ is a homeomorphism from $\operatorname{Act}_\Gamma(Y,\nu)$ onto a closed subset of $\operatorname{Act}_G(B\times Y^I,m)$.
:::

:::{prf:proof}
Let $(F,\widetilde c)$ have controlled returns, and let $k\in\Gamma$. {prf:ref}`def-labelled-subrelation`(3), for the set $B$, gives a Borel
set $A_0$ of positive measure such that for every $x\in A_0$ there is $g\in G$ with $gx\mathrel Fx$ and $\widetilde c(gx,x)=k$. Since $G$ is
countable, one $g$ is possible for all $x$ in a subset of positive measure. So the hypothesis is satisfied. For $x\in A$ the coordinate of
$g_\rho(x,y)$ with the index $0$ is $\rho(k)y_0$, by {prf:ref}`prop-extension-free-and-continuous`(3). This gives
{eq}`eq-esr-distance-of-inputs`.

The map is continuous by {prf:ref}`prop-extension-free-and-continuous`(5). Let $\rho_n\in\operatorname{Act}_\Gamma(Y,\nu)$ be such that
$X(\rho_n)$ converges to $\xi\in\operatorname{Act}_G(B\times Y^I,m)$. Let $k\in\Gamma$ and $g$, $A$ be as above, and let $M\subseteq Y$ be a
Borel set. The classes of the sets $g_{\rho_n}^{-1}(\widehat M)$ converge in the measure algebra, because the inversion of automorphisms is
continuous. By {eq}`eq-esr-distance-of-inputs` $(\rho_n(k)^{-1}(M))_n$ is a Cauchy sequence. The same holds for $k^{-1}$, that is, for the
sets $\rho_n(k)(M)$. By {prf:ref}`prop-cauchy-criterion-for-automorphisms` $\rho_n(k)$ converges in $\operatorname{Aut}(Y,\nu)$ to an
element $\rho(k)$. As the composition is continuous, $\rho$ is a homomorphism, and $\rho_n\to\rho$ in $\operatorname{Act}_\Gamma(Y,\nu)$. By
continuity $X(\rho_n)\to X(\rho)$, and so $\xi=X(\rho)$. This shows that the image is closed. The map is injective: if $X(\rho)=X(\rho')$,
then by {eq}`eq-esr-distance-of-inputs` $\rho(k)^{-1}(M)$ and $\rho'(k)^{-1}(M)$ are equal almost everywhere for all $M$ and $k$, and so
$\rho=\rho'$ by {prf:ref}`thm-automorphisms-and-the-measure-algebra`. Finally, if $X(\rho_n)\to X(\rho')$, then the limit $\rho$ constructed
above satisfies $X(\rho)=X(\rho')$, so that $\rho_n\to\rho=\rho'$. So the inverse map is continuous.
:::

(sec-esr-mixing)=
## Mixing, spectrum, and entropy

The coordinates that are seen from $gx$ and from $x$ are different, except for those that belong to the same class of $F$. If the weight of
$F$ is small at $g$, this seldom happens.

:::{prf:proposition} The extension is mixing
:label: prop-extension-mixing-of-every-order

Let $B$, $\mu$, $(F,\widetilde c)$, $\Gamma$, and $I$ be as in {prf:ref}`def-extension-over-a-subrelation`, let $(Y,\nu)$ be a standard
probability space, and let $m=\mu\otimes\nu^I$. For an action $\rho$ of $\Gamma$ on $(Y,\nu)$ by Borel maps that preserve $\nu$ and for
$g\in G$ let $g_\rho$ be the map by which $g$ acts in $X(\rho)$. Let $k\in\mathbb{N}$.

1. If the action on $B$ is mixing of order $k$ and the weight $w_F$ vanishes at infinity, then $X(\rho)$ is mixing of order $k$ for every
   $\rho$.
1. The mixing in (1) is uniform in $\rho$: under the hypotheses of (1) there is, for all Borel sets $M_0,\dots,M_k\subseteq B\times Y^I$ and
   every $\varepsilon>0$, a finite set $K\subseteq G$ such that

   $$
     \Big|m\Big(\bigcap_{l=0}^k(g_l)_\rho^{-1}(M_l)\Big)-\prod_{l=0}^km(M_l)\Big|<\varepsilon
   $$

   for all $\rho$ and all $g_0,\dots,g_k\in G$ with $g_lg_{l'}^{-1}\notin K$ for $l\neq l'$.
1. Suppose that there is a Borel set $M\subseteq Y$ with $0<\nu(M)<1$ and $\nu(\rho(\gamma)^{-1}(M)\mathbin{\triangle}M)=0$ for all
   $\gamma\in\Gamma$, for example because $\rho$ is the trivial action and $\nu$ is not concentrated at a point. If $X(\rho)$ is mixing,
   then $w_F$ vanishes at infinity.
:::

:::{prf:proof}
(2) and (1) Let $\mathcal{S}$ be the set of the sets

$$
M=\{(x,y):x\in A,\ y_i\in M_i\text{ for }i\in J\}
$$

with a finite set $J\subseteq I$, Borel sets $M_i\subseteq Y$, and a Borel set $A\subseteq B$ on which every map $t_i$ with $i\in J$ is
constant. Since the maps $t_i$ are Borel maps to a countable set, $\mathcal{S}$ together with the empty set is a semiring that generates the
Borel sets of $B\times Y^I$, and $B\times Y^I\in\mathcal{S}$, with $J=\varnothing$. So every Borel set can be approximated in measure by
finite disjoint unions of sets in $\mathcal{S}$ ({prf:ref}`thm-approximation-by-generators`). By
{prf:ref}`lem-correlations-and-distances-of-sets` the number in the absolute value in (2) changes by at most $2\sum_l\varepsilon_l$ if each
$M_l$ is replaced by a set $M_l'$ with $m(M_l\mathbin{\triangle}M_l')\leq\varepsilon_l$. This bound does not depend on $\rho$. Moreover this
number is additive in each of the sets $M_l$ for disjoint unions. So it is enough to prove (2) for nonempty sets $M_l\in\mathcal{S}$. Let
$M_l$ be given by $A_l$, $J_l$, and the sets $M_{l,i}$, let $s_{l,i}$ be the value of $t_i$ on $A_l$ for $i\in J_l$, and let
$p_l=\prod_{i\in J_l}\nu(M_{l,i})$, so that $m(M_l)=\mu(A_l)p_l$.

Let $g_0,\dots,g_k\in G$, and let $x\in B$ satisfy $g_lx\in A_l$ for all $l$. For $l\in\{0,\dots,k\}$ and $j\in J_l$ let $i_l(j)$ be the
index with $z_{i_l(j)}(x)\mathrel Fz_j(g_lx)=s_{l,j}g_lx$. By {eq}`eq-esr-extension` the point $g_l(x,y)$ is in $M_l$ if and only if, for
all $j\in J_l$, the coordinate $y_{i_l(j)}$ is in a certain set $\rho(\gamma)^{-1}(M_{l,j})$ with $\gamma\in\Gamma$, which has the measure
$\nu(M_{l,j})$. For fixed $l$ the indices $i_l(j)$ are different. Let $O$ be the set of the $x\in B$ for which there are $l\neq l'$, $j\in
J_l$, and $j'\in J_{l'}$ with $s_{l,j}g_lx\mathrel Fs_{l',j'}g_{l'}x$. If $x\notin O$, then all indices $i_l(j)$ with $0\leq l\leq k$ and
$j\in J_l$ are different, and by the independence of the coordinates the set of the $y$ with $g_l(x,y)\in M_l$ for all $l$ has the measure
$p_0\cdots p_k$. For $x\in O$ its measure is in any case in $[0,1]$. By {prf:ref}`thm-tonelli`

$$
\begin{aligned}
&\Big|m\Big(\bigcap_l(g_l)_\rho^{-1}(M_l)\Big)-\mu\Big(\bigcap_lg_l^{-1}(A_l)\Big)p_0\cdots p_k\Big|\\
&\qquad\leq\mu(O)\leq\sum_{l\neq l'}\sum_{j\in J_l,\,j'\in J_{l'}}w_F(s_{l,j}g_lg_{l'}^{-1}s_{l',j'}^{-1}),
\end{aligned}
$$

where the last inequality is {prf:ref}`prop-classes-of-a-labelled-subrelation`(1). The right side does not depend on $\rho$. It is a finite
sum, and since $w_F$ vanishes at infinity, there is a finite set $K_1\subseteq G$ such that it is less than $\varepsilon/2$ if
$g_lg_{l'}^{-1}\notin K_1$ for $l\neq l'$. As the action on $B$ is mixing of order $k$, there is a finite set $K_2$ such that
$|\mu(\bigcap_lg_l^{-1}(A_l))-\prod_l\mu(A_l)|<\varepsilon/2$ if $g_lg_{l'}^{-1}\notin K_2$ for $l\neq l'$. So $K=K_1\cup K_2$ has the
property in (2). This proves (2), and (1) follows.

(3) Let $p=\nu(M)$ and $\widehat M=\{(x,y):y_0\in M\}$. Let $g\in G$. If $gx\mathrel Fx$, then the coordinate of $g(x,y)$ with the index $0$
is $\rho(\widetilde c(gx,x))y_0$, and for almost every $y$ it is in $M$ if and only if $y_0\in M$. If $gx$ and $x$ are not equivalent for
$F$, then this coordinate is $\rho(\gamma)y_i$ with an index $i\neq0$ and $\gamma\in\Gamma$ that depend on $x$. So

$$
m\big(\widehat M\cap g_\rho^{-1}(\widehat M)\big)=w_F(g)\,p+(1-w_F(g))\,p^2=p^2+w_F(g)\,p(1-p).
$$

If $X(\rho)$ is mixing, then the left side tends to $p^2$ as $g$ tends to infinity, and so $w_F(g)$ tends to $0$.
:::

For $\Gamma\neq\{e\}$ and trivial $\rho$, item (1) shows that a mixing action can have the trivial action of $\Gamma$ as the action on the
fibre. In a skew product with a fibre that is not a point the trivial action on the fibre always gives sets that are invariant under $G$ and
not trivial.

:::{prf:proposition} Uniform continuity of correlations
:label: prop-uniform-continuity-of-correlations

Let $B$, $\mu$, $(F,\widetilde c)$, $\Gamma$, and $I$ be as in {prf:ref}`def-extension-over-a-subrelation`, let $(Y,\nu)$ be a standard
probability space, let $m=\mu\otimes\nu^I$, and let $g_\rho$ be the map by which $g\in G$ acts in $X(\rho)$. Suppose that $w_F$ vanishes at
infinity and that the action on $B$ is mixing of order $k\in\mathbb{N}$. If $\rho_n\to\rho$ in $\operatorname{Act}_\Gamma(Y,\nu)$, then for
all Borel sets $M_0,\dots,M_k\subseteq B\times Y^I$

$$
\sup_{g_0,\dots,g_k\in G}\Big|m\Big(\bigcap_{i=0}^k(g_i)_{\rho_n}^{-1}(M_i)\Big)-m\Big(\bigcap_{i=0}^k(g_i)_\rho^{-1}(M_i)\Big)\Big|\longrightarrow0\qquad(n\to\infty).
$$
:::

:::{prf:proof}
Suppose that this is false. After passing to a subsequence there are $\varepsilon>0$ and tuples $(g_0(n),\dots,g_k(n))$ for which the
difference is at least $\varepsilon$ for every $n$. A sequence in a countable group has a constant subsequence or tends to infinity. So we
may pass to a further subsequence for which each of the sequences $(g_i(n)g_j(n)^{-1})_n$ is constant or tends to infinity. Write $i\sim j$
if it is constant. This is an equivalence relation on $\{0,\dots,k\}$. Choose a representative $i_a$ in each of its classes $a=0,\dots,r$,
where $r\leq k$. For $i$ in the class $a$ let $u_i=g_i(n)g_{i_a}(n)^{-1}$, which does not depend on $n$. Let

$$
N_a^{(n)}=\bigcap_{i\in a}(u_i)_{\rho_n}^{-1}(M_i),\qquad N_a=\bigcap_{i\in a}(u_i)_\rho^{-1}(M_i),
$$

so that $\bigcap_i(g_i(n))_{\rho_n}^{-1}(M_i)=\bigcap_a(g_{i_a}(n))_{\rho_n}^{-1}(N_a^{(n)})$, and similarly for $\rho$. By
{prf:ref}`prop-extension-free-and-continuous`(5) $m(N_a^{(n)}\mathbin{\triangle}N_a)\to0$. So we may replace $N_a^{(n)}$ by $N_a$ with an
error that tends to $0$. For $a\neq a'$ the sequence $(g_{i_a}(n)g_{i_{a'}}(n)^{-1})_n$ tends to infinity. The action on $B$ is mixing of
order $r$ ({prf:ref}`thm-lower-orders-of-mixing-for-actions`). By {prf:ref}`prop-extension-mixing-of-every-order`(2) both
$m(\bigcap_a(g_{i_a}(n))_{\rho_n}^{-1}(N_a))$ and $m(\bigcap_a(g_{i_a}(n))_\rho^{-1}(N_a))$ tend to $\prod_am(N_a)$. So the differences tend
to $0$, which is a contradiction.
:::

:::{prf:proposition} The Koopman representation of the extension
:label: prop-koopman-representation-of-the-extension

Let $B$, $\mu$, $(F,\widetilde c)$, $\Gamma$, and $I$ be as in {prf:ref}`def-extension-over-a-subrelation`, let $\rho$ be an action of
$\Gamma$ on the standard probability space $(Y,\nu)$ by Borel maps that preserve $\nu$, and let $M_B\subseteq L^2(\mu\otimes\nu^I)$ be the
subspace of the functions that depend only on $x\in B$. Let $V_\rho$ be the restriction of the Koopman representation of $X(\rho)$ to the
orthogonal complement of $M_B$.

1. If $\sum_{g\in G}w_F(g)^2<\infty$, then $V_\rho$ embeds in $\lambda^{(\mathbb{N})}$.
1. If $(F,\widetilde c)$ is sparse and there is a Borel set $M\subseteq Y$ with $0<\nu(M)<1$, then $V_\rho$ is equivalent to
   $\lambda^{(\mathbb{N})}$.

In particular, for a sparse labelled subrelation the Koopman representations of all extensions $X(\rho)$, for all standard probability
spaces $(Y,\nu)$ that do not consist of a point of measure $1$ and a null set, are equivalent to each other.
:::

:::{prf:proof}
Let $m=\mu\otimes\nu^I$, and let $\mathcal{H}$ be the orthogonal complement of $M_B$, which consists of the $\xi\in L^2(m)$ with
$\int\xi(x,y)\,d\nu^I(y)=0$ for almost every $x$. For all $\xi,\xi'\in\mathcal{H}$ we have $\langle
V_\rho(g)\xi,\xi'\rangle=\int\xi(w)\overline{\xi'(gw)}\,dm(w)$, since $g$ preserves $m$.

(1) Let $\mathcal{T}$ be the set of the functions

$$
\xi(x,y)=1_A(x)\prod_{i\in J}f_i(y_i)
$$

with a finite nonempty set $J\subseteq I$, bounded Borel functions $f_i\colon Y\to\mathbb{C}$ with $\int f_i\,d\nu=0$, and a Borel set
$A\subseteq B$ on which every map $t_i$ with $i\in J$ is constant. Then $\mathcal{T}\subseteq\mathcal{H}$. We show that $\mathcal{T}$ is
total in $\mathcal{H}$. By {prf:ref}`thm-approximation-by-generators` and {prf:ref}`thm-density-simple-functions`(3) the linear combinations
of the functions $1_A(x)\prod_{i\in J}1_{M_i}(y_i)$ with Borel sets $A\subseteq B$ and $M_i\subseteq Y$ and finite $J$ are dense in
$L^2(m)$. We write $1_{M_i}=\nu(M_i)+f_i$ and expand the product. This gives a multiple of $1_A(x)$, which is in $M_B$, and multiples of
products $1_A(x)\prod_{i\in J'}f_i(y_i)$ with nonempty sets $J'\subseteq J$, which are in $\mathcal{H}$. So the products of the second kind
are total in $\mathcal{H}$, because the orthogonal projection onto $\mathcal{H}$ is continuous. Finally $A$ is the disjoint union of
countably many Borel sets on which the maps $t_i$ with $i\in J'$ are constant, and the sum of the corresponding functions converges in
$L^2(m)$.

Let $\xi\in\mathcal{T}$ be given by $A$, $J$, and $(f_i)$, and $\xi'\in\mathcal{T}$ by $A'$, $J'$, and $(f_i')$, and let $s_i$ and $s_i'$ be
the values of $t_i$ on $A$ and on $A'$. Let $g\in G$ and $x\in A\cap g^{-1}(A')$. For $j\in J'$ let $i(j)$ be the index with
$z_{i(j)}(x)\mathrel Fz_j(gx)$. By {eq}`eq-esr-extension`

$$
\int\xi(x,y)\,\overline{\xi'(g(x,y))}\,d\nu^I(y)=\int\prod_{i\in J}f_i(y_i)\prod_{j\in J'}\overline{f_j'(\rho(\gamma_{i(j)}(g,x))y_{i(j)})}\,d\nu^I(y).
$$

The coordinates are independent, and $\rho$ preserves $\nu$. If there is an index that belongs to exactly one of the sets $J$ and
$\{i(j):j\in J'\}$, then the integral is $0$. Otherwise there are $i\in J$ and $j\in J'$ with $z_i(x)\mathrel Fz_j(gx)$, that is,
$s_ix\mathrel Fs_j'gx$. With $C=\prod_i\sup|f_i|\prod_j\sup|f_j'|$ and {prf:ref}`prop-classes-of-a-labelled-subrelation`(1) we obtain

$$
|\langle V_\rho(g)\xi,\xi'\rangle|\leq C\sum_{i\in J,\,j\in J'}w_F(s_j'gs_i^{-1}).
$$ (eq-esr-square-summable-bound)

The right side is a finite sum of functions in $\ell^2(G)$. The Hilbert space $L^2(m)$ is separable ({prf:ref}`prop-countably-generated`(3)
and {prf:ref}`prop-separability-lebesgue-spaces`(1)). So $V_\rho$ embeds in $\lambda^{(\mathbb{N})}$ by
{prf:ref}`prop-square-summable-coefficients`(1).

(2) By (1) and {prf:ref}`prop-square-summable-coefficients`(2) it is enough to embed $\lambda^{(\mathbb{N})}$ in $V_\rho$. Let
$\varphi=(1_M-\nu(M))/\sqrt{\nu(M)(1-\nu(M))}$, so that $\int\varphi\,d\nu=0$ and $\int\varphi^2\,d\nu=1$. As $w_F$ vanishes at infinity and
$G$ is infinite, there is $t\in G$ with $w_F(t)<1$. For the points $x$ in a set of positive measure, $tx$ is not equivalent to $x$ for $F$,
and so it is equivalent to $z_j(x)$ for some $j\geq1$. Choose $j\geq1$ such that the Borel set $A'$ of the $x\in B$ with $tx\mathrel
Fz_j(x)$ has positive measure. For $x\in A'$ the points $x$ and $tx$ are not equivalent for $F$. For a Borel set $A\subseteq A'$ let

$$
\xi_A(x,y)=1_A(x)\,\varphi(y_0)\,\varphi(y_j).
$$

This is a function in $\mathcal{H}$. Let $D$ be a finite set as in {prf:ref}`def-labelled-subrelation`(2)(c) for $U=\{t,t^{-1}\}$.

Let $g\in G$ with $g\notin D\cup t^{-1}D$, and let $A_1,A_2\subseteq A'$ be Borel sets. We show that $\langle
V_\rho(g)\xi_{A_1},\xi_{A_2}\rangle=0$. Let $x\in A_1$ and $gx\in A_2$. By the computation in (1) the integral of
$\xi_{A_1}(x,y)\xi_{A_2}(g(x,y))$ over $y$ can be different from $0$ only if the classes of $z_0(gx)$ and $z_j(gx)$ are, in some order,
those of $z_0(x)$ and $z_j(x)$. Since $x,gx\in A'$, these are the classes of $gx$ and $tgx$ and those of $x$ and $tx$. There are two cases.
If $gx\mathrel Fx$ and $tgx\mathrel Ftx$, then $tx\mathrel Fx$ by (c) with $u=v=t$, because $g\notin D$. If $gx\mathrel Ftx$ and
$tgx\mathrel Fx$, let $h=tg$. Then $hx\mathrel Fx$ and $t^{-1}hx\mathrel Ftx$, and so $tx\mathrel Fx$ by (c) with $u=t$ and $v=t^{-1}$,
because $h\notin D$. Both contradict $x\in A'$. So the integral is $0$ for every such $x$.

The set $T$ of the elements of $D\cup t^{-1}D$ that are different from $e$, together with their inverses, is finite. By
{prf:ref}`lem-borel-colouring-of-bounded-degree-graphs`, applied to the pairs $(x,gx)$ with $g\in T$, $B$ is a finite union of Borel sets
that do not contain two points $x$ and $gx$ with $g\in T$. One of them meets $A'$ in a set $A$ of positive measure. Since $\mu$ is atomless
({prf:ref}`prop-strictly-free-part-of-an-action`(1)), $A$ contains disjoint Borel sets $A_0,A_1,\dots$ of positive measure
({prf:ref}`cor-atomless-partitions`(1)). Let $\xi_r=\mu(A_r)^{-1/2}\xi_{A_r}$. For $g\neq e$ and $r,r'\in\mathbb{N}$ we have $\langle
V_\rho(g)\xi_r,\xi_{r'}\rangle=0$: for $g\in T$ there is no $x\in A$ with $gx\in A$, and for $g\notin T$ this was shown above. For $g=e$ the
inner product is $1$ if $r=r'$ and $0$ otherwise. So the vectors $V_\rho(g)\xi_r$ with $g\in G$ and $r\in\mathbb{N}$ form an orthonormal
family, because $\langle V_\rho(g)\xi_r,V_\rho(h)\xi_{r'}\rangle=\langle V_\rho(h^{-1}g)\xi_r,\xi_{r'}\rangle$. By
{prf:ref}`prop-square-summable-coefficients`(3) $\lambda^{(\mathbb{N})}$ embeds in $V_\rho$.

For the last claim note that $M_B$ is invariant and that the Koopman representation on $M_B$ is equivalent to that of the action on $B$,
which does not depend on $\rho$ and $Y$. If a standard probability space has no Borel set $M$ with $0<\nu(M)<1$, then $\nu$ is concentrated
at a point, since the Borel sets are generated by a sequence of sets that separates the points.
:::

:::{prf:proposition} Rokhlin entropy of the extension
:label: prop-rokhlin-entropy-of-the-extension

Let $B$, $\mu$, $(F,\widetilde c)$, and $\Gamma$ be as in {prf:ref}`def-extension-over-a-subrelation`, and let $\rho$ be an action of
$\Gamma$ on a standard probability space $(Y,\nu)$ by Borel maps that preserve $\nu$. If the action on $B$ has the Rokhlin entropy $0$ and
$(F,\widetilde c)$ has controlled returns, then $X(\rho)$ has the Rokhlin entropy $0$.
:::

:::{prf:proof}
We apply {prf:ref}`prop-zero-rokhlin-entropy-of-extensions` to the projection $B\times Y^I\to B$, to the sets $D_g=\{x\in B:gx\mathrel Fx,\
\widetilde c(gx,x)=e\}$, and to the map $f(x,y)=y_0$. The set $\mathcal{K}$ of the pairs $(gx,x)$ with $x\in D_g$ is the set of the pairs
$(y,x)\in F$ with $\widetilde c(y,x)=e$. This is an equivalence relation, because $\widetilde c$ is a cocycle. By
{prf:ref}`prop-classes-of-a-labelled-subrelation`(3) with $k=e$ and since the action is strictly free, the class of almost every $x$ is
infinite. If $x\in D_g$, then $f(g(x,y))=\rho(e)y_0=f(x,y)$ by {prf:ref}`prop-extension-free-and-continuous`(3). This is condition (a). By
the same item $y_i=f(t_i(x)(x,y))$. So for a Borel set $M\subseteq Y$ and $i\in I$ the set of the points $(x,y)$ with $y_i\in M$ is the
union over $g\in G$ of the intersections of $\{(x,y):t_i(x)=g\}$ and $\{w:f(gw)\in M\}$. These sets and the sets $\{(x,y):x\in C\}$ with
Borel sets $C\subseteq B$ generate the Borel sets of $B\times Y^I$. This is condition (b).
:::

For example, the mixing action of {prf:ref}`cor-mixing-gaussian-action-of-rokhlin-entropy-zero` has the Rokhlin entropy $0$, and then so
have all extensions of it over the subrelations of {prf:ref}`lem-sparse-hyperfinite-subrelation`.

(sec-esr-base)=
## Recovering the base

The base can be recovered from the extension if the action on $B$ is that of
{prf:ref}`cor-mixing-gaussian-action-disjoint-from-the-regular-representation`. Its $\sigma$-algebra is generated by functions on which $G$
acts by a representation that is disjoint from the regular representation. If the weight of $F$ is square summable, then the representation
of $G$ off the base is contained in a multiple of the regular representation. So the base can be found inside the extension, and also inside
products of the extension with other actions.

:::{prf:definition} Auxiliary factors and isomorphisms along a homomorphism
:label: def-auxiliary-factors

Let $G$ be a countably infinite group.

1. A *singular base* for $G$ is a strictly free action of $G$ on a standard Borel space $B$ by Borel maps that preserve a probability
   measure $\mu$, such that $(B,\mu)$ is atomless and the action has the properties (1) to (4) in
   {prf:ref}`cor-mixing-gaussian-action-disjoint-from-the-regular-representation` for some closed subspace $H_1$ of $L^2_0(\mu)$.
1. A *pair of auxiliary factors* for $G$ consists of two actions of $G$ on standard probability spaces $(C,\kappa)$ and $(Z,\zeta)$ by Borel
   maps that preserve the measures, such that the action on $C$ is compact and the restriction of the Koopman representation of the action
   on $Z$ to $L^2_0(\zeta)$ embeds in a multiple of the regular representation. Both spaces may consist of one point.
1. For an extension $X(\rho)$ as in {prf:ref}`def-extension-over-a-subrelation` and a pair of auxiliary factors let $X(\rho)\times C\times
   Z$ be the action

   $$
     g(x,y,c,z)=(gx,\alpha_\rho(g,x)y,gc,gz)
   $$

   on $B\times Y^I\times C\times Z$ with the product measure.
1. Let $H$ and $K$ be subgroups of finite index in $G$, let $\theta\colon H\to K$ be an isomorphism of groups, and let $G$ act on the
   standard probability spaces $W$ and $W'$ by Borel maps that preserve the measures. An *isomorphism along $\theta$* from the action on $W$
   to the action on $W'$ is an element $\Psi$ of $\operatorname{Iso}(W,W')$ such that, for every $h\in H$, $\Psi(hw)=\theta(h)\Psi(w)$ for
   almost every $w\in W$.
:::

Every countably infinite group has a singular base. By (1) of {prf:ref}`cor-mixing-gaussian-action-disjoint-from-the-regular-representation`
the points $x$ with $gx\neq x$ for all $g\neq e$ form an invariant Borel set of measure $1$, and the restriction of the action to an
invariant Borel set of measure $1$ has all the properties again. For the same reason the set $B_0$ in
{prf:ref}`lem-sparse-hyperfinite-subrelation` is a singular base if $B$ is one. So there are singular bases with sparse labelled
subrelations that have controlled returns, for every countable amenable group $\Gamma$ of labels. Examples of actions on $Z$ are the
generalised Bernoulli actions with finite stabilisers ({prf:ref}`prop-bernoulli-koopman-representation`(1)). For $H=K=G$ and the identity
map $\theta$, an isomorphism along $\theta$ is an isomorphism modulo null sets. If $\Psi$ is an isomorphism along $\theta$, then $\Psi^{-1}$
is an isomorphism along $\theta^{-1}$.

:::{prf:proposition} The extension determines its base
:label: prop-extension-recovers-its-base

Let $B$ be a singular base for the countably infinite group $G$, and let $(F,\widetilde c)$ be a labelled subrelation of its orbit
equivalence relation $E$, with labels in the countable group $\Gamma$, such that $\sum_{g\in G}w_F(g)^2<\infty$ and such that all classes of
$E$ contain the same number of classes of $F$, and let $I$ be as in {prf:ref}`def-extension-over-a-subrelation`. Let $\rho$ and $\rho'$ be
actions of $\Gamma$ on standard probability spaces $(Y,\nu)$ and $(Y',\nu')$ by Borel maps that preserve the measures, let $(C,Z)$ and
$(C',Z')$ be pairs of auxiliary factors, let $\theta\colon H\to K$ be an isomorphism between subgroups of finite index in $G$, and let
$\Psi$ be an isomorphism along $\theta$ from $X(\rho)\times C\times Z$ to $X(\rho')\times C'\times Z'$. Let $p$ and $p'$ be the projections
of these spaces to $B\times C$ and to $B\times C'$, on which $G$ acts by $g(x,c)=(gx,gc)$.

1. There is exactly one $R\in\operatorname{Iso}(B\times C,B\times C')$ with $p'\circ\Psi=R\circ p$ almost everywhere. For every $h\in H$ we
   have $R(hq)=\theta(h)R(q)$ for almost every $q\in B\times C$.
1. There is a measurable map $\Phi\colon B\times C\to\operatorname{Iso}(Y^I\times Z,Y'^I\times Z')$, unique up to equality almost
   everywhere, such that $\Psi(q,s)=(R(q),\Phi(q)s)$ for almost every $(q,s)\in(B\times C)\times(Y^I\times Z)$.
:::

:::{prf:proof}
Let $W$ and $W'$ be the two spaces, $Q=B\times C$, and $Q'=B\times C'$.

*The complement of the functions on $Q$.* We show that the restriction of the Koopman representation of $G$ to the orthogonal complement of
$\{f\circ p:f\in L^2(Q)\}$ in $L^2(W)$ embeds in $\lambda^{(\mathbb{N})}$. Let $V_\rho$ be the representation on the complement
$\mathcal{H}$ of $M_B=L^2(B)$ in $L^2(B\times Y^I)$. By {prf:ref}`prop-koopman-representation-of-the-extension`(1) and the converse in
{prf:ref}`prop-square-summable-coefficients`(1) there is a dense subspace $\mathcal{H}_0$ of $\mathcal{H}$ whose vectors have coefficients
in $\ell^2(G)$, and there is such a subspace $\mathcal{Z}_0$ of $L^2_0(\zeta)$. Let $\mathcal{T}$ be the set of the functions
$\xi(x,y)a(c)b(z)$ of one of the following two kinds: $\xi\in\mathcal{H}_0$, $a\in L^2(\kappa)$, and $b\in L^2(\zeta)$; or $\xi\in M_B$,
$a\in L^2(\kappa)$, and $b\in\mathcal{Z}_0$. The products of functions in $L^2(B\times Y^I)$, $L^2(\kappa)$, and $L^2(\zeta)$ are total in
$L^2(W)$ ({prf:ref}`thm-approximation-by-generators` and {prf:ref}`thm-density-simple-functions`(3)). By splitting the first factor into its
components in $M_B$ and $\mathcal{H}$ and the last one into its integral and a function in $L^2_0(\zeta)$ we see that $\mathcal{T}$ is total
in the complement in question. The coefficient of the Koopman representation for two functions $\xi ab$ and $\xi'a'b'$ is the product of the
coefficients for $\xi$ and $\xi'$, for $a$ and $a'$, and for $b$ and $b'$. All three are bounded. If both functions are of the first kind,
then the first one is in $\ell^2(G)$, if both are of the second kind, then the last one is, and if the kinds are different, then the first
one is $0$. So the claim follows from {prf:ref}`prop-square-summable-coefficients`(1). The same holds for $W'$ and $Q'$.

*The compact coordinate.* The weight $w_F$ vanishes at infinity. So the action $X(\rho)$ is mixing
({prf:ref}`prop-extension-mixing-of-every-order`(1) and {prf:ref}`prop-order-one-for-actions`). The action on $Z$ is mixing by
{prf:ref}`prop-rules-for-the-regular-representation`(4) and {prf:ref}`prop-mixing-by-koopman-coefficients`. So the action of $G$ on
$X(\rho)\times Z$ is mixing ({prf:ref}`thm-products-of-mixing-actions`), and the action of the infinite group $H$ on it is weakly mixing
({prf:ref}`prop-mixing-of-infinite-subgroups`(3)). The restriction of the action on $C$ to $H$ is compact, because a closed subset of a
compact set is compact. By {prf:ref}`prop-compact-vectors-of-a-product` the compact vectors of the action of $H$ on $W$ are the functions in
$L^2(W)$ that depend only on $c$. In the same way the compact vectors of the action of $K$ on $W'$ are the functions in $L^2(W')$ that
depend only on $c'$. For $f\in L^2(W)$ and $h\in H$ the function that $\theta(h)$ makes of $f\circ\Psi^{-1}$ is
$f\circ\Psi^{-1}\circ\theta(h)^{-1}=(f\circ h^{-1})\circ\Psi^{-1}$. So $f\mapsto f\circ\Psi^{-1}$ maps the compact vectors of $H$ onto those
of $K$. Hence $\Psi$ maps the classes of the sets $\{c\in A\}$ with Borel sets $A\subseteq C$ onto the classes of the sets $\{c'\in A'\}$
with Borel sets $A'\subseteq C'$. By {prf:ref}`prop-conjugacy-over-a-factor`(2) there is a measure-preserving Borel map $R_C\colon C\to C'$
such that the coordinate of $\Psi(w)$ in $C'$ is $R_C(c)$ for almost every $w=(x,y,c,z)$.

*The coordinate in $B$.* Let $\varphi\colon W'\to B$ be the coordinate of $\Psi^{-1}(w')$ in $B$. It preserves the measures, and
$\varphi(\theta(h)w')=h\varphi(w')$ for $h\in H$ and almost every $w'$. By the first step, {prf:ref}`cor-recovering-the-gaussian-base`(1)
can be applied to the groups $H\subseteq G$ and $G'=G$, to the injective homomorphism $\theta\colon H\to G$, and to the factor map $p'\colon
W'\to Q'$. So $\varphi=\overline\varphi\circ p'$ almost everywhere for a measure-preserving map $\overline\varphi\colon Q'\to B$. In the
same way, with $\theta^{-1}\colon K\to G$ and $p\colon W\to Q$, the coordinate of $\Psi(w)$ in $B$ is $\overline\psi(p(w))$ for almost every
$w$, with a measure-preserving map $\overline\psi\colon Q\to B$.

*Conclusion.* Let $R(x,c)=(\overline\psi(x,c),R_C(c))$. Then $p'\circ\Psi=R\circ p$ almost everywhere. By the same argument for $\Psi^{-1}$
there is a measurable map $R'\colon Q'\to Q$ with $p\circ\Psi^{-1}=R'\circ p'$ almost everywhere, whose coordinate in $B$ is
$\overline\varphi$. Since $p$, $p'$, and $\Psi$ preserve the measures, so do $R$ and $R'$. We have $R'\circ R\circ p=R'\circ
p'\circ\Psi=p\circ\Psi^{-1}\circ\Psi=p$ almost everywhere, and so $R'\circ R$ is the identity map almost everywhere. The same holds for
$R\circ R'$. So $R\in\operatorname{Iso}(Q,Q')$, and $R$ is determined by $p'\circ\Psi=R\circ p$. For $h\in H$ and almost every $w$ we have
$R(hp(w))=R(p(hw))=p'(\Psi(hw))=p'(\theta(h)\Psi(w))=\theta(h)R(p(w))$. This proves (1).

For a Borel set $A\subseteq Q$ the class $\Psi(p^{-1}(A))$ is that of $\{w':p(\Psi^{-1}(w'))\in A\}=p'^{-1}(R'^{-1}(A))$, and every Borel
set of $Q'$ is of the form $R'^{-1}(A)$ up to a null set. So $\Psi$ maps the classes of the sets $p^{-1}(A)$ onto those of the sets
$p'^{-1}(A')$, and (2) is {prf:ref}`prop-conjugacy-over-a-factor`(2).
:::

(sec-esr-returns)=
## Returns in the presence of a compact action

In the proof of the recovery theorem the group moves a point $(x,c)$ of $B\times C$ to a point nearby, in such a way that the class that is
seen as the $i$-th one remains in its place, that its label is a prescribed element $k$, and that all other classes disappear from sight.
The following proposition gives such motions.

:::{prf:proposition} Returns in the presence of a compact action
:label: prop-returns-with-a-compact-factor

Let $G$ be a countably infinite group with a strictly free action on a standard Borel space $B$ by Borel maps that preserve the probability
measure $\mu$, and let $(F,\widetilde c)$ be a labelled subrelation of its orbit equivalence relation, with labels in the countable group
$\Gamma$, that is sparse and has controlled returns. Let $t_i$, $z_i$, $\sigma$, and $\gamma_i$ with $i\in\mathbb{N}$ be as in
{prf:ref}`def-extension-over-a-subrelation`. Let $G$ act on a standard probability space $(C,\kappa)$ by Borel maps that preserve $\kappa$
such that the action is compact. Let $H$ be a subgroup of finite index in $G$, let $E_0\subseteq B\times C$ be a Borel set with
$(\mu\otimes\kappa)(E_0)>0$, let $i,M\in\mathbb{N}$ with $i\leq M$, let $k\in\Gamma$, and let $D_0\subseteq G$ be finite. Then there are
$d\in H\setminus D_0$ and a Borel set $E_1\subseteq E_0$ with $(\mu\otimes\kappa)(E_1)>0$ such that, for every $(x,c)\in E_1$,

$$
\begin{gathered}
(dx,dc)\in E_0,\qquad\sigma(d,x)(i)=i,\qquad\gamma_i(d,x)=k,\\
\sigma(d,x)(l)>M\quad\text{for all }l\leq M\text{ with }l\neq i.
\end{gathered}
$$

Moreover $t_l(dx)=t_l(x)$ for $l\leq M$ and all these $x$.
:::

:::{prf:proof}
*A rectangle.* The space $B$ is the union of countably many disjoint Borel sets on each of which the maps $t_0,\dots,t_M$ are constant. So
we may replace $E_0$ by a subset and assume that $E_0\subseteq B'\times C$ for a Borel set $B'$ on which $t_l$ has a constant value $s_l$
for every $l\leq M$. Let $m=\mu\otimes\kappa$ and $\varepsilon=m(E_0)$. By {prf:ref}`thm-approximation-by-generators` there are finitely
many disjoint sets $A_r\times D_r$ with Borel sets $A_r\subseteq B'$ and $D_r\subseteq C$ such that their union $S$ satisfies
$m(E_0\mathbin{\triangle}S)<\frac\varepsilon{64}$. Then $m(S)>\frac\varepsilon2$ and $m(S\setminus E_0)<\frac1{32}m(S)$. So there is an
index $r$ with $m((A_r\times D_r)\setminus E_0)<\frac1{32}m(A_r\times D_r)$. Let $A=A_r$ and $D=D_r$ for this $r$. Then $\mu(A)\kappa(D)>0$.

*The motion.* Let $s=s_i$. Let $D_1\subseteq G$ be a finite set as in {prf:ref}`def-labelled-subrelation`(2)(c) for the finite set
$U=\{s_ls^{-1}:l\leq M\}$. Since the action on $C$ is compact, the set of the classes $gD$ with $g\in G$ is relatively compact in the
measure algebra of $\kappa$. So it is covered by finitely many sets $\mathcal{V}_1,\dots,\mathcal{V}_N$ such that the distance of any two
members of the same set is less than $\frac14\kappa(D)$. For $a\in G$ let $q(a)$ be the pair of the coset $a^{-1}sH$ and of the smallest $j$
with $a^{-1}sD\in\mathcal{V}_j$. This is a map to a finite set. Controlled returns for the Borel set $sA$, the label $k$, the finite set
$D_1\cup sD_0s^{-1}$, and the map $q$ give a Borel set $A_0\subseteq sA$ with $\mu(A_0)>\frac12\mu(A)$ and an injective Borel map
$\vartheta\colon A_0\to sA$. For $u\in A_0$ let $g(u)=a_2a_1^{-1}$ be the element of $G$ with $\vartheta(u)=g(u)u$. It is unique, because
the action is strictly free, and it depends on $u$ in a Borel way. For $x\in s^{-1}A_0$ let

$$
d(x)=s^{-1}g(sx)s,\qquad\text{so that}\qquad d(x)x=s^{-1}\vartheta(sx)\in A .
$$

Since $q(a_1)=q(a_2)$, we have $a_1^{-1}sH=a_2^{-1}sH$, that is, $d(x)=s^{-1}a_2a_1^{-1}s\in H$. Since $g(sx)\notin sD_0s^{-1}$, we have
$d(x)\notin D_0$. Moreover, with $d=d(x)$,

$$
\kappa(D\mathbin{\triangle}d^{-1}D)=\kappa(D\mathbin{\triangle}s^{-1}a_1a_2^{-1}sD)=\kappa(a_1^{-1}sD\mathbin{\triangle}a_2^{-1}sD)<\tfrac14\kappa(D),
$$

and so $\kappa(D\cap d^{-1}D)>\frac78\kappa(D)$.

*The classes that are seen.* Let $x\in s^{-1}A_0$, $d=d(x)$, $u=sx$, and $g=g(u)$. Both $x$ and $dx$ are in $A$. So $t_l(dx)=s_l=t_l(x)$ for
$l\leq M$, and

$$
z_l(x)=s_lx=s_ls^{-1}u,\qquad z_l(dx)=s_ls^{-1}gu\qquad(l\leq M).
$$

In particular $z_i(x)=u$ and $z_i(dx)=gu=\vartheta(u)$. So $z_i(dx)\mathrel Fz_i(x)$, and the label of this pair is $k$. This means that
$\sigma(d,x)(i)=i$ and $\gamma_i(d,x)=k$. Suppose that $z_l(dx)\mathrel Fz_{l'}(x)$ with $l,l'\leq M$. By (c), with $v=s_ls^{-1}$ and with
$s_{l'}s^{-1}$ in the place of the element $u$ there, and since $gu\mathrel Fu$ and $g\notin D_1$, the points $z_{l'}(x)$ and $u=z_i(x)$ are
equivalent for $F$. So $l'=i$, and $z_l(dx)\mathrel Fz_i(x)\mathrel Fz_i(dx)$, which gives $l=i$. Hence $\sigma(d,x)(l')>M$ for $l'\leq M$
with $l'\neq i$.

*Conclusion.* Let $E'$ be the set of the $(x,c)$ with $x\in s^{-1}A_0$, $c\in D$, and $d(x)c\in D$. By {prf:ref}`thm-tonelli`
$m(E')>\frac12\mu(A)\cdot\frac78\kappa(D)=\frac7{16}\mu(A)\kappa(D)$. The map $(x,c)\mapsto(d(x)x,d(x)c)$ from $E'$ to $A\times D$ is
injective, since $x\mapsto d(x)x$ is injective, and it preserves $m$, since $E'$ is the disjoint union of the countably many Borel sets on
which $d(x)$ has a constant value. The sets of the points of $E'$ that are not in $E_0$, and of those whose image is not in $E_0$, both have
a measure of at most $\frac1{32}\mu(A)\kappa(D)$. So the set of the $(x,c)\in E'$ with $(x,c)\in E_0$ and $(d(x)x,d(x)c)\in E_0$ has
positive measure. As $d(x)$ has only countably many values, there is $d\in H\setminus D_0$ such that the subset $E_1$ of this set on which
$d(x)=d$ has positive measure.
:::

(sec-esr-coordinates)=
## Recovering the coordinate action

:::{prf:definition} Mixing off a sigma-algebra
:label: def-mixing-off-a-sigma-algebra

Let $\rho$ be an action of a countable group $\Gamma$ on a standard probability space $(Y,\nu)$ by Borel maps that preserve $\nu$, and let
$\mathcal{Y}$ be the $\sigma$-algebra of the Borel sets of $Y$. Let $\mathcal{I}\subseteq\mathcal{Y}$ be a $\sigma$-algebra that contains
all Borel null sets and that is invariant, that is, $\rho(k)M\in\mathcal{I}$ for all $M\in\mathcal{I}$ and $k\in\Gamma$. The action $\rho$
is *mixing off $\mathcal{I}$* if the restriction of its Koopman representation to the orthogonal complement of $L^2(\nu,\mathcal{I})$ in
$L^2(\nu)$ is mixing, that is, if for all $f,f'\in L^2(\nu)$ that are orthogonal to $L^2(\nu,\mathcal{I})$ the function $k\mapsto\langle
f\circ\rho(k)^{-1},f'\rangle$ on $\Gamma$ vanishes at infinity.
:::

If $\mathcal{I}$ consists of the sets of measure $0$ and $1$, then this means that $\rho$ is mixing
({prf:ref}`prop-mixing-by-koopman-coefficients`). If $\Gamma$ is finite, then every action is mixing off every invariant $\sigma$-algebra.
If $f$ is orthogonal to $L^2(\nu,\mathcal{I})$ and $f'\in L^2(\nu)$ is arbitrary, the function $k\mapsto\langle
f\circ\rho(k)^{-1},f'\rangle$ vanishes at infinity as well, since it does not change if $f'$ is replaced by its component orthogonal to the
invariant subspace $L^2(\nu,\mathcal{I})$.

:::{prf:lemma} Weak limits of permutations of coordinates
:label: lem-weak-limits-of-permuted-koopman-operators

Let $\rho$ be an action of a countable group $\Gamma$ on a standard probability space $(Y,\nu)$ by Borel maps that preserve $\nu$, let
$(Z,\zeta)$ be a standard probability space, and let $I$ be a nonempty countable set. Let $S=Y^I\times Z$ with the measure
$\nu^I\otimes\zeta$. For $n\in\mathbb{N}$ let $\sigma_n$ be a permutation of $I$, let $\gamma_{n,i}\in\Gamma$ for $i\in I$, let
$\tau_n\in\operatorname{Aut}(Z,\zeta)$, and let $T_n$ be the automorphism

$$
T_n(y,z)=(y',\tau_nz),\qquad y'_{\sigma_n(i)}=\rho(\gamma_{n,i})y_i\qquad(i\in I)
$$

of $S$. Let $U_nf=f\circ T_n^{-1}$ for $f\in L^2(S)$, and suppose that $\langle b\circ\tau_n^{-1},b'\rangle\to0$ for all $b,b'\in
L^2_0(\zeta)$. For $i\in I$ let $\operatorname{pr}_i\colon S\to Y$, $\operatorname{pr}_i(y,z)=y_i$. For a $\sigma$-algebra $\mathcal{M}$ of
Borel sets of $Y$ let $\mathcal{M}_i$ be the $\sigma$-algebra of the Borel sets of $S$ that are equal almost everywhere to a set
$\operatorname{pr}_i^{-1}(M)$ with $M\in\mathcal{M}$.

1. Let $i\in I$ and $k\in\Gamma$ be such that $\sigma_n(i)=i$ and $\gamma_{n,i}=k$ for all sufficiently large $n$, and such that for every
   $l\in I$ with $l\neq i$ and every finite set $J\subseteq I$ we have $\sigma_n(l)\notin J$ for all sufficiently large $n$. Then $U_n$
   converges in the weak operator topology to the operator $\Pi_{i,k}$ with

   $$
     \Pi_{i,k}f=(f_i\circ\rho(k)^{-1})\circ\operatorname{pr}_i ,
   $$

   where $f_i\in L^2(\nu)$ is given by integration of $f$ over all coordinates but the $i$-th one, so that $f_i\circ\operatorname{pr}_i$ is
   the orthogonal projection of $f$ to $L^2(S,\mathcal{Y}_i)$, for the $\sigma$-algebra $\mathcal{Y}$ of all Borel sets of $Y$.
1. Let $\rho$ be mixing off $\mathcal{I}$. Suppose that $U_n$ converges in the weak operator topology to the orthogonal projection $P$ onto
   $L^2(S,\mathcal{A})$, for a $\sigma$-algebra $\mathcal{A}$ of Borel sets of $S$ that contains all Borel null sets. Then, for every $i\in
   I$, either $\mathcal{Y}_i\subseteq\mathcal{A}$ or $\mathcal{A}\cap\mathcal{Y}_i\subseteq\mathcal{I}_i$.
1. Under the hypotheses of (2) $\mathcal{A}$ is the smallest $\sigma$-algebra that contains $\mathcal{A}\cap\mathcal{Y}_i$ for all $i\in I$.
:::

:::{prf:proof}
For $j\in I$ let $\mathcal{H}_j=\{f\circ\operatorname{pr}_j:f\in L^2_0(\nu)\}$. These closed subspaces of $L^2(S)$ are pairwise orthogonal
and orthogonal to the constant functions. For $f\in L^2(\nu)$ we have

$$
U_n(f\circ\operatorname{pr}_i)=(f\circ\rho(\gamma_{n,i})^{-1})\circ\operatorname{pr}_{\sigma_n(i)},
$$ (eq-esr-one-coordinate)

because the coordinate of $T_n^{-1}(y',z')$ with the index $i$ is $\rho(\gamma_{n,i})^{-1}y'_{\sigma_n(i)}$. A *simple product* is a
function of the form

$$
\xi(y,z)=b(z)\prod_{l\in J}f_l(y_l)
$$

with a finite set $J\subseteq I$, bounded Borel functions $f_l$ with $\int f_l\,d\nu=0$ for $l\in J$, and a bounded Borel function $b$ that
is either equal to $1$ or satisfies $\int b\,d\zeta=0$. The linear combinations of simple products contain all products $b(z)\prod_{l\in
J}f_l(y_l)$ of bounded Borel functions, as one sees by writing every factor as the sum of its integral and of a function with the integral
$0$. So the simple products are total in $L^2(S)$ ({prf:ref}`thm-approximation-by-generators` and
{prf:ref}`thm-density-simple-functions`(3)). For $\xi$ as above

$$
(U_n\xi)(y,z)=b(\tau_n^{-1}z)\prod_{l\in J}f_l\big(\rho(\gamma_{n,l})^{-1}y_{\sigma_n(l)}\big).
$$ (eq-esr-moved-product)

Let $\eta(y,z)=b'(z)\prod_{j\in J'}h_j(y_j)$ be a product of bounded Borel functions with a finite set $J'\subseteq I$. The indices
$\sigma_n(l)$ with $l\in J$ are different, and the coordinates are independent. So $\langle U_n\xi,\eta\rangle$ is a product of integrals
over the single coordinates, and two of its properties follow at once.

- (i) If $\int b\,d\zeta=0$, then $\langle U_n\xi,\eta\rangle\to0$: the factor for the coordinate $z$ is $\langle
  b\circ\tau_n^{-1},b'\rangle=\langle b\circ\tau_n^{-1},b'-\int b'\,d\zeta\rangle$, which tends to $0$, and the other factors are bounded.
- (ii) If there is $l\in J$ such that $\sigma_n(l)\notin J'$ for all large $n$, then $\langle U_n\xi,\eta\rangle=0$ for these $n$, because
  the factor for the coordinate $\sigma_n(l)$ is $\int f_l\circ\rho(\gamma_{n,l})^{-1}\,d\nu=0$.

Since $\|U_n\|=1$ and the functions $\eta$ are total, weak convergence of $U_n\xi$ can be tested on them.

(1) It is enough to show that $U_n\xi\to\Pi_{i,k}\xi$ weakly for simple products $\xi$. Here $\Pi_{i,k}$ is a bounded operator, because
$f\mapsto f_i\circ\operatorname{pr}_i$ is an orthogonal projection. If $J\subseteq\{i\}$ and $b=1$, then $U_n\xi=\Pi_{i,k}\xi$ for all large
$n$ by {eq}`eq-esr-one-coordinate`. If $\int b\,d\zeta=0$ or if $J$ contains some $l\neq i$, then $\Pi_{i,k}\xi=0$, and $U_n\xi\to0$ weakly
by (i) or by (ii).

(2) and (3) The hypotheses and the claims do not change if we pass to a subsequence. Since $I$ and $\Gamma$ are countable, we may assume
that for every $i\in I$ the sequence $(\sigma_n(i))_n$ is eventually constant or leaves every finite subset of $I$, and that
$(\gamma_{n,i})_n$ is eventually constant or tends to infinity in $\Gamma$. Let $i\in I$. There are the following cases.

- (A) The sequence $(\sigma_n(i))_n$ leaves every finite set. By (ii), applied to simple products with $J=\{i\}$ and $b=1$, and by
  approximation, $P(f\circ\operatorname{pr}_i)=0$ for all $f\in L^2_0(\nu)$.
- (B) For large $n$ we have $\sigma_n(i)=j$ with $j\neq i$. For $f\in L^2_0(\nu)$ and $\xi=f\circ\operatorname{pr}_i$ we have
  $U_n\xi\in\mathcal{H}_j$ for these $n$. So $P\xi\in\mathcal{H}_j$ is orthogonal to $\xi\in\mathcal{H}_i$, and $\|P\xi\|^2=\langle
  P\xi,\xi\rangle=0$.
- (C) For large $n$ we have $\sigma_n(i)=i$, and $(\gamma_{n,i})_n$ tends to infinity. Let $f\in L^2(\nu)$ be orthogonal to
  $L^2(\nu,\mathcal{I})$, and let $\xi=f\circ\operatorname{pr}_i$. Since $\rho$ is mixing off $\mathcal{I}$, {eq}`eq-esr-one-coordinate`
  gives $\|P\xi\|^2=\langle P\xi,\xi\rangle=\lim_n\langle f\circ\rho(\gamma_{n,i})^{-1},f\rangle=0$.
- (D) For large $n$ we have $\sigma_n(i)=i$ and $\gamma_{n,i}=\gamma$ with a fixed $\gamma\in\Gamma$. Then
  $P(f\circ\operatorname{pr}_i)=(f\circ\rho(\gamma)^{-1})\circ\operatorname{pr}_i$ for all $f\in L^2(\nu)$. So $P$ does not decrease the
  norm of $f\circ\operatorname{pr}_i$, and $P(f\circ\operatorname{pr}_i)=f\circ\operatorname{pr}_i$ by
  {prf:ref}`prop-orthogonal-projection`(1).

(2) In the case (D) the function $1_M\circ\operatorname{pr}_i$ is in $L^2(S,\mathcal{A})$ for every Borel set $M\subseteq Y$. Since
$\mathcal{A}$ contains the null sets, $\mathcal{Y}_i\subseteq\mathcal{A}$. In the other cases let $M\subseteq Y$ be a Borel set with
$\operatorname{pr}_i^{-1}(M)\in\mathcal{A}$, and let $f=1_M$, so that $P(f\circ\operatorname{pr}_i)=f\circ\operatorname{pr}_i$. In the cases
(A) and (B) also $P((f-\nu(M))\circ\operatorname{pr}_i)=0$, so that $f$ is constant almost everywhere, and $M$ is a null set or the
complement of a null set. So $M\in\mathcal{I}$. In the case (C) let $f=f'+f''$ with $f'\in L^2(\nu,\mathcal{I})$ and $f''$ orthogonal to
this space. Then $f\circ\operatorname{pr}_i=P(f\circ\operatorname{pr}_i)=P(f'\circ\operatorname{pr}_i)$, and so $\|f\|\leq\|f'\|$. Hence
$f''=0$ and $f\in L^2(\nu,\mathcal{I})$. Since $\mathcal{I}$ contains the null sets, $M\in\mathcal{I}$. In all these cases
$\mathcal{A}\cap\mathcal{Y}_i\subseteq\mathcal{I}_i$.

(3) Let $\mathcal{A}'$ be the smallest $\sigma$-algebra that contains all $\mathcal{A}\cap\mathcal{Y}_i$. It contains the Borel null sets,
and $\mathcal{A}'\subseteq\mathcal{A}$. First let $f\in L^2(\nu)$ and $i\in I$. In all four cases $P(f\circ\operatorname{pr}_i)$ is a
function of $y_i$ up to a null set: it is constant in the cases (A) and (B), and in the cases (C) and (D) it is a weak limit of functions in
the closed subspace $L^2(S,\mathcal{Y}_i)$. It is also in $L^2(S,\mathcal{A})$. As both $\sigma$-algebras contain the null sets, it is
measurable for $\mathcal{A}\cap\mathcal{Y}_i$. So $P(f\circ\operatorname{pr}_i)\in L^2(S,\mathcal{A}')$.

Now let $\xi$ be a simple product as above. We show that

$$
P\xi=0\ \text{ if }\int b\,d\zeta=0,\qquad\text{and}\qquad P\xi=\prod_{l\in J}P(f_l\circ\operatorname{pr}_l)\ \text{ if }b=1 .
$$ (eq-esr-projection-of-products)

The first equation is (i). Let $b=1$. If the case (A) holds for some $l\in J$, then both sides are $0$ by (ii). Otherwise there are
different indices $j_l$ with $\sigma_n(l)=j_l$ for all $l\in J$ and all large $n$. The functions $F_{n,l}=f_l\circ\rho(\gamma_{n,l})^{-1}$
converge weakly in $L^2(\nu)$ to a function $F_l$ with $P(f_l\circ\operatorname{pr}_l)=F_l\circ\operatorname{pr}_{j_l}$, by
{eq}`eq-esr-one-coordinate`. They are bounded by $\sup|f_l|$, and so is $F_l$, because the functions in $L^2(\nu)$ with this bound form a
closed convex set. Let $\eta$ be a product of bounded functions as above. We may assume that $b'=1$ and $j_l\in J'$ for all $l\in J$,
because the integral over $z$ gives only a constant factor and because factors that are equal to $1$ may be added. By
{eq}`eq-esr-moved-product` and the independence of the coordinates

$$
\begin{aligned}
\langle U_n\xi,\eta\rangle&=\prod_{l\in J}\langle F_{n,l},h_{j_l}\rangle\prod_{j}\int\overline{h_j}\,d\nu\\
&\longrightarrow\prod_{l\in J}\langle F_l,h_{j_l}\rangle\prod_{j}\int\overline{h_j}\,d\nu
=\Big\langle\prod_{l\in J}F_l\circ\operatorname{pr}_{j_l},\eta\Big\rangle,
\end{aligned}
$$

where $j$ runs over the elements of $J'$ that are not among the $j_l$. This proves {eq}`eq-esr-projection-of-products`.

By {eq}`eq-esr-projection-of-products` and the first part $P\xi$ is measurable for $\mathcal{A}'$, up to a null set, for every simple
product $\xi$. Since these functions are total and $P$ is continuous, $L^2(S,\mathcal{A})=P(L^2(S))\subseteq L^2(S,\mathcal{A}')$. So for
$A\in\mathcal{A}$ the function $1_A$ is equal almost everywhere to a function that is measurable for $\mathcal{A}'$, and $A\in\mathcal{A}'$.
:::

:::{prf:theorem} Recovery of the coordinate action
:label: thm-recovery-of-the-coordinate-action

Let $B$ be a singular base for the countably infinite group $G$, let $\Gamma$ be a countable group, and let $(F,\widetilde c)$ be a labelled
subrelation of the orbit equivalence relation of $B$, with labels in $\Gamma$, that is sparse and has controlled returns. Let $\rho$ and
$\rho'$ be actions of $\Gamma$ on standard probability spaces $(Y,\nu)$ and $(Y',\nu')$ by Borel maps that preserve the measures. Let
$\mathcal{I}\neq\mathcal{Y}$ be an invariant $\sigma$-algebra of Borel sets of $Y$ and $\mathcal{I}'\neq\mathcal{Y}'$ one of Borel sets of
$Y'$, where $\mathcal{Y}$ and $\mathcal{Y}'$ are the $\sigma$-algebras of all Borel sets, let both contain all Borel null sets, and let
$\rho$ be mixing off $\mathcal{I}$ and $\rho'$ mixing off $\mathcal{I}'$. Let $(C,Z)$ and $(C',Z')$ be pairs of auxiliary factors for $G$,
and let $\theta\colon H\to K$ be an isomorphism between subgroups of finite index in $G$. Suppose that there is an isomorphism along
$\theta$ from $X(\rho)\times C\times Z$ to $X(\rho')\times C'\times Z'$.

1. There is $\psi\in\operatorname{Iso}(Y,Y')$ with

   $$
     \{\psi\rho(k)\psi^{-1}:k\in\Gamma\}=\{\rho'(k):k\in\Gamma\}
   $$

   as subgroups of $\operatorname{Aut}(Y',\nu')$.
1. If the homomorphisms $\rho\colon\Gamma\to\operatorname{Aut}(Y,\nu)$ and $\rho'\colon\Gamma\to\operatorname{Aut}(Y',\nu')$ are injective,
   then for every $\psi$ as in (1) there is exactly one automorphism $\vartheta$ of $\Gamma$ with $\psi\rho(k)\psi^{-1}=\rho'(\vartheta(k))$
   for all $k\in\Gamma$.
:::

:::{prf:proof}
(2) follows from (1): the map $\vartheta=(\rho')^{-1}\circ(k\mapsto\psi\rho(k)\psi^{-1})$ is the only possible one, and it is an
automorphism of $\Gamma$. We prove (1).

*The field of isomorphisms.* Since $(F,\widetilde c)$ is sparse, the index set is $I=\mathbb{N}$. Let $Q=B\times C$, $Q'=B\times C'$,
$S=Y^{\mathbb{N}}\times Z$, and $S'=Y'^{\mathbb{N}}\times Z'$ with the product measures. For $g\in G$ and $q=(x,c)\in Q$ let
$a_g(q)\in\operatorname{Aut}(S)$ be the automorphism $(y,z)\mapsto(\alpha_\rho(g,x)y,gz)$, so that $g(q,s)=(gq,a_g(q)s)$ in $X(\rho)\times
C\times Z$. Let $a'_g(q')$ with $q'\in Q'$ be defined in the same way by $\rho'$ and $Z'$. Let $\Psi$ be the given isomorphism, and let $R$
and $\Phi$ be as in {prf:ref}`prop-extension-recovers-its-base`, so that $\Psi(q,s)=(R(q),\Phi(q)s)$. For $h\in H$ the equation
$\Psi(h(q,s))=\theta(h)\Psi(q,s)$ gives

$$
\Phi(hq)\,a_h(q)=a'_{\theta(h)}(R(q))\,\Phi(q)\qquad\text{in }\operatorname{Iso}(S,S')
$$ (eq-esr-field-equation)

for almost every $q\in Q$ ({prf:ref}`prop-null-sets-in-products`(2)). Let $Q_1\subseteq Q$ be a Borel set of measure $1$ such that
{eq}`eq-esr-field-equation` holds for all $q\in Q_1$ and all $h\in H$.

The space $\operatorname{Iso}(S,S')$ is Polish ({prf:ref}`thm-automorphism-group-is-polish`(1)). By
{prf:ref}`prop-locally-finite-measures`(3) the support of the image of the measure of $Q$ under $\Phi$ is not empty. Let $\varphi$ be a
point of it. So $\Phi^{-1}(O)$ has positive measure for every open neighbourhood $O$ of $\varphi$.

*Good returns.* Let $i\in\mathbb{N}$ and $k\in\Gamma$. Let $O_0\supseteq O_1\supseteq\cdots$ be a base of open neighbourhoods of $\varphi$,
and let $D_0\subseteq D_1\subseteq\cdots$ be finite sets with the union $G$. For $n\geq i$ we apply
{prf:ref}`prop-returns-with-a-compact-factor` to $H$, to $E_0=Q_1\cap\Phi^{-1}(O_n)$, to $M=n$, to the label $k$, and to the finite set
$D_n$. This gives $d_n\in H\setminus D_n$ and a point $q_n=(x_n,c_n)\in Q_1$ with

$$
\begin{gathered}
\Phi(q_n)\in O_n,\qquad\Phi(d_nq_n)\in O_n,\qquad\sigma(d_n,x_n)(i)=i,\qquad\gamma_i(d_n,x_n)=k,\\
\sigma(d_n,x_n)(l)>n\quad\text{for all }l\leq n\text{ with }l\neq i.
\end{gathered}
$$ (eq-esr-good-returns)

The sequence $(d_n)$ tends to infinity in $G$. Let $T_n=a_{d_n}(q_n)$, and let $\Pi_{i,k}$ be the operator on $L^2(S)$ in
{prf:ref}`lem-weak-limits-of-permuted-koopman-operators`(1). For an isomorphism $T$ of probability spaces let $U_Tf=f\circ T^{-1}$. We claim
that

$$
U_{T_n}\to\Pi_{i,k}\quad\text{in the weak operator topology.}
$$ (eq-esr-source-limit)

The automorphism $T_n$ is of the form in the lemma, with $\sigma_n=\sigma(d_n,x_n)$, $\gamma_{n,l}=\gamma_l(d_n,x_n)$, and with the
automorphism of $Z$ that is given by $d_n$. By {eq}`eq-esr-good-returns` the hypotheses of (1) of the lemma on $\sigma_n$ and $\gamma_{n,l}$
hold. The action on $Z$ is mixing by {prf:ref}`prop-rules-for-the-regular-representation`(4) and
{prf:ref}`prop-mixing-by-koopman-coefficients`, and so the hypothesis on $\tau_n$ holds. This proves the claim.

*The limit on the other side.* Let $T'_n=a'_{\theta(d_n)}(R(q_n))$, which is an automorphism of $S'$, and let $V=U_\varphi\colon L^2(S)\to
L^2(S')$, a unitary operator. By {eq}`eq-esr-field-equation` $T'_n=\Phi(d_nq_n)T_n\Phi(q_n)^{-1}$. We claim that

$$
U_{T'_n}\to V\Pi_{i,k}V^{*}\quad\text{in the weak operator topology.}
$$ (eq-esr-target-limit)

If $\varphi_n\to\varphi$ in $\operatorname{Iso}(S,S')$, then $\varphi^{-1}\varphi_n$ and $\varphi_n^{-1}\varphi$ converge to the identity in
$\operatorname{Aut}(S)$ ({prf:ref}`thm-automorphism-group-is-polish`(2)), and by {prf:ref}`prop-weak-topology-on-automorphisms`(2)
$U_{\varphi_n}=VU_{\varphi^{-1}\varphi_n}\to V$ and $U_{\varphi_n}^{*}=U_{\varphi_n^{-1}\varphi}V^{*}\to V^{*}$ in the strong operator
topology. This holds for $\varphi_n=\Phi(q_n)$ and for $\varphi_n=\Phi(d_nq_n)$. So for $\xi,\eta\in L^2(S')$

$$
\langle U_{T'_n}\xi,\eta\rangle=\langle U_{T_n}U_{\Phi(q_n)}^{*}\xi,\,U_{\Phi(d_nq_n)}^{*}\eta\rangle\to\langle\Pi_{i,k}V^{*}\xi,V^{*}\eta\rangle,
$$

because the operators $U_{T_n}$ have the norm $1$. This proves the claim. The automorphism $T'_n$ is also of the form in
{prf:ref}`lem-weak-limits-of-permuted-koopman-operators`, for $\rho'$ and $Z'$: if $x'_n$ is the coordinate of $R(q_n)$ in $B$, then the
permutation is $\sigma'_n=\sigma(\theta(d_n),x'_n)$, the labels are $\gamma'_{n,j}=\gamma_j(\theta(d_n),x'_n)$, and the automorphism of $Z'$
is that of $\theta(d_n)$. Since $\theta$ is injective, $(\theta(d_n))$ tends to infinity, and the hypothesis on $\tau_n$ holds.

*Images of the coordinate algebras.* We use the notation $\mathcal{M}_i$ of the lemma, for $S$ and for $S'$. For a $\sigma$-algebra
$\mathcal{M}$ of Borel sets of $S$ that contains the null sets let $\varphi(\mathcal{M})$ be the $\sigma$-algebra of the Borel sets of $S'$
whose class is $\varphi(M)$ for some $M\in\mathcal{M}$. Then $VL^2(S,\mathcal{M})=L^2(S',\varphi(\mathcal{M}))$. We show that for every
$i\in\mathbb{N}$ there is $j\in\mathbb{N}$ with

$$
\varphi(\mathcal{Y}_i)=\mathcal{Y}'_j.
$$ (eq-esr-coordinate-algebras)

Let $k=e$ in the preceding steps. The operator $\Pi_{i,e}$ is the orthogonal projection onto $L^2(S,\mathcal{Y}_i)$. So $V\Pi_{i,e}V^{*}$ is
the orthogonal projection onto $L^2(S',\varphi(\mathcal{Y}_i))$. By {eq}`eq-esr-target-limit` and by (2) and (3) of the lemma for $\rho'$
and $\mathcal{I}'$ we have: for every $j\in\mathbb{N}$ either $\mathcal{Y}'_j\subseteq\varphi(\mathcal{Y}_i)$ or
$\varphi(\mathcal{Y}_i)\cap\mathcal{Y}'_j\subseteq\mathcal{I}'_j$, and $\varphi(\mathcal{Y}_i)$ is the smallest $\sigma$-algebra that
contains $\varphi(\mathcal{Y}_i)\cap\mathcal{Y}'_j$ for all $j$.

The same can be said with the two sides exchanged. Indeed $\Psi^{-1}$ is an isomorphism along $\theta^{-1}$, and it is given by $R^{-1}$ and
by the field $q'\mapsto\Phi(R^{-1}(q'))^{-1}$. Since $R$ preserves the measures and the inversion is a homeomorphism from
$\operatorname{Iso}(S,S')$ to $\operatorname{Iso}(S',S)$, the point $\varphi^{-1}$ is in the support of the image of the measure of $Q'$
under this field. So the preceding steps apply to $\Psi^{-1}$ and $\varphi^{-1}$. If we apply $\varphi$ to the result, we get: for all
$i,j\in\mathbb{N}$ either $\varphi(\mathcal{Y}_i)\subseteq\mathcal{Y}'_j$ or
$\varphi(\mathcal{Y}_i)\cap\mathcal{Y}'_j\subseteq\varphi(\mathcal{I}_i)$, and $\mathcal{Y}'_j$ is the smallest $\sigma$-algebra that
contains $\varphi(\mathcal{Y}_i)\cap\mathcal{Y}'_j$ for all $i$.

Let $i\in\mathbb{N}$. If $\varphi(\mathcal{Y}_i)\cap\mathcal{Y}'_j\subseteq\varphi(\mathcal{I}_i)$ for all $j$, then
$\varphi(\mathcal{Y}_i)\subseteq\varphi(\mathcal{I}_i)$, because $\varphi(\mathcal{Y}_i)$ is generated by these intersections. So
$\mathcal{Y}_i\subseteq\mathcal{I}_i$, and since $\mathcal{I}$ contains the null sets, $\mathcal{I}=\mathcal{Y}$, which is excluded. So
there is $j$ with $\varphi(\mathcal{Y}_i)\subseteq\mathcal{Y}'_j$. In the same way, since $\mathcal{I}'\neq\mathcal{Y}'$, there is $i'$ with
$\mathcal{Y}'_j\subseteq\varphi(\mathcal{Y}_{i'})$. Then $\mathcal{Y}_i\subseteq\mathcal{Y}_{i'}$. Since $\mathcal{I}\neq\mathcal{Y}$, there
is a Borel set $M\subseteq Y$ with $0<\nu(M)<1$. If $i\neq i'$, then $\operatorname{pr}_i^{-1}(M)$ is independent of all sets in
$\mathcal{Y}_{i'}$, and so of itself, which is not possible because $\nu(M)^2\neq\nu(M)$. So $i=i'$, and {eq}`eq-esr-coordinate-algebras`
holds.

*The isomorphism of the fibres.* Let $i=0$, and let $j$ be as in {eq}`eq-esr-coordinate-algebras`. For Borel sets $M\subseteq Y$ let
$M'\subseteq Y'$ be a Borel set with $\varphi(\operatorname{pr}_0^{-1}(M))=\operatorname{pr}_j^{-1}(M')$ almost everywhere. The class of
$M'$ is unique, and $M\mapsto M'$ is an isomorphism between the measure algebras of $\nu$ and $\nu'$ that preserves the measure. By
{prf:ref}`thm-automorphisms-and-the-measure-algebra` there is $\psi\in\operatorname{Iso}(Y,Y')$ with $M'=\psi(M)$ almost everywhere for all
$M$. By linearity and continuity

$$
V(f\circ\operatorname{pr}_0)=(f\circ\psi^{-1})\circ\operatorname{pr}_j\qquad(f\in L^2(\nu)).
$$ (eq-esr-fibre-isomorphism)

*The conjugation.* Let $k\in\Gamma$, let $(d_n)$, $(q_n)$, $T'_n$, $\sigma'_n$, and $\gamma'_{n,j}$ be as above for $i=0$ and this $k$, and
let $\beta=\psi\rho(k)\psi^{-1}\in\operatorname{Aut}(Y',\nu')$. For $f'\in L^2(\nu')$ let $f=f'\circ\psi$. By {eq}`eq-esr-fibre-isomorphism`

$$
V\Pi_{0,k}V^{*}(f'\circ\operatorname{pr}_j)=V\Pi_{0,k}(f\circ\operatorname{pr}_0)
=V\big((f\circ\rho(k)^{-1})\circ\operatorname{pr}_0\big)=(f'\circ\beta^{-1})\circ\operatorname{pr}_j .
$$

So {eq}`eq-esr-target-limit` says that

$$
\big(f'\circ\rho'(\gamma'_{n,j})^{-1}\big)\circ\operatorname{pr}_{\sigma'_n(j)}
\longrightarrow(f'\circ\beta^{-1})\circ\operatorname{pr}_j
$$ (eq-esr-limit-in-one-coordinate)

weakly in $L^2(S')$ for all $f'\in L^2(\nu')$. Since $\mathcal{I}'\neq\mathcal{Y}'$ and $\mathcal{I}'$ contains the null sets, there is
$f'\neq0$ in $L^2(\nu')$ that is orthogonal to $L^2(\nu',\mathcal{I}')$. In particular $\int f'\,d\nu'=0$. The inner product of the left
side of {eq}`eq-esr-limit-in-one-coordinate` with the right side is $0$ if $\sigma'_n(j)\neq j$, and it tends to $\|f'\|^2>0$. So
$\sigma'_n(j)=j$ for all large $n$, and $\langle f'\circ\rho'(\gamma'_{n,j})^{-1},f'\circ\beta^{-1}\rangle\to\|f'\|^2$. Since $\rho'$ is
mixing off $\mathcal{I}'$, no subsequence of $(\gamma'_{n,j})_n$ tends to infinity in $\Gamma$. So this sequence has only finitely many
values, and there is $k'\in\Gamma$ with $\gamma'_{n,j}=k'$ for infinitely many $n$. Now {eq}`eq-esr-limit-in-one-coordinate` gives
$f'\circ\rho'(k')^{-1}=f'\circ\beta^{-1}$ for all $f'\in L^2(\nu')$, and $\beta=\rho'(k')$ by
{prf:ref}`prop-weak-topology-on-automorphisms`(1). So $\psi\rho(\Gamma)\psi^{-1}\subseteq\rho'(\Gamma)$.

The same argument for $\Psi^{-1}$ and $\varphi^{-1}$, with the coordinates $j$ of $S'$ and $0$ of $S$, for which
$\varphi^{-1}(\mathcal{Y}'_j)=\mathcal{Y}_0$ and which give the isomorphism $\psi^{-1}$, shows that
$\psi^{-1}\rho'(\Gamma)\psi\subseteq\rho(\Gamma)$. This proves (1).
:::

The proof does not use that $\rho(\Gamma)$ is closed in $\operatorname{Aut}(Y,\nu)$. The theorem says nothing about actions $\rho$ that are
not mixing off a proper $\sigma$-algebra, for example about the trivial action of an infinite group $\Gamma$. In the next corollary an
arbitrary action of a quotient of $\Gamma$ is completed by a Bernoulli action to an action that is mixing off the $\sigma$-algebra of the
first factor.

:::{prf:corollary} Recovery of an action of a quotient group
:label: cor-recovery-of-an-action-of-a-quotient-group

Let $\Gamma$ be a countable group with an infinite normal subgroup $\Delta$ such that $\vartheta(\Delta)=\Delta$ for every automorphism
$\vartheta$ of $\Gamma$, and let $q\colon\Gamma\to L$ be the quotient homomorphism to $L=\Gamma/\Delta$. Let $\Omega=\{0,1\}^\Gamma$ with
the product $\omega$ of the uniform measures on $\{0,1\}$ and with the Bernoulli action of $\Gamma$. For an action $\alpha$ of $L$ on a
standard probability space $(A,\mu_A)$ by Borel maps that preserve $\mu_A$ let $\rho_\alpha$ be the action

$$
\rho_\alpha(k)(a,s)=(\alpha(q(k))a,ks)\qquad(k\in\Gamma,\ a\in A,\ s\in\Omega)
$$

of $\Gamma$ on $(A\times\Omega,\mu_A\otimes\omega)$, and let $\mathcal{I}_A$ be the $\sigma$-algebra of the Borel sets of $A\times\Omega$
that are equal almost everywhere to a set $M\times\Omega$ with a Borel set $M\subseteq A$.

1. The homomorphism $\rho_\alpha\colon\Gamma\to\operatorname{Aut}(A\times\Omega,\mu_A\otimes\omega)$ is injective, $\mathcal{I}_A$ is
   invariant and does not contain all Borel sets, and $\rho_\alpha$ is mixing off $\mathcal{I}_A$. The sets in $\mathcal{I}_A$ are the Borel
   sets $M\subseteq A\times\Omega$ such that, for every $k\in\Delta$, $\rho_\alpha(k)M$ is equal to $M$ almost everywhere.
1. The map $\alpha\mapsto\rho_\alpha$ is a homeomorphism from $\operatorname{Act}_L(A,\mu_A)$ onto a closed subset of
   $\operatorname{Act}_\Gamma(A\times\Omega,\mu_A\otimes\omega)$. Let $G$ be a countably infinite group with a strictly free action on a
   standard Borel space $B$ by Borel maps that preserve the probability measure $\mu$, let $E$ be its orbit equivalence relation, let
   $(F,\widetilde c)$ be a labelled subrelation of $E$ with labels in $\Gamma$ that has controlled returns, and let every class of $E$
   contain the same number of classes of $F$. Then $\alpha\mapsto X(\rho_\alpha)$ is a homeomorphism from $\operatorname{Act}_L(A,\mu_A)$
   onto a closed set of actions of $G$, and if $\alpha$ is isomorphic modulo null sets to an action $\alpha'$ of $L$ on $(A',\mu_{A'})$,
   then $X(\rho_\alpha)$ is isomorphic modulo null sets to $X(\rho_{\alpha'})$.
1. Let $G$, $B$, $E$, and $(F,\widetilde c)$ be as in (2), let moreover $B$ be a singular base for $G$, and let $(F,\widetilde c)$ be
   sparse. Let $\alpha$ and $\alpha'$ be actions of $L$ on $(A,\mu_A)$ and on $(A',\mu_{A'})$, let $(C,Z)$ and $(C',Z')$ be pairs of
   auxiliary factors for $G$, and let $\theta\colon H\to K$ be an isomorphism between subgroups of finite index in $G$. If there is an
   isomorphism along $\theta$ from $X(\rho_\alpha)\times C\times Z$ to $X(\rho_{\alpha'})\times C'\times Z'$, then there are
   $S\in\operatorname{Iso}(A,A')$ and an automorphism $\vartheta$ of $\Gamma$ such that, for the automorphism $\overline\vartheta$ of $L$
   with $\overline\vartheta\circ q=q\circ\vartheta$,

   $$
     S\alpha(l)S^{-1}=\alpha'(\overline\vartheta(l))\qquad(l\in L).
   $$

   If moreover every automorphism of $\Gamma$ induces an inner automorphism of $L$, then $\alpha$ and $\alpha'$ are isomorphic modulo null
   sets.
:::

:::{prf:proof}
(1) Since $\Gamma$ is infinite, every $k\neq e$ satisfies $ks\neq s$ for almost every $s\in\Omega$
({prf:ref}`prop-bernoulli-actions-are-free`(1)). So $\rho_\alpha$ is injective. The $\sigma$-algebra $\mathcal{I}_A$ is invariant by the
definition of $\rho_\alpha$. The set $A\times\{s:s(e)=1\}$ is not in $\mathcal{I}_A$, since for every $a$ the measure of its section is
$\frac12$. The Koopman representation on $L^2_0(\omega)$ embeds in a multiple of the regular representation of $\Gamma$
({prf:ref}`prop-bernoulli-koopman-representation`(1)). By {prf:ref}`prop-products-and-the-regular-representation` the same holds for the
representation on the orthogonal complement of $L^2(\mu_A\otimes\omega,\mathcal{I}_A)$, and so it is mixing
({prf:ref}`prop-rules-for-the-regular-representation`(4)).

By the same reasons the action of $\Gamma$ on $\Omega$ is mixing ({prf:ref}`prop-mixing-by-koopman-coefficients`), and the action of the
infinite subgroup $\Delta$ is ergodic ({prf:ref}`prop-mixing-of-infinite-subgroups`(3)). For $k\in\Delta$ we have
$\rho_\alpha(k)(a,s)=(a,ks)$. So the sets in $\mathcal{I}_A$ are invariant under $\Delta$ up to null sets. Conversely let $M$ be a Borel set
with this property, and let $M_a=\{s:(a,s)\in M\}$. By {prf:ref}`thm-fubini`, for almost every $a\in A$ the set $M_a$ is equal to $kM_a$
almost everywhere for all $k\in\Delta$, and so $\omega(M_a)\in\{0,1\}$. Hence $M$ is equal almost everywhere to
$\{a:\omega(M_a)=1\}\times\Omega$.

(2) For Borel sets $M\subseteq A$ and $N\subseteq\Omega$ we have $\rho_\alpha(k)(M\times N)=\alpha(q(k))M\times kN$. If $\alpha_n\to\alpha$,
then $\rho_{\alpha_n}(k)(M\times N)\to\rho_\alpha(k)(M\times N)$ in the measure algebra, and so $\rho_{\alpha_n}\to\rho_\alpha$ by
{prf:ref}`prop-convergence-of-automorphisms`. Let $\alpha_n\in\operatorname{Act}_L(A,\mu_A)$ be such that $\rho_{\alpha_n}$ converges in
$\operatorname{Act}_\Gamma(A\times\Omega,\mu_A\otimes\omega)$ to an action $\rho$. For $N=\Omega$ we see that $(\alpha_n(l)M)_n$ is a Cauchy
sequence for all $l\in L$ and all Borel sets $M\subseteq A$. By {prf:ref}`prop-cauchy-criterion-for-automorphisms` and since the composition
is continuous, $\alpha_n$ converges to an action $\alpha$, and $\rho=\rho_\alpha$. If $\rho=\rho_{\alpha'}$, then $\alpha=\alpha'$, because
$\rho_{\alpha'}(k)(M\times\Omega)=\alpha'(q(k))M\times\Omega$ ({prf:ref}`thm-automorphisms-and-the-measure-algebra`). So the image is
closed, and the map is injective with a continuous inverse. Together with {prf:ref}`prop-extension-map-is-a-closed-embedding` this gives the
second claim. If $S\in\operatorname{Iso}(A,A')$ satisfies $S\alpha(l)S^{-1}=\alpha'(l)$ for all $l\in L$, then $(a,s)\mapsto(Sa,s)$
conjugates $\rho_\alpha$ to $\rho_{\alpha'}$, and {prf:ref}`prop-extension-free-and-continuous`(4) gives the last claim.

(3) By (1) and {prf:ref}`thm-recovery-of-the-coordinate-action` there are $\psi\in\operatorname{Iso}(A\times\Omega,A'\times\Omega)$ and an
automorphism $\vartheta$ of $\Gamma$ with $\psi\rho_\alpha(k)\psi^{-1}=\rho_{\alpha'}(\vartheta(k))$ for all $k\in\Gamma$. Since
$\vartheta(\Delta)=\Delta$, $\psi$ maps the sets that are invariant under $\rho_\alpha(\Delta)$ up to null sets to those that are invariant
under $\rho_{\alpha'}(\Delta)$ up to null sets. By (1) it maps the classes of the sets $M\times\Omega$ onto the classes of the sets
$M'\times\Omega$. By {prf:ref}`prop-conjugacy-over-a-factor`(2) there is $S\in\operatorname{Iso}(A,A')$ such that the first coordinate of
$\psi(a,s)$ is $S(a)$ for almost every $(a,s)$. For $k\in\Gamma$ the first coordinate of
$\psi(\rho_\alpha(k)(a,s))=\rho_{\alpha'}(\vartheta(k))\psi(a,s)$ is $S\alpha(q(k))a$ on the one hand and $\alpha'(q(\vartheta(k)))S(a)$ on
the other, for almost every $(a,s)$. This is the equation in (3).

Suppose now that $\overline\vartheta(l)=ulu^{-1}$ for all $l\in L$ with a fixed $u\in L$. Then $S_1=\alpha'(u)^{-1}S$ satisfies
$S_1\alpha(l)S_1^{-1}=\alpha'(u^{-1})\alpha'(ulu^{-1})\alpha'(u)=\alpha'(l)$ for all $l\in L$.
:::

A trivial group $L$ is allowed in the corollary. Then $\Delta=\Gamma$ is infinite, and the actions $\rho_\alpha$ are the products of a
trivial action and a Bernoulli action. The conclusion in (3) says in this case that $(A,\mu_A)$ and $(A',\mu_{A'})$ are isomorphic.

% history

Feldman and Moore defined in 1977 the cocycles of a countable equivalence relation on a measure space, with values in a group (Section 5,
pp. 304–305 of {cite}`FeldmanMoore1977`). In 2007 Epstein constructed, from two free actions whose orbit equivalence relations satisfy
$F\subseteq E$ and from an action on a probability space $Z$ of the group that generates $F$, an action of the group that generates $E$ on
the space of the pairs of a point $x$ and of an equivariant map from the orbit of $x$ to $Z$, and she identified this space with a product
by means of the points of the orbit that are the first ones in their classes (Theorem 2.1 and its proof, pp. 4–5 of {cite}`Epstein2007`).
This is the construction of {prf:ref}`def-extension-over-a-subrelation` for labels that come from a free action. She remarks that actions
co-induced from a subgroup had appeared before in a paper of Dooley, Golodets, Rudolph, and Sinel'shchikov and in one of Gaboriau (p. 3 of
{cite}`Epstein2007`). Together with a theorem of Gaboriau and Lyons she used the construction to show that every countable nonamenable group
has a continuum of free ergodic actions that preserve a probability measure and are pairwise not orbit equivalent (Theorem 1.1 and Corollary
1.2, p. 2 of {cite}`Epstein2007`).

Ioana, Kechris, and Tsankov studied the construction in 2009. They introduced the function that gives, for an automorphism $S$, the measure
of the points $x$ with $S(x)\mathrel Fx$, and showed that it is positive definite (p. 1 of {cite}`IoanaKechrisTsankov2009`). They remarked
that the co-induced action does not depend, up to isomorphism, on the choice of the representatives, that it has the base as a factor, and
that it depends continuously on the action on the fibre (Section 3(A), pp. 21–23 of {cite}`IoanaKechrisTsankov2009`). For a mixing base they
proved that all co-induced actions are mixing if and only if this function vanishes at infinity on the group (Theorem 3.3, pp. 26–27 of
{cite}`IoanaKechrisTsankov2009`), which is {prf:ref}`prop-extension-mixing-of-every-order`(1) and (3) for $k=1$.

The other results of this page come from a preprint of Lupini of 2026, which has not been refereed. He constructed a hyperfinite subrelation
with a weight that vanishes at infinity and with isolated returns that have prescribed labels (Lemma 7, pp. 12–15 of
{cite}`LupiniMixingActions2026`), and then one with a square summable weight and with returns in prescribed subgroups of finite index
(Section 9, pp. 22–23 of {cite}`LupiniMixingActions2026`), as in {prf:ref}`lem-sparse-hyperfinite-subrelation`. Square summability is
stronger than the condition of Ioana, Kechris, and Tsankov, and he used it to compute the Koopman representation of the extension (Theorem
14(1), pp. 24–25 of {cite}`LupiniMixingActions2026`). He recovered the action on the coordinates from weak limits of Koopman operators
(Lemma 8 and Proposition 9, pp. 16–18 of {cite}`LupiniMixingActions2026`), also from the restriction to a subgroup of finite index (Theorem
13, pp. 22–24 of {cite}`LupiniMixingActions2026`) and from products with compact actions and with Bernoulli actions (Theorem 14(2), pp.
24–26 of {cite}`LupiniMixingActions2026`). His aim is a reduction of the conjugacy of the actions of amenable groups to the conjugacy of
mixing actions of an arbitrary countably infinite group.

The statements on this page differ from those of the preprint in the following points. The returns in {prf:ref}`def-labelled-subrelation`
are controlled by an arbitrary map from the group to a finite set, where the preprint uses homomorphisms to finite symmetric groups. The
recovery is stated for all actions that are mixing off a proper $\sigma$-algebra, and it is not assumed that the image of the group of
labels in the automorphism group of the fibre is closed. The preprint treats the actions in
{prf:ref}`cor-recovery-of-an-action-of-a-quotient-group`.
