(sec-proofs-frechet-banach)=
# Proofs: Fréchet and Banach subspaces

This section continues [](#sec-proofs-polish-subgroups). It
reproduces Sections 10 and 11 and Appendix A of the paper {cite}`LupiniPolishSubgroupsArXiv2026`,
in its second arXiv version, with the conventions described there. As the
encyclopaedia requires every result to be proved, the argument for
{prf:ref}`thm-cc-characterize-solecki-frechet`, which the paper gives in the
sentence before it, is set out as its proof.

(sec-cc-frechetable)=
## Fréchet subspaces

In this and the following section, we assume all the vector spaces to be
over the reals. Similar considerations apply to complex vector spaces.
Recall that a *Fréchet space* is a locally convex topological
vector space whose topology is induced by a complete, translation-invariant
metric. Thus, the additive group of a separable Fréchet space is a
Polish group. In analogy with the notion of Polish subgroup of a Polish
group, we consider the notion of Fréchet subspace of a separable Fr
échet space.

:::{prf:definition}
:label: def-cc-frechetable

Suppose that $X$ is a separable Fréchet
space, and $Y$ is a subspace of $X$. Then we call $Y$ a *Fréchet subspace* if there exists a separable Fréchet space topology on $Y$
whose open sets are Borel in $X$.
:::

This notion was considered by Saint Raymond in {cite}`SaintRaymond1976`: a subspace $Y$ of $X$ is a Fréchet subspace if
and only if *it has a separable model* according to Definition 1 of {cite}`SaintRaymond1976`. Notice that a Fréchet subspace of $X$
is, in particular, a Polish subgroup of the additive group of $X$. Thus,
if it exists, the separable Fréchet space topology on $Y$ as in
{prf:ref}`def-cc-frechetable`, is unique; see also Corollary
4.38 and Example 5, p. 117 of {cite}`Osborne2014`. A subspace $Y$ of a separable Fréchet
space $X$ is a Fréchet subspace if and only if there exists a separable Fré
chet space $Z$ and a continuous linear map $\varphi :Z\rightarrow X$ with
image equal to $Y$ (Proposition 4 of {cite}`SaintRaymond1976`). If $Y$
is a Fréchet subspace of $X$, then the separable Fréchet space
topology on $Y$ is the Mackey topology $\tau(Y,Y^\sharp)$,
where $Y^\sharp$ is the space of Borel linear functionals for the
inherited Borel structure. Thus it is the finest locally convex
topology whose continuous dual is exactly $Y^\sharp$
(Théorème 9, p. 215 of {cite}`SaintRaymond1976`). Furthermore, we
have that a subspace $Y$ of $X$ is a Fréchet subspace if and only if it is a
Polish subgroup of the additive group of $X$, and the Polish topology on 
$Y$ has a basis of zero neighbourhoods consisting of absolutely convex sets.
Here is the step that gives a topological vector space in the reverse
direction. If $U$ is such a neighbourhood, $L=\operatorname{span}_{\mathbb R}U$
is an open subgroup of $Y$, hence has countable index by separability.
The real vector space $Y/L$ is therefore zero, since any nonzero real
vector space is uncountable. Thus
$Y=L=\bigcup_{n\geq1}nU$, so $U$ is absorbing.
Its Minkowski gauge $p_U$ is consequently a finite seminorm.
Choose an absolutely convex neighbourhood $W$ with $W+W\subseteq U$;
then $W\subseteq\{p_U<1\}\subseteq U$.
The gauge balls are open in the group topology: for each
$\varepsilon>0$ choose an integer $m$ with $1/m<\varepsilon$;
the neighbourhood $m^{-1}U=\{y:my\in U\}$ is contained in
$\{p_U<\varepsilon\}$, and use subadditivity at each point of a ball.
The seminorm topology is thus exactly the given group topology,
so scalar multiplication is jointly continuous and $Y$ is locally
convex. A Polish abelian group is complete in its group uniformity;
Proposition 3.33 and Corollary 3.36 of {cite}`Osborne2014`
then give the Fréchet property.

:::{prf:lemma}
:label: lem-cc-frechetable-solecki

Suppose that $X$ is a separable Fréchet
space, and $Y$ a Fréchet subspace of $X$. The first Solecki subgroup 
$s_{1}^{Y}\left( X\right) $ of $X$ relative to $Y$, where $X$ is regarded as
an additive Polish group and $Y$ as a Polish subgroup of $X$, is a Fréchet subspace of $X$.
:::

:::{prf:proof}

By the first-stage formula, for $x\in X$, $x\in s_1^Y(X)$ if and only if for every
open neighbourhood $V$ of zero in $Y$ there exists $z\in Y$ such that $x+z\in 
\overline{V}^{X}$. If $x\in s_1^Y(X)$, $\lambda \in \mathbb{R}$ is nonzero, and $V$
is an open neighbourhood of zero in $Y$, then there exists $z\in Y$ such that 
$x+z\in \overline{\lambda ^{-1}V}^{X}$, whence $\lambda x+\lambda z\in 
\overline{V}^{X}$. This shows that $\lambda x\in s_{1}^{Y}\left( X\right) $,
whence $s_{1}^{Y}\left( X\right) $ is a subspace of $X$.

We now show that $s_{1}^{Y}\left( X\right) $ is a Fréchet subspace of $X$. Since $Y$
is a separable Fréchet space, by the remarks above it has a basis $\left( V_{n}\right) _{n\in \omega }$ of zero neighbourhoods consisting of
absolutely convex sets. Thus, $(\overline{V}_{n}^{X}\cap s_{1}^{Y}\left(
X\right) )_{n\in \omega }$ is a basis of zero neighbourhoods in $s_{1}^{Y}\left( X\right) $ consisting of absolutely convex sets. Thus, $s_{1}^{Y}\left( X\right) $ is a Fréchet subspace of $X$ by the
remarks above again.
:::

We have the following.

:::{prf:theorem}
:label: thm-cc-characterize-solecki-frechet

Suppose that $X$ is a separable
Fréchet space, $Y$ is a Fréchet subspace of $X$, and $\alpha
<\omega _{1}$. Then the $\alpha $-th Solecki subgroup $s_{\alpha }^{Y}\left(
X\right) $ of $X$ relative to $Y$, where $X$ and $Y$ are regarded as
additive groups, is the smallest $\boldsymbol{\Pi }_{1+\alpha +1}^{0}$ Fréchet subspace of $X$ containing $Y$.
:::

:::{prf:proof}
The theorem is an immediate consequence of {prf:ref}`lem-cc-frechetable-solecki` and
{prf:ref}`thm-cc-characterize-solecki`, by induction on $\alpha <\omega
_{1}$.
:::

This linear minimality statement is Saint Raymond's
(Corollaire 53 of {cite}`SaintRaymond1976`); the proof here
identifies its stages with the group-theoretic Solecki stages.
Explicitly, if $A:E\to F$ is a continuous linear injection and
$v_{0,\alpha}:N_\alpha\to F$ is his canonical model, then
$v_{0,\alpha}(N_\alpha)=s_\alpha^{A(E)}(F)$: both are the smallest
$\boldsymbol\Pi^0_{1+\alpha+1}$ linear subspace containing $A(E)$,
by his Corollaire 53 and {prf:ref}`thm-cc-characterize-solecki-frechet`.

The group construction of [](#sec-cc-existence), carried
out over the base group $(\mathbb R,+)$, gives Fréchet realisations.

:::{prf:theorem}
:label: thm-cc-complexity-frechetable

Let $\xi\in\mathcal I_{\mathbb Z}$ and let $X$ be a nontrivial
separable Fréchet space. There exists a proper Fréchet subspace $Y$ of
$X^{\mathbb N}$ with $\ell_{\boldsymbol\Delta}(Y;X^{\mathbb N})=\xi$.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-complexity-frechetable`.* The closed class $\boldsymbol\Pi^0_1$ is realised by $\{0\}$ in
the nontrivial space $X^{\mathbb N}$. For the other classes,
first take the base group in [](#sec-cc-existence) to be
$(\mathbb R,+)$ with its usual absolute value. The spaces $P_\gamma$
and their projective intersections are separable Fréchet spaces:
their topologies are generated by the coordinate and supremum
seminorms in the construction. At the terminal step the summability
and variation conditions give separable Banach spaces of rows,
so their inverse images $S_\alpha$ and $D_\alpha$, with the graph
topologies, are also Fréchet. The insertion and top-row maps are
linear. {prf:ref}`thm-cc-complexityp` therefore realises every
class in the stated sublist in $\mathbb R^{\mathbb N}$.
For a nontrivial separable Fréchet space $X$, choose $z\ne0$.
The map $(t_n)\mapsto(t_nz)$ is a linear homeomorphism of
$\mathbb R^{\mathbb N}$ onto the closed subspace
$(\mathbb Rz)^{\mathbb N}$ of $X^{\mathbb N}$.
Extension from a closed subspace preserves all required upper
bounds, and restriction preserves the exact lower bounds.
:::

The additional successor additive classes in {prf:ref}`thm-cc-classification-frechet` are supplied by {prf:ref}`thm-cc-additive-ranges`; its Banach spaces are already separable Fréchet spaces.

(sec-cc-banachable)=
## Banach subspaces

This section proves the upper restriction for Banach subspaces in
{prf:ref}`thm-cc-complexity-banachable`: among the indices of
$\omega_1^{\boldsymbol\Delta}$, exactly the positive limit ordinals do
not occur. The restriction is a classical consequence of Saint
Raymond's rank theory {cite}`SaintRaymond1976`, in the form of
Theorem 1.1 of {cite}`BDP2000`, which Banakh, Dobrowolski, and Plichko
attribute to him, and of Theorems 1.2–1.3 of {cite}`BDP2000`; we derive it
here from the subgroup classification. Successor stages of a Banach
subspace are again Banach subspaces
({prf:ref}`prop-cc-banachable-successors`), whereas a limit stage
can be a Banach space only if the rank is smaller
({prf:ref}`prop-cc-banachable-limit`); this excludes the
exact classes $\boldsymbol\Pi^0_\lambda$, $\lambda$ a positive limit
({prf:ref}`cor-cc-banachable-limit-collapse`). The existence
statements are also stated in
Theorems 2.6–2.8 and Proposition 2.10 of {cite}`BDP2000`, except for
$D(\boldsymbol\Pi^0_{1+\lambda+1})$ with $\lambda$ zero or a countable
limit, the case $\lambda=0$ being noted there as known; the closed
case is elementary. [](#sec-cc-additive-ranges)
and [](#sec-cc-banach-realizations) supply the additive and difference
realisations, and Appendix [](#sec-cc-tree-spaces) gives explicit
models of the multiplicative classes, with all their Solecki stages
computed.

Let $V$ be a separable Fréchet space. A subspace $X\subseteq V$ is called a 
*Banach subspace* if it is the image of a continuous linear map $T:Z\rightarrow V$ for some separable Banach space $Z$. Equivalently, $X$
admits a separable Banach space topology that makes the inclusion map $X\rightarrow V$
continuous. We have that the Solecki subgroups whose index is a successor
ordinal associated with a Banach subspace of a separable Fréchet
space are also Banach subspaces. Recall that a subset $A$ of a topological vector
space $Z$ is bounded if for every zero neighbourhood $U$ in $Z$ there exists $t>0$ such that $A\subseteq tU$. A Fréchet space is a Banach space if and
only if it has a bounded zero neighbourhood.

:::{prf:proposition}
:label: prop-cc-banachable-successors

Suppose that $V$ is a separable Fréchet space, $X\subseteq V$ is
a Banach subspace. Then $s_{\alpha +1}^{X}\left( V\right) \subseteq V$ is
a Banach subspace for every $\alpha <\omega _{1}$.
:::

In canonical-model form this is
Théorème 38 of {cite}`SaintRaymond1976`, via the identification
following {prf:ref}`thm-cc-characterize-solecki-frechet`.

:::{prf:proof}

It suffices to consider the case $\alpha =0$. Let $B$ be a bounded zero
neighbourhood in $X$. Define $C:=\overline{B}^{V}\cap s_{1}^{X}\left(
V\right) $. As $B$ is bounded in $X$, $\left( 2^{-n}B\right) _{n\in \omega }$
is a basis of zero neighbourhoods in $X$. Thus, $\left( 2^{-n}C\right) _{n\in
\omega }$ is a basis of zero neighbourhoods in $s_{1}^{X}\left( V\right) $.
Thus, $C$ is a bounded zero neighbourhood in $s_{1}^{X}\left( V\right) $.
Whence, $s_{1}^{X}\left( V\right) $ is a Banach space.
:::

:::{prf:theorem}
:label: thm-cc-complexity-banachable

Let $V$ be a separable Fréchet space and let $H$ be a proper
Banach subspace of $V$. Then
$\ell_{\boldsymbol\Delta}(H;V)\in\mathcal I_{\mathrm B}$.
Conversely, for every $\xi\in\mathcal I_{\mathrm B}$ and every
nontrivial separable Banach space $Z$, there is a proper Banach
subspace $H$ of $c_0(\mathbb N;Z)$ with
$\ell_{\boldsymbol\Delta}(H;c_0(\mathbb N;Z))=\xi$.
It can be chosen as the range of a compact injective linear operator
from a separable Banach space. Here $c_0(\mathbb N;Z)$ is the
supremum-norm space of norm-null sequences in $Z$.
:::

The upper restriction follows from
{prf:ref}`cor-cc-banachable-limit-collapse` and
{prf:ref}`thm-cc-complexity`. The realisations are obtained in
{prf:ref}`cor-cc-banach-realizations`
and {prf:ref}`cor-cc-banach-fixed-target`, and the proof is completed in
Subsection [](#sec-cc-final-proofs).

We begin with showing that a Banach subspace of a separable Fréchet
space cannot have complexity class $\boldsymbol{\Pi }_{\lambda }^{0}$ for
some countable limit ordinal $\lambda $.

:::{prf:proposition}
:label: prop-cc-banachable-limit

Suppose that $V$ is a separable Fré
chet space, and $X\subseteq V$ is a Fréchet subspace. Suppose that $s_{\alpha }^{X}\left( V\right) $ is a Banach space for some positive limit ordinal $\alpha $. Then $X$ has Solecki rank *less than* $\alpha $.
:::

The corresponding canonical-model stabilisation is contained in
Théorème 38 of {cite}`SaintRaymond1976`.

:::{prf:proof}

Put $S=s_\alpha^X(V)$ and choose a bounded zero neighbourhood $B$ in
the Banach space $S$. The topology on $S$ is the projective
intersection topology. Hence there are $\beta<\alpha$ and a zero
neighbourhood $C$ in $s_\beta^X(V)$ such that $C\cap S\subseteq B$.
Because $B$ is bounded, its positive scalar dilates form a
neighbourhood basis at zero in $S$. The same is therefore true of
the intersections with $S$ of the corresponding dilates of $C$.
Thus $S$ carries the subspace topology inherited from
$s_\beta^X(V)$. Completeness makes $S$ a closed linear subspace
there. Since $X\subseteq S$ is dense in $s_\beta^X(V)$, we obtain
$S=s_\beta^X(V)$.

The tower is decreasing, so $s_\beta^X(V)=s_{\beta+1}^X(V)$.
Its defining recursion then keeps all subsequent stages equal to
this group. Since the tower eventually reaches $X$, it follows
that $X=s_\beta^X(V)$, and its rank is at most $\beta<\alpha$.
:::

:::{prf:corollary}
:label: cor-cc-banachable-limit-collapse

Suppose that $V$ is a separable Fréchet space, and $X\subseteq V$ is a
Banach subspace. If $X$ is $\boldsymbol{\Pi }_{\lambda }^{0}$ for some
limit ordinal $\lambda <\omega _{1}$, then $X$ is $\boldsymbol{\Pi }_{\beta
}^{0}$ for some $\beta <\lambda $.
:::

:::{prf:proof}

By {prf:ref}`thm-cc-characterize-solecki` we have that $X=s_{\lambda }^{X}\left(
V\right) $ is a Banach space. Thus, by {prf:ref}`prop-cc-banachable-limit` we have that $X$ has Solecki rank $\beta $
for some $\beta <\lambda $, and hence $X$ is $\boldsymbol{\Pi }_{1+\beta
+1}^{0}$ by {prf:ref}`thm-cc-characterize-solecki` again.
:::

(sec-cc-tree-spaces)=
## Appendix: Banach tree spaces

This appendix gives explicit Banach-space models of the
multiplicative classes, with all their Solecki stages computed.
Saint Raymond constructed Banach operator images of these classes
(Théorème 21 and Corollaire 24 of {cite}`SaintRaymond1976`),
and his operators are the ones used in
{prf:ref}`cor-cc-banach-realizations`; the main theorems do not
depend on this appendix. Subsection [](#sec-cc-printed-banach-spaces)
defines the spaces, Subsection [](#sec-cc-printed-approximation)
constructs norm-controlled finite truncations,
Subsection [](#sec-cc-relative-multiplicative) computes the relative
class of each stage, and Subsection [](#sec-cc-printed-solecki-repair)
identifies the Solecki stages and the complexity classes.
Subsection [](#sec-cc-banach-limit) shows that at a limit stage the
condition on all lower rows cannot be replaced by a condition on the
top row. For $\alpha\geq2$ the inclusion $X_\alpha\to X_0$ is not
compact. Indeed, fix a node of rank $2$ and a vector $z\in Z$ of norm
one, and for each child $t$ of that node let $x_t$ have the leaf value
$z$ at the first child of $t$ and all other leaf values zero. These
elements have norm one in $X_\alpha$ and are at distance one from one
another in $X_0$.

(sec-cc-printed-banach-spaces)=
### The spaces

Fix $0<\alpha<\omega_1$ and a nontrivial separable Banach
space $Z$. For readability, write $T=I^\alpha$ for the rooted tree
of node indices, put $r(v)=\gamma$ for $v\in I_\gamma^\alpha$,
and write $v[k]$ for the child
$(k,\boldsymbol n;\gamma_k,\boldsymbol\beta)$ of
$v=(\boldsymbol n;\boldsymbol\beta)$. Thus the root has rank
$\alpha$, and $r(v[k])=r(v)_k$.
Write $T_{\leq\gamma}$ and $T_{<\gamma}$ for the corresponding
sets of nodes. For every $v$ and every $\gamma<r(v)$, the set

$$
 \{k:r(v[k])<\gamma\}
$$

is finite. Each node has finitely many ancestors. Every
$\gamma\leq\alpha$ occurs as a node rank: from a node of larger
rank, choose a child of rank at least $\gamma$ and continue;
the descent terminates because ordinals admit no infinite
strictly decreasing sequence.

The row at a nonleaf $v$ is
$\boldsymbol{x}(v)=(kx(v[k]))_{k\in\mathbb N}$, and $x(v)$ is its limit
when this exists. At a leaf, the row is constantly $x(v)$.
Set

$$
 C_\gamma=\{(v,k):r(v[k])<\gamma<r(v)\}.
$$

These are the coordinates crossing level $\gamma$. With $X_0=c_0(T_0;Z)$ and
$X_{<\gamma}=\bigcap_{\xi<\gamma}X_\xi$, the recursive definition is

$$
\begin{split}
 X_\gamma=\{x\in X_{<\gamma}:\;&
   (\boldsymbol{x}(v))_{v\in T_{\leq\gamma}}
            \in c_0(T_{\leq\gamma};c(\mathbb N;Z)),\\
 & (kx(v[k]))_{(v,k)\in C_\gamma}\in c_0(C_\gamma;Z)\},
  \qquad 0<\gamma\leq\alpha.
\end{split}
$$ (eq-cc-printed-full-definition)

The first condition requires the rows up to level $\gamma$ to
converge and to be uniformly small off finite sets of nodes; the
second controls the coordinates crossing level $\gamma$, and makes
the norms increase with $\gamma$ ({prf:ref}`lem-cc-printed-banach`).
Both conditions are imposed at every stage, including limit stages.
Denote by
$\|x\|_\gamma$ the maximum of the two displayed $c_0$ norms;
$\|x\|_0$ is the usual norm on $c_0(T_0;Z)$.

:::{prf:lemma}
:label: lem-cc-printed-banach

For every $\gamma\leq\alpha$, $X_\gamma$ is a separable Banach
space. For $\xi<\gamma$ and $x\in X_\gamma$,

$$
 \|x\|_\xi\leq\|x\|_\gamma.
$$

Every node value of rank at most $\gamma$ is continuous on
$X_\gamma$, and $X_{<\gamma}$ has its projective Fréchet topology.
:::

:::{prf:proof}

The row coordinates contributing to $\|x\|_\xi$ also occur at
level $\gamma$. For a crossing coordinate $(v,k)\in C_\xi$,
either $r(v)\leq\gamma$, in which case
$\|kx(v[k])\|\leq\|\boldsymbol{x}(v)\|_\infty$, or
$r(v)>\gamma$, in which case $(v,k)\in C_\gamma$.
This proves the norm inequality, as in Lemma 10.7 of {cite}`LupiniJEMS2026`.
Node evaluation is bounded by the corresponding row norm.

Proceed by induction on $\gamma$. A Cauchy sequence in $X_\gamma$
is Cauchy in every earlier $X_\xi$ by the inequality just proved.
Completeness at earlier stages gives compatible limits, hence a
limit $x\in X_{<\gamma}$. Its two families in
{eq}`eq-cc-printed-full-definition` are the norm limits of the
corresponding families of the Cauchy sequence: each individual
coordinate is continuous on $X_{<\gamma}$, since it is formed
from node values of rank strictly below $\gamma$.
The two $c_0$ spaces are complete, so both limiting families
belong to those spaces and the convergence is in $\|\cdot\|_\gamma$.
Thus $X_\gamma$ is complete. The map to the product of the two
$c_0$ spaces is an isometry. Both factors are separable, so
$X_\gamma$ is separable. Finally, a countable projective
intersection of the earlier Banach spaces is Fréchet.
:::

(sec-cc-printed-approximation)=
### Finite-subtree truncations and norm-controlled approximation

For a finite set $F\subseteq T$, put
$\downarrow F=\{u:u\leq v\text{ for some }v\in F\}$,
where $u\leq v$ means that $u$ is a descendant of $v$ or equals $v$.
Given leaf coordinates $x$, let $P_Fx$ agree with $x$ on the
leaves in $\downarrow F$ and vanish on the other leaves.

:::{prf:lemma}
:label: lem-cc-printed-truncation

Let $0\leq\gamma\leq\alpha$, $x\in X_\gamma$, and
$F\subseteq T_{\leq\gamma}$ be finite. Then $P_Fx\in X_\alpha$.
At every node its value is $x(v)$ if $v\in\downarrow F$, and
zero otherwise. For every $\xi\leq\gamma$,

$$
 \|P_Fx\|_\xi\leq\|x\|_\xi.
$$

If $\gamma>0$ and $F\subseteq T_{<\gamma}$, then also

$$
 \|P_Fx\|_\alpha\leq\|x\|_\gamma.
$$ (eq-cc-printed-truncation-bound)

:::

:::{prf:proof}

Put $D=\downarrow F$ and $y=P_Fx$. Induction on node rank proves
the asserted formula for the values. At a node in $D$, the entire
subtree is retained, so its row agrees with the original row.
At a node outside $D$, its children can have nonzero values only
when they belong to $D$. There are only finitely many such edges:
the child must be a maximal node of $D$, hence a maximal member
of $F$. Thus a row outside $D$ is finitely supported and has
limit zero. Only finitely many of these rows can be nonzero.

We check membership at every stage, without discarding either
$c_0$ condition. If $\xi\leq\gamma$, each row of $y$ at rank
at most $\xi$ is obtained by setting some entries of the
corresponding row of $x$ to zero. It is convergent by the preceding
paragraph, and its norm is no larger. Each crossing coordinate
at level $\xi$ is likewise either unchanged or zero. Both
families therefore satisfy their $c_0$ conditions, and
$\|y\|_\xi\leq\|x\|_\xi$.
If $\xi>\gamma$, the rows inside $D$ form a subfamily of the
$c_0$ family of rows of $x$ at level $\gamma$; the remaining
nonzero rows are the finitely many boundary rows just described.
A nonzero crossing coordinate at level $\xi$ must cross from
outside $D$ to a maximal node of $D$, so there are only finitely
many. This proves $y\in X_\xi$ at all remaining stages.

Suppose now that $F\subseteq T_{<\gamma}$. Rows inside $D$,
and boundary rows whose parent has rank at most $\gamma$, are
bounded by $\|x\|_\gamma$. For a nonzero entry in a boundary
row of rank greater than $\gamma$, the retained child has rank
strictly below $\gamma$. The entry is therefore a crossing
coordinate in $C_\gamma$, and has the same bound. Since
$C_\alpha$ is empty, this proves
{eq}`eq-cc-printed-truncation-bound`.
:::

:::{prf:lemma}
:label: lem-cc-printed-density-balls

The space $X_\alpha$ is dense in $X_\gamma$ for every
$\gamma<\alpha$. For $0<\gamma<\alpha$ and every $r>0$,

$$
 B_\gamma(r)\subseteq
       \overline{B_\alpha(r)}^{\,X_{<\gamma}},
 \qquad B_\xi(r)=\{x\in X_\xi:\|x\|_\xi\leq r\}.
$$ (eq-cc-printed-ball-closure)

:::

:::{prf:proof}

Fix $x\in X_\gamma$ and $\varepsilon>0$. Choose a finite set
$E\subseteq T_{\leq\gamma}$ outside which the row norms of $x$
are at most $\varepsilon$, and a finite set $A\subseteq C_\gamma$
outside which the crossing-coordinate norms are at most
$\varepsilon$. For $\gamma=0$, take $A=\varnothing$ and let $E$ consist of the
finitely many leaf coordinates of norm greater than $\varepsilon$. Put

$$
 F=E\cup\{v[k]:(v,k)\in A\}.
$$

All rows indexed by $E$ are retained in full by $P_F$; all crossing
coordinates indexed by $A$ are also retained. In the other rows
and crossing coordinates, the error consists of entries of $x$
that have been set to zero, and is bounded by $\varepsilon$.
Thus $\|x-P_Fx\|_\gamma\leq\varepsilon$.
{prf:ref}`lem-cc-printed-truncation` gives $P_Fx\in X_\alpha$,
proving density.

For {eq}`eq-cc-printed-ball-closure`, let $x\in B_\gamma(r)$.
A neighbourhood of $x$ in $X_{<\gamma}$ contains a neighbourhood
given by $\|x-y\|_\xi<\varepsilon$ for some $\xi<\gamma$;
this follows from monotonicity of the earlier norms. Carry out
the preceding truncation at level $\xi$, with error less than
$\varepsilon$. The resulting finite set $F$ is contained in
$T_{\leq\xi}\subseteq T_{<\gamma}$. Applying
{eq}`eq-cc-printed-truncation-bound` to $x\in X_\gamma$ gives
$P_Fx\in B_\alpha(r)$, proving the closure assertion.
:::

(sec-cc-relative-multiplicative)=
### Relative multiplicative complexity at every stage

The defining conditions give a relative multiplicative upper bound
at each stage. An insertion map from a weighted sequence space
provides the matching lower bound, through the following fact.

:::{prf:lemma}
:label: lem-cc-c0-cube-trace

The set $c_0\cap[-1,1]^{\mathbb N}$ is not
$\boldsymbol\Sigma^0_3$ in the product cube.
:::

:::{prf:proof}

Indeed, if this trace were $\boldsymbol{\Sigma}^0_3$ in the cube,
it would be $\boldsymbol{\Sigma}^0_3$ in $\mathbb R^{\mathbb N}$, since the cube is closed. Taking its countably many positive
integer dilates would make $c_0$ a $\boldsymbol{\Sigma}^0_3$ subgroup of
$\mathbb R^{\mathbb N}$. Since $c_0$ is $\boldsymbol{\Pi}^0_3$ in $\mathbb R^{\mathbb N}$,
{prf:ref}`prop-cc-pi3-local`, applied to the supremum-norm balls
$V_m=c_0\cap[-1/m,1/m]^{\mathbb N}$, would make some $V_m$ a $G_\delta$
subset of $\mathbb R^{\mathbb N}$. But $V_m$ is dense and meager in the compact
cube $[-1/m,1/m]^{\mathbb N}$: it is contained in the union over $k$ of
the closed nowhere dense sets on which $|x_n|\leq1/(2m)$ for all
$n\geq k$. Thus $V_m$ cannot be $G_\delta$ in that cube, a
contradiction.
:::

:::{prf:lemma}
:label: lem-cc-printed-relative-pi3

For every $0<\gamma\leq\alpha$, the complexity class of
$X_\gamma$ in $X_{<\gamma}$ is $\boldsymbol{\Pi}^0_3$.
:::

:::{prf:proof}

First, $X_\gamma\in\boldsymbol{\Pi}^0_3(X_{<\gamma})$ follows
directly from {eq}`eq-cc-printed-full-definition`.
For a countable set $I$, a family $(z_{i,k})$ belongs to
$c_0(I;c(\mathbb N;Z))$ precisely when each row converges and

$$
 \forall m\in\mathbb N\ \exists F\subseteq I\text{ finite}\quad
 \forall i\notin F\ \forall k\in\mathbb N\quad
 \|z_{i,k}\|\leq2^{-m}.
$$

Row convergence is the Cauchy condition, hence is
$\boldsymbol{\Pi}^0_3$ in the product topology. For fixed $m,F$,
the remaining conditions are closed, so the displayed condition
is also $\boldsymbol{\Pi}^0_3$. Likewise $c_0(C_\gamma;Z)$ is
$\boldsymbol{\Pi}^0_3$ in the coordinatewise topology.
The coordinate maps in {eq}`eq-cc-printed-full-definition` are
continuous on $X_{<\gamma}$ by {prf:ref}`lem-cc-printed-banach`.

For the lower bound we give a full insertion construction.
If $u\leq w$, let $p(w,u)$ be the product of the child indices
along the path from $w$ to $u$, with $p(w,w)=1$.
For every fixed $w$ and $R\geq1$,

$$
 \{u\leq w:p(w,u)\leq R\}\text{ is finite}.
$$ (eq-cc-printed-finite-products)

Indeed, induction on $r(w)$ applies: apart from $w$, the set is
a union over the finitely many children $w[k]$ with $k\leq R$
of the corresponding finite sets with bound $R/k$.

Choose a node $v$ of rank $\gamma$. For $t=(t_k)\in c_0(\mathbb N;Z)$,
define leaf coordinates $\Phi_v(t)$ by

$$
 \Phi_v(t)(u)=
 \begin{cases}
  t_k/p(v[k],u),&u\leq v[k]\text{ for some }k,\\
  0,&u\not\leq v.
 \end{cases}.
$$

The same formula gives the values at all proper descendants of
$v$. At each such node the row is constant with that value;
all node values outside the subtree of $v$ that are defined
below rank $\gamma$ are zero. Formula
{eq}`eq-cc-printed-finite-products` and $t_k\to0$ show that the
family of norms of these constant rows is a $c_0$ family.

Fix $\xi<\gamma$. A crossing coordinate whose parent is a
proper descendant of $v$ equals the value at that parent.
Each parent has only finitely many crossing children, so this
family is again $c_0$. The only other possibly nonzero crossing
coordinates have parent $v$; there are finitely many, namely
those with $r(v[k])<\xi$, and their values are $kt_k$.
Consequently $\Phi_v(t)\in X_\xi$ and

$$
 \|\Phi_v(t)\|_\xi\leq
 \max\bigl\{\|t\|_\infty,
          \max_{r(v[k])<\xi}k\|t_k\|\bigr\},
$$

where a maximum over an empty set is zero. This proves that
$\Phi_v:c_0(\mathbb N;Z)\to X_{<\gamma}$ is continuous and linear.
At level $\gamma$, all defining conditions are already satisfied
except convergence of the row at $v$. That row is $(kt_k)_k$.
Thus

$$
 \Phi_v(t)\in X_\gamma
       \quad\Longleftrightarrow\quad (kt_k)_k\text{ converges in }Z.
$$ (eq-cc-printed-insertion)

Choose $z\in Z$ with $\|z\|=1$. The map
$[-1,1]^\mathbb N\to c_0(\mathbb N;Z)$ defined by

$$
 t_{2j}=\frac{a_jz}{2j},\qquad t_{2j-1}=0
$$

is continuous for the product topology on the cube and the norm
topology on $c_0$. By {eq}`eq-cc-printed-insertion`, the preimage
of $X_\gamma$ under its composition with $\Phi_v$ is
$c_0\cap[-1,1]^\mathbb N$. {prf:ref}`lem-cc-c0-cube-trace` shows that this trace
is not $\boldsymbol{\Sigma}^0_3$. Hence
$X_\gamma\notin\boldsymbol{\Sigma}^0_3(X_{<\gamma})$,
which proves the assertion at every stage.
:::

(sec-cc-printed-solecki-repair)=
### The Solecki stages and the multiplicative realisations

The norm-controlled approximations and relative complexity estimates
now identify each Solecki stage. These identities determine the
ranks of the multiplicative models.

:::{prf:theorem}
:label: thm-cc-printed-solecki-stages

For the spaces defined by {eq}`eq-cc-printed-full-definition`,
and every countable ordinal $\beta$ with $1+\beta\leq\alpha$,

$$
 s_\beta^{X_\alpha}(X_0)
   =s_\beta^{X_{<\alpha}}(X_0)
   =X_{<(1+\beta)}.
$$ (eq-cc-printed-solecki-stages)

These are equalities of Fréchet subspaces with their canonical
topologies. If $\alpha=1+\rho$, then $X_\alpha$ and $X_{<\alpha}$
have Solecki ranks $\rho+1$ and $\rho$, respectively, in $X_0$.
:::

:::{prf:proof}

We first show, for $0<\gamma<\alpha$, that

$$
 s_1^{X_\alpha}(X_{<\gamma})
    =s_1^{X_{<\alpha}}(X_{<\gamma})=X_\gamma.
$$ (eq-cc-printed-one-step)

Apply {prf:ref}`lem-cc-characterize-solecki`. Its hypotheses for $N=X_\alpha$ and
$H=X_\gamma\subseteq X_{<\gamma}$ hold by
{prf:ref}`lem-cc-printed-density-balls` and
{prf:ref}`lem-cc-printed-relative-pi3`: $N$ is dense in $H$, $H$ is
$\boldsymbol{\Pi}^0_3$, and the closure in $X_{<\gamma}$ of
every zero neighbourhood of $N$ contains a zero neighbourhood of
$H$, by {eq}`eq-cc-printed-ball-closure`.
For $N=X_{<\alpha}$, density follows from the density of
$X_\alpha$. A zero neighbourhood of $X_{<\alpha}$ pulls back to
a zero neighbourhood of $X_\alpha$, since the inclusion is
continuous. Its closure therefore has the same required property.
This proves {eq}`eq-cc-printed-one-step` for both subspaces.

Now let $N$ be either $X_\alpha$ or $X_{<\alpha}$ and induct on
$\beta$ in {eq}`eq-cc-printed-solecki-stages`.
For $\beta=0$, density gives $s_0^N(X_0)=X_0=X_{<1}$.
If $\beta=\delta+1$ and $1+\beta\leq\alpha$, then
$0<1+\delta<\alpha$, and

$$
 s_{\delta+1}^N(X_0)
  =s_1^N(X_{<(1+\delta)})
  =X_{1+\delta}=X_{<(1+(\delta+1))}
$$

by {eq}`eq-cc-printed-one-step`. At a nonzero limit $\beta$,

$$
 s_\beta^N(X_0)
   =\bigcap_{\delta<\beta}X_{<(1+\delta)}
   =X_{<\beta}=X_{<(1+\beta)}.
$$

The topologies at limits are the projective topologies; at other
stages they agree by uniqueness of the compatible Polish group
topology on a Polish subgroup. This proves the stage identities,
including the endpoint $\beta=\alpha$ when $\alpha$ is infinite.

Write $\alpha=1+\rho$. {prf:ref}`lem-cc-printed-relative-pi3` gives
$X_\alpha\ne X_{<\alpha}$ and
$X_\alpha\in\boldsymbol{\Pi}^0_3(X_{<\alpha})$.
By {prf:ref}`thm-cc-characterize-solecki`, applied in $X_{<\alpha}$, this implies
$s_1^{X_\alpha}(X_{<\alpha})=X_\alpha$. Thus
{eq}`eq-cc-printed-solecki-stages` gives

$$
 s_\rho^{X_\alpha}(X_0)=X_{<\alpha}\ne X_\alpha,
 \qquad s_{\rho+1}^{X_\alpha}(X_0)=X_\alpha.
$$

Its rank is $\rho+1$. The stage $\rho$ for $X_{<\alpha}$ is
itself. For $\beta<\rho$, the inclusion
$X_{<\alpha}\subseteq X_{1+\beta}$ and properness of
$X_{1+\beta}$ in $X_{<(1+\beta)}$ show that the earlier stage
is strictly larger. Hence its rank is $\rho$.
:::

:::{prf:corollary}
:label: cor-cc-printed-multiplicative

Let $\lambda$ be zero or a countable limit ordinal and let
$n<\omega$. For $\alpha=1+\lambda+n$, the complexity class of
$X_\alpha$ in $X_0$ is
$\boldsymbol{\Pi}^0_{1+\lambda+n+2}$, and its Solecki rank is
$\lambda+n+1$. For a positive countable limit $\lambda$, in the
construction with $\alpha=\lambda$, the complexity class of
$X_{<\lambda}$ in $X_0$ is $\boldsymbol{\Pi}^0_\lambda$, and
its Solecki rank is $\lambda$.
:::

:::{prf:proof}

For the first assertion the preceding Solecki subgroup is
$X_{<\alpha}$, by {prf:ref}`thm-cc-printed-solecki-stages` with
$\rho=\lambda+n$. {prf:ref}`lem-cc-printed-relative-pi3` implies
$X_\alpha\notin D(\boldsymbol{\Pi}^0_2)(X_{<\alpha})$,
since $D(\boldsymbol{\Pi}^0_2)\subseteq\boldsymbol{\Sigma}^0_3$.
{prf:ref}`thm-cc-complexity`(2a) now gives the stated
complexity class. At a positive limit, the rank assertion for
$X_{<\lambda}$ follows from the same theorem, and
{prf:ref}`thm-cc-complexity`(1) gives its complexity class.
:::

(sec-cc-banach-limit)=
### The condition on all lower rows

The weighted top row is

$$
 q_\alpha(x)=\bigl(kx(k;\alpha_k)\bigr)_{k\in\mathbb N},
 \qquad x\in X_{<\alpha}.
$$

At a limit stage, the first condition in
{eq}`eq-cc-printed-full-definition` concerns the rows at all nodes of
rank at most $\alpha$, not only the top row. The following example
shows that convergence of the top row does not imply this condition,
and that neither does a uniform bound on the lower norms.

:::{prf:example}
:label: ex-cc-banach-limit

Take $Z=\mathbb R$, $\alpha=\omega$, and $\omega_k=k$ in the notation
of the present tree construction. There is a continuous map

$$
 [-1,1]^{\mathbb N}\longrightarrow X_{<\omega},\qquad a\longmapsto x(a),
$$

such that

$$
 \sup_{j<\omega}\|x(a)\|_{X_j}=\sup_k|a_k|,
 \qquad \boldsymbol{x(a)}(\omega)=0,
 \qquad x(a)\in X_\omega\ \Longleftrightarrow\ a\in c_0.
$$

In particular, for $a=(1,1,\ldots)$, the point $x(a)$ of $X_{<\omega}$
has bounded norms and zero weighted top row, but does not belong to
$X_\omega$.
:::

:::{prf:proof}

Put $M_k=2^k$. Define $u^k$ on the leaf coordinates $I_0^\omega$,
supported only on the branch with top child $(k;k)$.
Its nonzero coordinates are

$$
 u^k(j_1,\ldots,j_{k-1},M_k,k;0,1,\ldots,k)
       =\frac{1}{M_kj_1\cdots j_{k-1}}
       \qquad(j_1,\ldots,j_{k-1}\in\mathbb N).
$$

For $k=1$ the product and the list of $j$'s are empty. All other
leaf coordinates are zero. Below the node $(M_k,k;k-1,k)$,
the weighted rows are constant with the prescribed value of their
parent. At the node $(k;k)$, the weighted row has just one nonzero
entry, equal to $1$ at index $M_k$, and has limit zero.
Every top-child value $u^k(\ell;\ell)$ is therefore zero.

For finite $j$, the crossing coordinates are zero: the only possible
crossing coordinates come from the root of degree $\omega$,
and its child values vanish. The norms of the rows of rank at most $j$
give directly

$$
 \|u^k\|_{X_j}=
 \begin{cases}
  2^{-k},&j<k,\\
   1,&j\geq k.
  \end{cases}.
$$

The required $c_0$ conditions hold within each branch: the product
lengths are bounded by its finite depth, so only finitely many row
coordinates can exceed any fixed positive threshold.

For $a\in[-1,1]^{\mathbb N}$, define $x(a)$ by the disjoint branch sum
$\sum_k a_ku^k$. For every finite $j$ this series converges in
$X_j$: after branch $K\geq j$, its tail norm is at most $2^{-(K+1)}$.
More precisely,

$$
 \|x(a)\|_{X_j}
 =\max\left\{\max_{1\leq k\leq j}|a_k|,
             \sup_{k>j}2^{-k}|a_k|\right\},
$$ (eq-cc-limit-spike-norm)

with the first maximum interpreted as zero for $j=0$.
This also proves continuity from the product cube to every $X_j$,
hence to $X_{<\omega}$, and the asserted uniform norm equality.

The weighted top row is zero. At degree $\omega$, however, the
family of all lower-node rows of $x(a)$ contains the degree-$k$ rows at
$(k;k)$, whose norms are $|a_k|$. Thus its $c_0$ condition forces
$a_k\to0$. Conversely, if $a_k\to0$, the branch contributions
converge in the $X_\omega$ norm: each individual branch satisfies
the defining $c_0$ condition, and the tail norm is
$\sup_{k>K}|a_k|\to0$. Hence $x(a)\in X_\omega$.
:::
