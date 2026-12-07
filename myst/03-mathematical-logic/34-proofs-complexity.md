(sec-proofs-complexity)=
# Proofs: the complexity of Solecki subgroups and of Polish subgroups

This section continues [](#sec-proofs-polish-subgroups). It
reproduces Sections 5 and 6 of the paper {cite}`LupiniPolishSubgroupsArXiv2026`,
in its second arXiv version, with the conventions described there.

(sec-cc-complexity-solecki)=
## Complexity of Solecki subgroups

This section bounds the Borel complexity of the Solecki subgroups and
compares Borel classes computed in a Solecki subgroup with those
computed in the ambient group. Its main result,
{prf:ref}`thm-cc-characterize-solecki`, characterises
$s_\alpha^H(G)$ as the smallest $\boldsymbol\Pi^0_{1+\alpha+1}$
subgroup of $G$ containing $H$. Together with the relativisation
results of {prf:ref}`lem-cc-relativize` and
{prf:ref}`cor-cc-relativize`, it reduces the classification
of [](#sec-cc-complexity-polishable) to a question about
the last two Solecki stages.

Suppose that $G$ is a Polish group, and $H$ is a Polish subgroup of $G$.
For a complexity class $\Gamma $, we define $\Gamma (G)|_{H}$ to be the
collection of sets of the form $A\cap H$ for $A\in \Gamma (G)$. The
following results are essentially established in {cite}`FarahSolecki2006`. In
the statements and proofs, we adopt the Vaught transform notation in
reference to the left translation action $h\cdot x=hx$ of $H$ on
$G$; see Section 3.2 of {cite}`Gao2009`. This is a separate
action from the right translation action used to represent the
left-coset relation $E_H^G$. The subgroup calculations here use
the indicated left action. Every subgroup containing $H$ is
invariant under both actions, so the convention does not change
the subgroup relativisation or canonical approximation statements.

:::{prf:lemma}
:label: lem-cc-unrelativize

Suppose that $G$ is a Polish group, $H$ is a
Polish subgroup of $G$, and $\alpha ,\beta <\omega _{1}$ are ordinals.
Then

$$
\boldsymbol{\Sigma }_{1+\beta }^{0}\left( s_{\alpha }^{H}(G)\right)
\subseteq \boldsymbol{\Sigma }_{1+\alpha +\beta }^{0}(G)|_{s_{\alpha
}^{H}(G)}
$$

and

$$
\boldsymbol{\Pi }_{1+\beta }^{0}\left( s_{\alpha }^{H}(G)\right) \subseteq
\boldsymbol{\Pi }_{1+\alpha +\beta }^{0}(G)|_{s_{\alpha }^{H}(G)}\text{.}
$$

:::

:::{prf:proof}

Put $\rho=\operatorname{rank}_{\mathrm{Sol}}(H,G)$.
For $\alpha\leq\rho$, the proof of
Theorem 3.1 of {cite}`FarahSolecki2006` establishes

$$
\boldsymbol{\Sigma }_{1}^{0}\left( s_{\alpha }^{H}(G)\right)
\subseteq \boldsymbol{\Sigma }_{1+\alpha }^{0}(G)|_{s_{\alpha }^{H}(G)}.
$$

For $\alpha>\rho$, we have $s_\alpha^H(G)=H=s_\rho^H(G)$,
so the same inclusion follows from its case $\rho$ and monotonicity
of the Borel hierarchy. By taking complements, we have that $\boldsymbol{\Pi }_{1}^{0}\left( s_{\alpha
}^{H}(G)\right) \subseteq \boldsymbol{\Pi }_{1+\alpha }^{0}(G)|_{s_{\alpha
}^{H}(G)}$. This is the case $\beta =0$ of the statement above. The rest
follows by induction on $\beta $.
:::

:::{prf:lemma}
:label: lem-cc-relativize

Suppose that $G\ $is a Polish group, $H\ $is a
Polish subgroup of $G$, $\alpha ,\beta <\omega _{1}$, and $U\subseteq H$
is open in $H$. If $A\in \boldsymbol{\Sigma }_{1+\alpha +\beta }^{0}(G)$ and 
$B\in \boldsymbol{\Pi }_{1+\alpha +\beta }^{0}(G)$, then $A^{\Delta U}\cap
s_{\alpha }^{H}(G)\in \boldsymbol{\Sigma }_{1+\beta }^{0}\left( s_{\alpha
}^{H}(G)\right) $, and $B^{\ast U}\cap s_{\alpha }^{H}(G)\in \boldsymbol{\Pi 
}_{1+\beta }^{0}\left( s_{\alpha }^{H}(G)\right) $.
:::

:::{prf:proof}

Put $\rho=\operatorname{rank}_{\mathrm{Sol}}(H,G)$ and first suppose
$\alpha\leq\rho$. When $\beta =0$, the assertion about $A$ is Claim 3.3 in the
proof of Theorem 3.1 of {cite}`FarahSolecki2006`. The assertion about $B$
follows by taking complements. This concludes the proof when $\beta =0$. The
case of an arbitrary $\beta $ is established by induction on $\beta $ using
the properties of the Vaught transform; see Propositions 3.2.5–3.2.6 of {cite}`Gao2009`.
If $\alpha>\rho$, then $s_\alpha^H(G)=H$. For any Borel $A\subseteq G$,
choose open $O\subseteq H$ such that $(A\cap H)\mathbin\triangle O$
is meager in $H$. Left translation gives
$A^{\Delta U}\cap H=U^{-1}O$, which is open in $H$.
The dual transform of $B$ is closed, by complements. These stronger
conclusions prove all the asserted bounds beyond $\rho$.
:::

:::{prf:corollary}
:label: cor-cc-relativize

Suppose that $G\ $is a Polish group, $H$ is a
Polish subgroup of $G$, and $\alpha ,\beta <\omega _{1}$. Let $L$ be a
Borel subgroup of $G$ containing $H$. If $L\in \boldsymbol{\Sigma }
_{1+\alpha +\beta }^{0}(G)$, then $L\cap s_{\alpha }^{H}(G)\in \boldsymbol{
\Sigma }_{1+\beta }^{0}\left( s_{\alpha }^{H}(G)\right) $. If $L\in 
\boldsymbol{\Pi }_{1+\alpha +\beta }^{0}(G)$, then $L\cap s_{\alpha
}^{H}(G)\in \boldsymbol{\Pi }_{1+\beta }^{0}\left( s_{\alpha }^{H}(G)\right) 
$. If $L\in D(\boldsymbol{\Pi }_{1+\alpha +\beta }^{0})\left( G\right) $,
then $L\cap s_{\alpha }^{H}(G)\in D(\boldsymbol{\Pi }_{1+\beta }^{0})\left(
s_{\alpha }^{H}(G)\right) $.
:::

:::{prf:proof}

Observe that $L=L^{\ast H}=L^{\Delta H}$. Thus, the first two assertions
follow immediately from {prf:ref}`lem-cc-relativize`. If $L=A\cap B$ where $A $ is $\boldsymbol{\Sigma }_{1+\alpha+\beta}^{0}$ in $G$ and $B$ is $\boldsymbol{\Pi }_{1+\alpha+\beta}^{0}$ in $G$, then we have that $L\cap
s_{\alpha }^{H}(G)=A^{\Delta H}\cap B^{\ast H}\cap s_{\alpha }^{H}(G)$ where 
$A^{\Delta H}\cap s_{\alpha }^{H}(G)\in \boldsymbol{\Sigma }_{1+\beta
}^{0}\left( s_{\alpha }^{H}(G)\right) $ and $B^{\ast H}\cap s_{\alpha
}^{H}(G)\in \boldsymbol{\Pi }_{1+\beta }^{0}\left( s_{\alpha }^{H}(G)\right) 
$ by {prf:ref}`lem-cc-relativize`. Hence, $L\cap s_{\alpha }^{H}(G)\in D(
\boldsymbol{\Pi }_{1+\beta }^{0})\left( s_{\alpha }^{H}(G)\right) $.
:::

Recall that, by {prf:ref}`prop-cc-fs-reduce`, if $\alpha $ is
either zero or a countable limit ordinal, and $H$ is a $\boldsymbol{\Pi }
_{1+\alpha +1}^{0}$ Polish subgroup of a Polish group, then $H$ is $\boldsymbol{\Pi }_{1+\alpha }^{0}$.

:::{prf:theorem}
:label: thm-cc-characterize-solecki

Suppose that $G$ is a Polish group, $H$
is a Polish subgroup of $G$, and $\alpha <\omega _{1}$. Then
$s_\alpha^H(G)$ is the smallest $\Gamma_\alpha$ subgroup of $G$
containing $H$. Equivalently, it is the smallest
$\boldsymbol\Pi^0_{1+\alpha+1}$ subgroup containing $H$.
:::

:::{prf:proof}

Farah and Solecki prove that $s_\alpha^H(G)$ belongs to
$\boldsymbol\Pi^0_{1+\alpha+1}(G)$
(proof of Theorem 3.1 of {cite}`FarahSolecki2006`) when
$\alpha\leq\rho=\operatorname{rank}_{\mathrm{Sol}}(H,G)$.
For $\alpha>\rho$, the stage equals $H$, and its bound at $\rho$
implies the displayed bound by monotonicity.
Let $L$ be any subgroup in this class containing $H$.
{prf:ref}`cor-cc-relativize`, with $\beta=1$, gives

$$
 L\cap s_\alpha^H(G)\in
 \boldsymbol\Pi^0_2\bigl(s_\alpha^H(G)\bigr).
$$

A $G_\delta$ subgroup of a Polish group is closed: it is comeager
in its closure, Pettis's theorem makes it open there, and an open
subgroup is closed there. Since $L\cap s_\alpha^H(G)$ contains
the dense subgroup $H$, it equals $s_\alpha^H(G)$.
Thus $s_\alpha^H(G)\subseteq L$, proving minimality in the
displayed multiplicative class. If $\alpha$ is zero or limit,
{prf:ref}`prop-cc-fs-reduce` also gives
$s_\alpha^H(G)\in\boldsymbol\Pi^0_{1+\alpha}(G)=\Gamma_\alpha(G)$;
for successors the assigned class is already
$\boldsymbol\Pi^0_{1+\alpha+1}$. This proves the equivalent
$\Gamma_\alpha$ minimality formulation.
:::

In particular, the stages are monotone in the generating subgroup:
if $N\subseteq N'$ are Polish subgroups of $G$, then
$s_\xi^N(G)\subseteq s_\xi^{N'}(G)$ for every $\xi<\omega_1$.
Indeed, the latter is a $\boldsymbol\Pi^0_{1+\xi+1}$ subgroup
containing $N$, so the preceding minimality theorem applies.
The inclusion of the canonically topologised stages is continuous
by automatic continuity.

:::{prf:lemma}
:label: lem-cc-unrelativize-subgroup

Suppose that $G$ is a Polish group, $H$
is a Polish subgroup of $G$, and $\alpha <\omega _{1}$. Let $L$ be a
subgroup of $s_{\alpha }^{H}(G)$.

1. If $L\in \boldsymbol{\Pi }_{3}^{0}\left( s_{\alpha }^{H}(G)\right) $,
   then $L\in \boldsymbol{\Pi }_{1+\alpha +2}^{0}(G)$.
2. If $L\in D(\boldsymbol{\Pi }_{2}^{0})(s_{\alpha }^{H}(G))$, then 
   
   $L\in
   D(\boldsymbol{\Pi }_{1+\alpha +1}^{0})(G)$
   
   .
3. If $L\in \boldsymbol{\Sigma }_{2}^{0}\left( s_{\alpha }^{H}(G)\right) $
   and $\alpha $ is either zero or limit, then 
   
   $L\in \boldsymbol{\Sigma }
   _{1+\alpha +1}^{0}(G)$
   
   .

:::

:::{prf:proof}

By {prf:ref}`lem-cc-unrelativize` we have that

$$
\boldsymbol{\Pi }_{3}^{0}\left( s_{\alpha }^{H}(G)\right) \subseteq
\boldsymbol{\Pi }_{1+\alpha +2}^{0}(G)|_{s_{\alpha }^{H}(G)}
$$

and

$$
D(\boldsymbol{\Pi }_{2}^{0})\left( s_{\alpha }^{H}(G)\right) \subseteq
D\left( \boldsymbol{\Pi }_{1+\alpha +1}^{0}\right) (G)|_{s_{\alpha }^{H}(G)}
\text{.}
$$

Furthermore, $s_{\alpha }^{H}(G)\in \boldsymbol{\Pi }_{1+\alpha +1}^{0}(G)$
by {prf:ref}`thm-cc-characterize-solecki`. Therefore, we have that

$$
\boldsymbol{\Pi }_{3}^{0}\left( s_{\alpha }^{H}(G)\right) \subseteq
\boldsymbol{\Pi }_{1+\alpha +2}^{0}(G)|_{s_{\alpha }^{H}(G)}\subseteq
\boldsymbol{\Pi }_{1+\alpha +2}^{0}(G)
$$

and

$$
D(\boldsymbol{\Pi }_{2}^{0})\left( s_{\alpha }^{H}(G)\right) \subseteq
D\left( \boldsymbol{\Pi }_{1+\alpha +1}^{0}\right) (G)|_{s_{\alpha
}^{H}(G)}\subseteq D\left( \boldsymbol{\Pi }_{1+\alpha +1}^{0}\right) (G)
\text{.}
$$

This concludes the proof of (1) and (2).

When $\alpha $ is either zero or limit, we have by {prf:ref}`thm-cc-characterize-solecki` and {prf:ref}`prop-cc-fs-reduce`
that $s_{\alpha }^{H}(G)\in \boldsymbol{\Pi }_{1+\alpha }^{0}(G)\subseteq 
\boldsymbol{\Sigma }_{1+\alpha +1}^{0}(G)$. Therefore, in this case we have
that

$$
\boldsymbol{\Sigma }_{2}^{0}\left( s_{\alpha }^{H}(G)\right) \subseteq
\boldsymbol{\Sigma }_{1+\alpha +1}^{0}(G)|_{s_{\alpha }^{H}(G)}\subseteq
\boldsymbol{\Sigma }_{1+\alpha +1}^{0}(G)\text{.}
$$

This concludes the proof of (3).
:::

:::{prf:lemma}
:label: lem-cc-product

Suppose that, for every $k\in \omega $, $G_{k}$ is a
Polish group and $H_{k}$ is a subgroup of $G_{k}$. Define $G=\prod_{k\in
\omega }G_{k}$ and $H=\prod_{k\in \omega }H_{k}$. Assume that, for every $k\in \omega $, $H_{k}$ is $\boldsymbol{\Pi }_{\alpha }^{0}$ in $G_{k}$, and
for every $\beta <\alpha $ there exist infinitely many $k\in \omega $ such
that $H_{k}$ is not $\boldsymbol{\Pi }_{\beta }^{0}$ in $G_{k}$. Assume $\alpha\geq2$. Then $\boldsymbol{\Pi }_{\alpha }^{0}$ is the complexity class of $H$ in $G$.
:::

:::{prf:proof}

We first explain the zero-dimensional parametrisation used to apply
Theorem 22.10 of {cite}`Kechris1995`. Every nonempty Polish
space $X$ is the continuous open image of $\omega^\omega$.
One constructs such a map by choosing a tree of nonempty open sets
$U_s$ whose children cover $U_s$, whose child closures lie in $U_s$,
and whose diameters tend to zero in a compatible complete metric.
The branch map $\pi$ then satisfies $\pi([s])=U_s$.
For this map, a saturated inverse image preserves exact membership
in each Borel class. Here are the relevant category bounds.
For $B\subseteq\omega^\omega$ and open $U$, let $B^{\Delta U}$
be the set of $x$ for which $B\cap U\cap\pi^{-1}(x)$ is
nonmeager in $U\cap\pi^{-1}(x)$, and define $B^{*U}$ by
comeagerness. Empty fibres give false and true, respectively.
For open $B$, $B^{\Delta U}=\pi(B\cap U)$ is open.
Complements exchange the two transforms. If $B=\bigcup_n B_n$,
with each $B_n$ in a lower multiplicative class, then

$$
 B^{\Delta U}=\bigcup_{n,V\subseteq U}
     \bigl(\pi(V)\cap B_n^{*V}\bigr),
$$

where $V$ runs through a countable open basis. Each fibre is closed
in $\omega^\omega$ and hence Polish, so the category argument
applies. Intersecting an open set with a closed set is
$\boldsymbol\Sigma^0_2$; intersecting an open set with a
$\boldsymbol\Pi^0_\beta$ set stays
$\boldsymbol\Pi^0_\beta$ when $\beta\geq2$.
These bounds justify the induction at level $2$ as well as at
the higher successor and limit levels. Induction gives preservation of additive classes by
$\Delta$ and multiplicative classes by $*$.
For $B=\pi^{-1}(A)$ both transforms with $U=\omega^\omega$
equal $A$. Thus $A$ and $\pi^{-1}(A)$ belong to exactly the same
additive and multiplicative Borel classes.

Consequently, if a Borel subset $A$ of an arbitrary Polish space
is not $\boldsymbol\Pi^0_\beta$, apply the zero-dimensional
completeness theorem to $\pi^{-1}(A)$ and compose with $\pi$:
every $\boldsymbol\Sigma^0_\beta$ subset of a zero-dimensional
Polish space continuously reduces to $A$.

Clearly $H=\prod_kH_k$ belongs to $\boldsymbol\Pi^0_\alpha$.
Let $B\in\boldsymbol\Pi^0_\alpha(Z)$, where $Z$ is
zero-dimensional Polish, and write $B=\bigcap_j B_j$, with
$B_j\in\boldsymbol\Sigma^0_{\beta_j}(Z)$ and $\beta_j<\alpha$.
Choose distinct indices $k_j$ with
$H_{k_j}\notin\boldsymbol\Pi^0_{\beta_j}(G_{k_j})$.
The preceding paragraph supplies continuous reductions
$f_j:Z\to G_{k_j}$ of $B_j$ to $H_{k_j}$.
Use these as the coordinates of a map $Z\to G$ and use the
identity elements in all other coordinates. Its inverse image of
$H$ is exactly $B$. Hence $H$ is
$\boldsymbol\Pi^0_\alpha$-hard and is not
$\boldsymbol\Sigma^0_\alpha$.
:::

:::{prf:lemma}
:label: lem-cc-product2

Suppose that, for every $k\in \omega $, $G_{k}$ is a
Polish group, $H_{k}$ is a Polish subgroup of $G_{k}$, and $0<\alpha
<\omega _{1}$. Define $G=\prod_{k\in \omega }G_{k}$ and $H=\prod_{k\in
\omega }H_{k}$. If $H_{k}$ has Solecki rank $\alpha $ in $G_{k}$ for every $k\in \omega $, then $\boldsymbol{\Pi }_{1+\alpha +1}^{0}$ is the complexity
class of $H$ in $G$ if $\alpha $ is a successor ordinal, and $\boldsymbol{
\Pi }_{1+\alpha }^{0}$ is the complexity class of $H$ in $G$ if $\alpha $ is
a nonzero limit ordinal.
:::

:::{prf:proof}

Define $\lambda =1+\alpha +1$ if $\alpha $ is a successor ordinal, and $\lambda =1+\alpha $ if $\alpha $ is a nonzero limit ordinal. By
{prf:ref}`thm-cc-characterize-solecki` and, in the limit case,
{prf:ref}`prop-cc-fs-reduce`, for every $k\in \omega $, $H_{k}$
is $\boldsymbol{\Pi }_{\lambda }^{0}$ but not $\boldsymbol{\Pi }_{\beta
}^{0} $ for $\beta <\lambda $ in $G_{k}$. Therefore, by {prf:ref}`lem-cc-product`, $\boldsymbol{\Pi }_{\lambda }^{0}$ is the complexity of $H$
in $G$.
:::

:::{prf:remark}
:label: rem-cc-rank-zero-products

If all factors have rank zero, the product is closed. It is nonopen
exactly when some factor is nonopen or infinitely many factors are
proper. In that case its complexity class is $\boldsymbol\Pi^0_1$;
otherwise it is clopen.
:::

(sec-cc-complexity-polishable)=
## Complexity of Polish subgroups

The canonical approximation reduces the classification to a local
question at the last successor step. We first characterise, by
countable translates, when a Polish subgroup is $D(\boldsymbol\Pi^0_2)$
({prf:ref}`prop-cc-local`), and show that a Polish subgroup that
is both $\boldsymbol\Sigma^0_3$ and $\boldsymbol\Pi^0_3$ is
$D(\boldsymbol\Pi^0_2)$ ({prf:ref}`prop-cc-pi3-local`). The
distinction between $\boldsymbol\Sigma^0_3$ and
$\boldsymbol\Delta^0_3$ matters: a $\boldsymbol\Sigma^0_3$ Polish
subgroup need not be $\boldsymbol\Pi^0_3$. After a collapse for
non-Archimedean subgroups ({prf:ref}`prop-cc-hkl2`), the
classification theorem ({prf:ref}`thm-cc-complexity`) reads off
the complexity class from the position of $H$ in the last two Solecki
stages.

### A local characterisation by countable translates

The following criterion isolates the exact local condition for the
condition $H\in D(\boldsymbol\Pi^0_2)(G)$. Neighbourhoods and density below are specified in $H$,
and closures are taken in $G$. The auxiliary sets $K_n$ and $P_n$
are endowed with the subspace topologies inherited from $G$.

:::{prf:proposition}
:label: prop-cc-local

Let $H$ be a Polish subgroup of a Polish group $G$. Fix a countable
identity neighbourhood basis $(V_n)_{n\in\mathbb N}$ in $H$ and a countable
set $D$ dense in $H$. Set

$$
 K_n=\overline{V_n}^{\,G},\qquad
 P_n=\bigcup_{d\in D}dK_n.
$$

Each $P_n$ is a $\boldsymbol{\Sigma}^0_2$ set containing $H$. The following are
equivalent:

1. $H\in D(\boldsymbol{\Pi}^0_2)(G)$;
2. for some $n$, $H\cap K_n$ is $G_\delta$ in $K_n$;
3. for some $n$, $H$ is $G_\delta$ in $P_n$.

:::

:::{prf:proof}

For $h\in H$, density supplies
$d\in D\cap h(\operatorname{int}_H V_n)^{-1}$, so $h\in dV_n$.
Thus $H\subseteq P_n$, and $P_n$ is $\boldsymbol{\Sigma}^0_2$ because $K_n$ is closed.

Suppose (1) holds. Write

$$
 H=\bigl(\bigcup_jF_j\bigr)\cap U,
$$

where each $F_j$ is closed in $G$ and $U$ is $G_\delta$ in $G$.
The sets $F_j\cap H$ are closed in $H$ and cover $H$. Baire category gives $j$, $h_0\in H$, and $n$ with
$h_0V_n\subseteq F_j$. Taking closures in $G$ yields

$$
 K_n\subseteq h_0^{-1}F_j,\qquad
 H\cap K_n=K_n\cap h_0^{-1}U.
$$

This proves (2).

Suppose (2) holds and choose a $G_\delta$ subset $U$ of $G$ such that
$H\cap K_n=K_n\cap U$. Put

$$
 Q_n=\bigcap_{d\in D}\bigl((G\setminus dK_n)\cup dU\bigr).
$$ (eq-cc-local-factor)

The set $Q_n$ is $G_\delta$. If $h\in H$ and $h\in dK_n$, then
$d^{-1}h\in H\cap K_n\subseteq U$, so $h\in Q_n$.
Conversely, if $x\in P_n\cap Q_n$, choose $d\in D$ with $x\in dK_n$.
Then $x\in dU$ by {eq}`eq-cc-local-factor`, and consequently
$d^{-1}x\in K_n\cap U\subseteq H$. Hence

$$
 H=P_n\cap Q_n.
$$ (eq-cc-local-decomposition)

This proves (3). Finally, (3) implies (1) since $P_n$ is $\boldsymbol{\Sigma}^0_2$.
:::

### The local criterion for $\boldsymbol{\Pi}^0_3$ subgroups

For a $\boldsymbol{\Pi}^0_3$ Polish subgroup, a regular neighbourhood
basis converts an additive bound into a local $G_\delta$ condition.
This gives the ambiguous-class implication used in the classification.
The additive bound enters through the following regularisation.

:::{prf:lemma}
:label: lem-cc-sigma3-gdelta

Let $H$ be a Polish subgroup of a Polish group $G$ such that
$H\in\boldsymbol\Sigma^0_3(G)$. Then there is a $G_\delta$ subset $A$
of $G$ such that $A\subseteq H$ and $A$ contains an identity
neighbourhood of $H$.
:::

:::{prf:proof}

Write $H=\bigcup_jB_j$, with each $B_j$ a $G_\delta$ subset of $G$, and
fix a countable basis $\mathcal U$ of nonempty open subsets of $H$.
For $j\in\mathbb N$ and $U\in\mathcal U$ put

$$
 A_{j,U}=\{x\in G:\{h\in U:xh^{-1}\in B_j\}
                  \text{ is comeager in }U\}.
$$

These are the Vaught transforms $B_j^{\ast U}$ for the action
$h\cdot x=xh^{-1}$ of $H$ on $G$. If $x\in A_{j,U}$, then
$xh^{-1}\in B_j\subseteq H$ for some $h\in U$, so $x\in H$.
Conversely, if $x\in H$, the Borel sets
$\{h\in H:xh^{-1}\in B_j\}$, $j\in\mathbb N$, cover $H$; one of them is
nonmeager in $H$, and hence comeager in some $U\in\mathcal U$.
Therefore $H=\bigcup_{j,U}A_{j,U}$.

Each $A_{j,U}$ is $G_\delta$ in $G$. Indeed, write
$B_j=\bigcap_rO_{j,r}$ with $O_{j,r}$ open in $G$. Since the inclusion
of $H$ into $G$ is continuous, the sets
$\{h\in U:xh^{-1}\in O_{j,r}\}$ are open in $U$, and their
intersection over $r$ is comeager in $U$ exactly when each of them is
dense in $U$. Thus $x\in A_{j,U}$ if and only if, for every $r$ and
every $W\in\mathcal U$ with $W\subseteq U$, there is $h\in W$ with
$xh^{-1}\in O_{j,r}$; each of these conditions defines the open set
$\bigcup_{h\in W}O_{j,r}h$.

Each $A_{j,U}$ is also closed in $H$. For $x\in H$, the map
$h\mapsto xh^{-1}$ is a homeomorphism of $H$ onto itself, and $B_j$ is
$G_\delta$ in $H$. Hence $x\in A_{j,U}$ if and only if $B_j$ is
comeager in the open subset $xU^{-1}$ of $H$, that is, if and only if
$xU^{-1}\subseteq\overline{B_j}^{\,H}$. This condition defines a
closed subset of $H$.

By the Baire category theorem in $H$, some $A_{j,U}$ has nonempty
interior in $H$. If $y$ belongs to this interior, then
$A=y^{-1}A_{j,U}$ is a $G_\delta$ subset of $G$ contained in $H$ that
contains an identity neighbourhood of $H$.
:::

:::{prf:proposition}
:label: prop-cc-pi3-local

Let $H\in\boldsymbol{\Pi}^0_3(G)$ be a Polish subgroup. There is a countable
identity neighbourhood basis $(V_n)$ in $H$ satisfying

$$
 V_n=\overline{V_n}^{\,G}\cap H.
$$ (eq-cc-regular-neighborhood)

For any such basis, the following conditions are equivalent:

1. $H\in\boldsymbol{\Sigma}^0_3(G)$;
2. $H\in D(\boldsymbol{\Pi}^0_2)(G)$;
3. $V_n\in\boldsymbol{\Pi}^0_2(G)$ for some $n$.

In particular, if a Polish subgroup $H$ of a Polish group $G$
is both $\boldsymbol{\Sigma}^0_3$ and $\boldsymbol{\Pi}^0_3$ in $G$, then
$H\in D(\boldsymbol{\Pi}^0_2)(G)$: there exist a $\boldsymbol{\Sigma}^0_2$
subset $A$ of $G$ and a $\boldsymbol{\Pi}^0_2$ subset $B$ of $G$ such
that $H=A\cap B$.
:::

The multiplicative hypothesis cannot be omitted: a
$\boldsymbol\Sigma^0_3$ Polish subgroup need not be
$D(\boldsymbol\Pi^0_2)$ ({prf:ref}`cor-cc-additive-counterexample`).
For ranges of injective operators between separable Fréchet spaces,
the $\boldsymbol\Delta^0_3$ implication is the case $\alpha=1$ of
Theorem 1.3 of {cite}`BDP2000`. The present proposition applies without a
linear structure. Its regular neighbourhood basis also follows from
Lemma 4.5 and the proof of Proposition 4.6 of {cite}`Tsankov2006`.

:::{prf:proof}

Since $H$ is a Polish $\boldsymbol{\Pi}^0_3$ subgroup,
{prf:ref}`thm-cc-characterize-solecki` gives $H=s_1^H(G)$. Solecki's description of the first
Solecki subgroup, recalled in [](#sec-cc-solecki) for an arbitrary
Polish subgroup, then shows that, for a basis $(W_n)$ of open
identity neighbourhoods in $H$, the sets
$V_n=\overline{W_n}^{\,G}\cap H$ form an identity neighbourhood basis
in $H$. Since
$W_n\subseteq V_n\subseteq\overline{W_n}^{\,G}$, their closures in $G$
agree, proving {eq}`eq-cc-regular-neighborhood`.

{prf:ref}`prop-cc-local` and {eq}`eq-cc-regular-neighborhood`
give the equivalence of conditions (2) and (3) in the proposition: a
relative $G_\delta$ subset of the
closed set $\overline{V_n}^{\,G}$ is $G_\delta$ in $G$.
The implication (2)$\Longrightarrow$(1) is immediate.

Conversely, suppose that (1) holds. {prf:ref}`lem-cc-sigma3-gdelta`
supplies a $G_\delta$ subset $A$ of $G$ contained in $H$ and
containing an identity neighbourhood of $H$. Choose $n$ with
$V_n\subseteq A$. Then

$$
 V_n=\overline{V_n}^{\,G}\cap H
     =\overline{V_n}^{\,G}\cap A\in\boldsymbol{\Pi}^0_2(G).
$$

This proves (3) and the claimed $\boldsymbol\Delta^0_3$ implication.
:::

:::{prf:lemma}
:label: lem-cc-limit-complexity

If $\lambda>0$ is a countable limit ordinal and a Polish subgroup
$H\leq G$ belongs to $\boldsymbol\Sigma^0_\lambda(G)$, then
$H\in\boldsymbol\Pi^0_\mu(G)$ for some $\mu<\lambda$.
:::

:::{prf:proof}

Suppose $\lambda>0$ is a countable limit ordinal and
$H\in\boldsymbol{\Sigma}^0_\lambda(G)$. Write

$$
 H=\bigcup_k F_k,\qquad F_k\in\boldsymbol{\Sigma}^0_{\mu_k}(G),\quad
 1\leq\mu_k<\lambda.
$$

This follows from the definition of the limit class, increasing each
lower rank by one if necessary. Baire category in $H$ gives an
$F_k$ that is nonmeager in $H$. For the action
$h\cdot x=xh^{-1}$, one has $H=F_k^{\Delta H}$: at $x\in H$
the section is $F_k^{-1}x$, and off $H$ it is empty. The Vaught-transform bound (Theorem 3.2.7, p. 78 of {cite}`Gao2009`) gives
$H\in\boldsymbol{\Sigma}^0_{\mu_k}(G)\subseteq\boldsymbol{\Pi}^0_{\mu_k+1}(G)$, with
$\mu_k+1<\lambda$.
:::

:::{prf:lemma}
:label: lem-cc-delta-complexity2

Let $H$ be a Polish subgroup of a Polish
group $G$, let $\lambda<\omega_1$ be zero or a limit ordinal, and let
$1\leq n<\omega$. If $H\in\boldsymbol\Delta^0_{1+\lambda+n+1}(G)$, then
$H\in D(\boldsymbol\Pi^0_2)(s_{\lambda+n-1}^H(G))$, and consequently
$H\in D(\boldsymbol\Pi^0_{1+\lambda+n})(G)$.
:::

For ranges of injective operators between separable Fréchet spaces,
{prf:ref}`lem-cc-delta-complexity2` is contained in
Theorem 1.3 of {cite}`BDP2000`.

:::{prf:proof}

Fix a countable open basis $\left\{ V_{j}:j\in \omega \right\} $ for $H$.
Since $H\in\boldsymbol\Pi^0_{1+\lambda+n+1}(G)$,
{prf:ref}`thm-cc-characterize-solecki` gives

$$
H=s_{\lambda +n}^{H}(G)=s_{1}^{H}\left( s_{\lambda +n-1}^{H}(G)\right) \in
\boldsymbol{\Pi }_{3}^{0}\left( s_{\lambda +n-1}^{H}(G)\right) \text{.}
$$

Furthermore, we can write $H=\bigcup_{k\in \omega }F_{k}$ where $F_{k}$ is $\boldsymbol{\Pi }_{1+\lambda +n}^{0}$ in $G$ for every $k\in \omega $. Thus,
we have that $H=\bigcup_{k,\ell \in \omega }F_{k}^{\ast V_{\ell }}$, where $F_{k}^{\ast V_{\ell }}\in \boldsymbol{\Pi }_{2}^{0}\left( s_{\lambda
+n-1}^{H}(G)\right) $ by {prf:ref}`lem-cc-relativize`. Thus, we have that $H\in \boldsymbol{\Sigma }_{3}^{0}\left( s_{\lambda +n-1}^{H}(G)\right) $.
Hence, by {prf:ref}`prop-cc-pi3-local` we have that $H\in D(
\boldsymbol{\Pi }_{2}^{0})\left( s_{\lambda +n-1}^{H}(G)\right) $.
Furthermore, $D(\boldsymbol{\Pi }_{2}^{0})\left( s_{\lambda
+n-1}^{H}(G)\right) $ is contained in $D(\boldsymbol{\Pi }_{1+\lambda
+n}^{0})(G)$ by {prf:ref}`lem-cc-unrelativize-subgroup`, concluding the
proof.
:::

(sec-cc-nonarch-base)=
### The non-Archimedean base case

The following collapse uses the non-Archimedean topology on $H$ itself.

:::{prf:proposition} Hjorth–Kechris–Louveau
:label: prop-cc-hkl2

Suppose that $G$ is a Polish group, and $H$ is a
 *non-Archimedean* Polish subgroup of $G$. Suppose that $\lambda
<\omega _{1}$ is either zero or limit. If $H$ is $\boldsymbol{\Sigma }
_{1+\lambda +2}^{0}$, then $H$ is $\boldsymbol{\Sigma }_{1+\lambda +1}^{0}$.
:::

For orbit relations of Polish spaces of closed subgroups of
$S_\infty$, the corresponding collapse of potential classes is
Theorem 4.1(ii),(iii) of {cite}`HKL1998`.

:::{prf:proof}

We first treat the case $\lambda=0$. Suppose that $G$ is a Polish
group and $H\leq G$ is a non-Archimedean Polish subgroup with
$H\in\boldsymbol{\Sigma}^0_3(G)$. {prf:ref}`lem-cc-sigma3-gdelta` gives
$F\in\boldsymbol{\Pi}^0_2(G)$, with $F\subseteq H$, containing an
identity neighbourhood in $H$. Put $S=s_1^H(G)$.
Then $H=s_1^H(S)$ by {prf:ref}`thm-cc-characterize-solecki`. {prf:ref}`lem-cc-non-archimedean-solecki` supplies an open subgroup
$V\leq H$ such that

$$
 U=\overline V^{\,S}\cap H\subseteq F.
$$

The set $U$ is an open subgroup of $H$. By {prf:ref}`lem-cc-unrelativize` there is
$B\in\boldsymbol{\Pi}^0_2(G)$ such that $\overline V^{\,S}=B\cap S$.
Since $U\subseteq F\subseteq H$, it follows that $U=B\cap F$.
Thus $U$ is a $G_\delta$ subgroup of $G$ and is comeager in its
closure. Pettis's theorem makes it open in its closure; an open
subgroup is closed there, and density then forces $U$ to equal its
closure.
Its countably many cosets in $H$ show that $H\in\boldsymbol{\Sigma}^0_2(G)$.

Now let $\lambda$ be arbitrary, and put $T=s_\lambda^H(G)$. Since
$H\in\boldsymbol\Sigma^0_{1+\lambda+2}(G)$,
{prf:ref}`cor-cc-relativize` gives
$H\in\boldsymbol\Sigma^0_3(T)$. The subgroup $H$ is a non-Archimedean
Polish subgroup of the Polish group $T$, so the case already proved
gives $H\in\boldsymbol\Sigma^0_2(T)$, and
{prf:ref}`lem-cc-unrelativize-subgroup`(3) gives
$H\in\boldsymbol\Sigma^0_{1+\lambda+1}(G)$.
:::

:::{prf:theorem}
:label: thm-cc-complexity

Let $H$ be a nonopen Polish subgroup of a Polish group $G$, with
Solecki rank $\alpha=\lambda+n$, where $\lambda$ is zero or a countable
limit ordinal and $n<\omega$.

1. If $n=0$, then $\ell_{\boldsymbol\Delta}(G/H)=\lambda$.
2. If $n\geq1$, put $\delta=\lambda+n-1$ and $S=s_\delta^H(G)$.
   
   
   1. If $H\notin D(\boldsymbol\Pi^0_2)(S)$, then
      $\ell_{\boldsymbol\Delta}(G/H)=\alpha$.
   2. If $H\in D(\boldsymbol\Pi^0_2)(S)\setminus\boldsymbol\Sigma^0_2(S)$,
      then
      
      
      $$
    \ell_{\boldsymbol\Delta}(G/H)=
    \begin{cases}
      \lambda+\tfrac12+\varepsilon,&n=1,\\
      \delta+\tfrac12,&n\geq2.
    \end{cases}
   $$
      
      
   3. If $n=1$ and $H\in\boldsymbol\Sigma^0_2(S)$, then
      $\ell_{\boldsymbol\Delta}(G/H)=\lambda+1/2$.
   4. If $n\geq2$ and $H\in\boldsymbol\Sigma^0_2(S)$, put
      $T=s_{\lambda+n-2}^H(G)$. Then
      
      
      $$
    \ell_{\boldsymbol\Delta}(G/H)=
    \begin{cases}
     \delta+\tfrac12-\varepsilon,
                   &H\in\boldsymbol\Sigma^0_3(T),\\
     \delta+\tfrac12,&H\notin\boldsymbol\Sigma^0_3(T).
    \end{cases}
   $$
      
      
   
   

The ordinary nonselfdual complexity classes are those in
[the table of fractional indices](#tab-fractional-classes) at the displayed indices.
For non-Archimedean $H$, case (2b) and the lower fractional alternative in (2d) are excluded.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-complexity`.* We prove the corresponding exact pointclass statements in
[the table of fractional indices](#tab-fractional-classes); at a successor rank put
$\beta=1+\lambda+n$. Their indices are precisely those in the theorem.
Item (1) follows from {prf:ref}`thm-cc-characterize-solecki`, {prf:ref}`prop-cc-fs-reduce`, and
{prf:ref}`lem-cc-limit-complexity`. {prf:ref}`thm-cc-characterize-solecki` gives
$H=s_\lambda^H(G)\in\boldsymbol{\Pi}^0_{1+\lambda+1}(G)$, and
{prf:ref}`prop-cc-fs-reduce` lowers this to $\boldsymbol{\Pi}^0_{1+\lambda}(G)$.
For the lower bound, $H$ is nonopen when $\lambda=0$; and when
$\lambda$ is a limit, $H\in\boldsymbol{\Sigma}^0_\lambda(G)$ would give
$H\in\boldsymbol{\Pi}^0_\mu(G)$ for some $\mu<\lambda$ by {prf:ref}`lem-cc-limit-complexity`,
hence Solecki rank below $\lambda$ by {prf:ref}`thm-cc-characterize-solecki`.
At a successor rank $H\in\boldsymbol{\Pi}^0_3(S)$; {prf:ref}`lem-cc-unrelativize-subgroup` supplies all the
displayed upper bounds.

For (2a), suppose that $H$ also belonged to
$\boldsymbol{\Sigma}^0_{\beta+1}(G)$. Since
$H=s_{\lambda+n}^H(G)\in\boldsymbol\Pi^0_{\beta+1}(G)$, this would give
$H\in\boldsymbol\Delta^0_{\beta+1}(G)$, and
{prf:ref}`lem-cc-delta-complexity2` would give
$H\in D(\boldsymbol{\Pi}^0_2)(S)$, a contradiction.

For (2b), exact rank excludes $\boldsymbol{\Pi}^0_\beta(G)$ by {prf:ref}`thm-cc-characterize-solecki`.
If $H$ belonged to $\boldsymbol{\Sigma}^0_\beta(G)$, {prf:ref}`cor-cc-relativize`, applied at
stage $\lambda+n-1$, would imply $H\in\boldsymbol{\Sigma}^0_2(S)$, a contradiction.
If $H$ belonged to the dual of $D(\boldsymbol{\Pi}^0_\beta)$, {prf:ref}`lem-cc-difference` would
force membership in $\boldsymbol{\Pi}^0_\beta$ or $\boldsymbol{\Sigma}^0_\beta$.
Both are excluded, proving that the complexity class of $H$ in $G$
is $D(\boldsymbol{\Pi}^0_\beta)$.
This argument works for every $n\geq1$.

In (2c), the additive upper bound from {prf:ref}`lem-cc-unrelativize-subgroup`(3) and the rank
exclusion of the multiplicative class prove the claim.
For (2d), the difference upper bound and the same rank argument apply.
We claim that

$$
 H\in\boldsymbol{\Sigma}^0_\beta(G)
 \quad\Longleftrightarrow\quad
 H\in\boldsymbol{\Sigma}^0_3(T).
$$

The forward implication is {prf:ref}`cor-cc-relativize`, since
$1+(\lambda+n-2)+2=\beta$. Conversely,
{prf:ref}`lem-cc-unrelativize` writes $H=A\cap T$ for some
$A\in\boldsymbol{\Sigma}^0_\beta(G)$. By
{prf:ref}`thm-cc-characterize-solecki`,
$T\in\boldsymbol{\Pi}^0_{\beta-1}(G)\subseteq
\boldsymbol{\Sigma}^0_\beta(G)$, so $H$ is
$\boldsymbol{\Sigma}^0_\beta$ in $G$.
The rank excludes $\boldsymbol{\Pi}^0_\beta(G)$.
If the additive condition fails, {prf:ref}`lem-cc-difference`
excludes the dual difference class, giving the asserted exact
difference class.

For non-Archimedean $H$, {prf:ref}`prop-cc-hkl2`, applied
inside $S$, excludes (2b), since $D(\boldsymbol{\Pi}^0_2)\subseteq\boldsymbol{\Sigma}^0_3$.
In (2d), if $H\in\boldsymbol{\Sigma}^0_\beta(G)$, put
$T=s_{\lambda+n-2}^H(G)$. {prf:ref}`cor-cc-relativize` gives $H\in\boldsymbol{\Sigma}^0_3(T)$.
The same base case gives
$H\in\boldsymbol{\Sigma}^0_2(T)\subseteq\boldsymbol{\Pi}^0_3(T)$, whence

$$
 H=s_1^H(T)=s_{\lambda+n-1}^H(G).
$$

This contradicts the exact rank $\lambda+n$.
:::

In particular, the Solecki rank is recovered by rounding the Borel
index up to an ordinal:

$$
 \operatorname{rank}_{\mathrm{Sol}}(H,G)
   =\min\{\alpha<\omega_1:
                 \ell_{\boldsymbol\Delta}(G/H)\leq\alpha\}.
$$

For open subgroups both sides are zero, so this identity holds
without the nonopenness assumption.

Suppose that $n\geq2$, and put $\beta=1+\lambda+n$. The hypothesis
$H\in\boldsymbol\Sigma^0_2(S)$ in case (2d) is implied by the condition $H\in\boldsymbol\Sigma^0_3(T)$
that decides it. Indeed, the proof of (2d) shows that
$H\in\boldsymbol\Sigma^0_3(T)$ implies
$H\in\boldsymbol\Sigma^0_\beta(G)$, and
{prf:ref}`cor-cc-relativize`, applied at stage $\lambda+n-1$,
then gives $H\in\boldsymbol\Sigma^0_2(S)$. Thus the
complexity class of $H$ is $\boldsymbol\Sigma^0_\beta$ if
$H\in\boldsymbol\Sigma^0_3(T)$; otherwise it is
$D(\boldsymbol\Pi^0_\beta)$ if $H\in D(\boldsymbol\Pi^0_2)(S)$, and
$\boldsymbol\Pi^0_{\beta+1}$ if not. Case (2b) and the nonadditive
alternative in case (2d) both give $\delta+1/2$: the Borel index does
not distinguish these different terminal relative classes.

{prf:ref}`thm-cc-additive-ranges` realises the lower fractional alternative in case (2d) at every permitted index. The relative
$\boldsymbol\Sigma^0_2$ condition alone therefore does not choose
between the two alternatives in that case. The general and
non-Archimedean classification lists of the Introduction follow from
the theorem; their realisation assertions are proved in the later
construction sections.

:::{prf:remark} Earlier formulations
:label: rem-cc-earlier-formulations

Several statements of the author's article {cite}`LupiniJEMS2026` are corrected
here; the corrections were announced in {cite}`LupiniCorrigendum2026`.

1. (Theorem 3.3(2) of {cite}`LupiniJEMS2026`) asserts that $E_H^G$ is potentially
   $\boldsymbol\Sigma^0_2$ if and only if $H\in D(\boldsymbol\Pi^0_2)(G)$.
   The correct criterion is {prf:ref}`thm-cc-polishable-complexity`(2),
   and {prf:ref}`ex-cc-bv` shows that the two conditions differ.
2. (Lemma 6.5 of {cite}`LupiniJEMS2026`) asserts that every $\boldsymbol\Sigma^0_3$
   Polish subgroup is $D(\boldsymbol\Pi^0_2)$.
   {prf:ref}`cor-cc-additive-counterexample` shows that this fails;
   {prf:ref}`prop-cc-pi3-local` proves it under the additional
   hypothesis $H\in\boldsymbol\Pi^0_3(G)$.
3. The additive alternatives in Item (2d) correct the successor
   assertion of Theorem 6.1(2b) of {cite}`LupiniJEMS2026` and its abelian restatement
   in Theorem 4.18(2b) of {cite}`Lupini2024Heart`, and
   {prf:ref}`cor-cc-additive-counterexample` exhibits the missing
   additive case. The two-stage test in Item (2d) decides the
   alternative between the additive and the difference class, which
   {cite}`LupiniCorrigendum2026` leaves open.
4. The restatements in Propositions 4.10 and 4.12 of {cite}`Lupini2024Heart`
   require, respectively, the additional additive classes in
   {prf:ref}`thm-cc-classification` and the criterion of
   {prf:ref}`thm-cc-polishable-complexity`(2).
5. {prf:ref}`rem-cc-rank-zero-products` records the qualification
   needed in the rank-zero clause of Lemma 5.7 of {cite}`LupiniJEMS2026`.
6. The complexity class of $S_{1+\lambda+n}$, $n\geq1$, in
   {prf:ref}`thm-cc-complexityp`(3) is stated in
   Theorem 8.3(3) of {cite}`LupiniJEMS2026`; it is proved here.
7. The Banach tree spaces of Section 10 of {cite}`LupiniJEMS2026` require both
   defining $c_0$ conditions at limit stages. Their corrected form is
   given in Appendix [](#sec-cc-tree-spaces), and
   {prf:ref}`ex-cc-banach-limit` shows that convergence of the top row
   alone does not characterise the space at the first limit stage.

:::
