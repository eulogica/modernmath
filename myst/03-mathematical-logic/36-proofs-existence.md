(sec-proofs-existence)=
# Proofs: Polish subgroups in each complexity class

This section continues [](#sec-proofs-polish-subgroups). It
reproduces Section 9 of the paper {cite}`LupiniPolishSubgroupsArXiv2026`,
in its second arXiv version, with the conventions described there. As the
encyclopaedia requires every result to be proved, the arguments for
{prf:ref}`thm-cc-main` and {prf:ref}`thm-cc-nonarch-cli-realization`, which the
paper gives in its text, are set out as their proofs.

(sec-cc-existence)=
## Polish subgroups in each complexity class

This section realises every index of $\mathcal I_{\mathbb Z}$ by a
Polish subgroup of $G^{\mathbb N}$, for every nontrivial Polish group
$G$ ({prf:ref}`thm-cc-main`), and every index of $\omega_1[1/2]$
by a non-Archimedean one ({prf:ref}`thm-cc-nonarch-cli-realization`
and {prf:ref}`thm-cc-complexitynap`). The examples are tree-indexed
sequence groups. Over an abelian base, the groups $P_\gamma$ require
the rows of a tree-indexed array to converge up to level $\gamma$,
and three conditions on the top row—summability, bounded variation
with limit zero, and convergence—define the subgroups $S_\alpha$,
$D_\alpha$, and $P_\alpha$. Subsection [](#sec-cc-finite-child-closure)
computes their Solecki stages by finite-child approximation, and
{prf:ref}`thm-cc-complexity` then gives their exact classes
({prf:ref}`thm-cc-complexityp`).
Subsection [](#sec-cc-relative-lower-bounds) removes the assumptions on
the base and gives the non-Archimedean realisations.

Recall that a
Polish group is *CLI* if it admits a compatible complete left-invariant
metric or, equivalently, its left uniformity is complete {cite}`Malicki2011`.

:::{prf:theorem}
:label: thm-cc-main

Let $\xi\in\mathcal I_{\mathbb Z}$ and let $G$ be a nontrivial
Polish group. There exists a nonopen abelian CLI Polish subgroup $H$ of
$G^{\mathbb N}$ with
$\ell_{\boldsymbol\Delta}(G^{\mathbb N}/H)=\xi$.
:::

:::{prf:remark}
:label: rem-cc-nondiscrete

After replacing $G$ with $G^{\mathbb{N}}$, we can
assume that $G$ is not discrete. We will assume that $G$ is not discrete in
the rest of this section. The closed class $\boldsymbol\Pi^0_1$ in
{prf:ref}`thm-cc-main` is realised by the trivial subgroup of
this nondiscrete group.
:::

Recall that a pseudo-length function on a group $H$ is a function $L:H\rightarrow \lbrack 0,+\infty )$ such that, for $h,h^{\prime }\in H$:

- $L\left( 1_{H}\right) =0$;
- $L\left( h^{-1}\right) =L\left( h\right) $;
- 
  
  $L\left( hh^{\prime }\right) \leq L\left( h\right) +L\left( h^{\prime
  }\right) $
  
  .

A length function is a pseudo-length function $L$ such that $L\left(
h\right) =0\Rightarrow h=1_{H}$ for $h\in H$. A (pseudo-)length function $L$
gives rise to a left-invariant (pseudo-)metric $d$ defined by setting $d\left( h,h^{\prime }\right) =L\left( h^{-1}h^{\prime }\right) $, and every
left-invariant metric arises in this fashion.

For the construction, suppose that $G$ is a nondiscrete abelian Polish group, and let $L_{G}$ be a compatible complete invariant length function
on $G$ that induces the Polish topology on $G$. On $G^{\mathbb N}$ define the extended-valued functions

$$
 L_1(g)=\sum_{n\in\mathbb N}L_G(g_n),\qquad
 L_\infty(g)=\sup_{n\in\mathbb N}L_G(g_n),
 \qquad g=(g_n)_{n\in\mathbb N}.
$$

For $i\in\{1,\infty\}$, the function $d_i(g,h)=L_i(g^{-1}h)$ is an
extended left-invariant metric on $G^{\mathbb N}$. On the subgroup
$\{g:L_i(g)<\infty\}$, the function $L_i$ is a length and $d_i$ is its
associated metric.
We say that $\left( g_{n}\right) _{n\in \mathbb{N}}$ is $L_{G}$-summable
 if $L_{1}(\left( g_{n}\right) _{n\in \mathbb{N}})<\infty $, and has
bounded (left) $L_{G}$-variation if $\sum_{n\in \mathbb{N}
}L_{G}(g_{n+1}^{-1}g_{n})<\infty $. We let $\ell _{1}\left( G,L_{G}\right)
\subseteq G^{\mathbb{N}}$ to be the CLI Polish subgroup of $L_{G}$
-summable sequences, $\mathrm{bv}_{0}\left( G,L_{G}\right) \subseteq G^{
\mathbb{N}}$ to be the CLI Polish subgroup of vanishing sequences of
bounded $L_{G}$-variation, and $\mathrm{c}\left( G\right) \subseteq G^{
\mathbb{N}}$ be the CLI Polish subgroup of convergent sequences.

Fix, for each limit ordinal $\lambda <\omega _{1}$, an increasing cofinal
sequence $\left( \lambda _{i}\right) _{i\in \mathbb{N}}$ in $\lambda $. If $\gamma =\delta +1$ is a successor ordinal, define $\gamma _{i}=\delta $ for
every $i\in \mathbb{N}$. Define by recursion on $\alpha <\omega _{1}$, $I_{0}^{0}=\left\{ \left( \varnothing ,\varnothing \right) \right\} $ where $\varnothing $ is the empty tuple, and $I_{0}^{\alpha }$ to be the set of
tuples $\left( n_{0},\ldots ,n_{d};\beta _{0},\ldots ,\beta _{d}\right) $
for $d\in \omega $, $n_{0},\ldots ,n_{d}\in \mathbb{N}$, $0=\beta
_{0}<\cdots <\beta _{d}=\alpha _{n_{d}}$, and $\left( n_{0},\ldots
,n_{d-1};\beta _{0},\ldots ,\beta _{d-1}\right) \in I_{0}^{\alpha _{n_{d}}}$.

Similarly for a fixed $\gamma <\omega _{1}$ we define $I_{\gamma }^{\alpha }$
by recursion on $\alpha \geq \gamma $, by setting $I_{\gamma }^{\gamma
}=\left\{ \left( \varnothing ,\varnothing \right) \right\} $, and $I_{\gamma
}^{\alpha }$ to be the set of tuples $\left( n_{0},\ldots ,n_{d};\beta
_{0},\ldots ,\beta _{d}\right) $ for $d\in \omega $, $n_{0},\ldots ,n_{d}\in 
\mathbb{N}$, $\gamma =\beta _{0}<\cdots <\beta _{d}=\alpha _{n_{d}}$, and $\left( n_{0},\ldots ,n_{d-1};\beta _{0},\ldots ,\beta _{d-1}\right) \in
I_{\gamma }^{\alpha _{n_{d}}}$. Notice that, by definition, if $\left(
n_{0},\ldots ,n_{d};\beta _{0},\ldots ,\beta _{d}\right) \in I_{\gamma
}^{\alpha }$ for some $\gamma \geq 1$, then $\left( m,n_{0},\ldots
,n_{d};\gamma _{m},\beta _{0},\ldots ,\beta _{d}\right) \in I_{\gamma
_{m}}^{\alpha }$ for every $m\in \mathbb{N}$.

Thus, for example we have that, for $1\leq k<\omega $, $I_{\gamma }^{\gamma
+k}$ is the set of tuples 

$$
\left( n_{0},\ldots ,n_{k-1};\gamma ,\gamma +1,\ldots ,\gamma +k-1\right)
$$

for $n_{0},\ldots ,n_{k-1}\in \mathbb{N}$, and $I_{\gamma }^{\gamma +\omega
} $ is the set of tuples

$$
(n_{0},\ldots ,n_{d};\gamma ,\gamma +1,\ldots ,\left( \gamma +\omega \right)
_{n_{d}})
$$

for $d\in \omega $ such that $\left( \gamma +\omega \right) _{n_{d}}\geq
\gamma $, and $n_{0},\ldots ,n_{d}\in \mathbb{N}$.

We also define $I_{\alpha }^{\alpha }=\left\{ \left( \varnothing
;\varnothing \right) \right\} $. We denote by $I^{\alpha }$ the union of $I_{\gamma }^{\alpha }$ for $\gamma \leq \alpha $. If $\gamma \leq \alpha $,
we denote by $I_{\leq \gamma }^{\alpha }$ the union of $I_{\delta }^{\alpha
} $ for $\delta \leq \gamma $, and by $I_{<\gamma }^{\alpha }$ to be the
union of $I_{\delta }^{\alpha }$ for $\delta <\gamma $. For $\left( n;\beta
\right) $ and $\left( m;\tau \right) $ in $I^{\alpha }$ we define $\left(
n;\beta \right) \leq \left( m;\tau \right) $ if and only if there exist $\gamma _{0}\leq \gamma _{1}\leq \alpha $ such that $\left( n;\beta \right)
\in I_{\gamma _{0}}^{\alpha }$, $\left( m;\tau \right) \in I_{\gamma
_{1}}^{\alpha }$, $m$ is a tail of $n$, and $\tau $ is a tail of $\beta $,
i.e. we have that, for some $\ell \leq d<\omega $, $\left( n;\beta \right)
=\left( n_{0},\ldots ,n_{d};\beta _{0},\ldots ,\beta _{d}\right) $, $\left(
m;\tau \right) =\left( m_{0},\ldots ,m_{\ell };\tau _{0},\ldots ,\tau _{\ell
}\right) $, and for $0\leq i\leq \ell $, $m_{i}=n_{i+d-\ell }$ and $\tau
_{i}=\beta _{i+d-\ell }$ . We regard $I^{\alpha }$ as an ordered set with
respect to this order relation. Observe that $I_{\leq \gamma }^{\alpha }$
and $I_{<\gamma }^{\alpha }$ are downward-closed. For a subset $F$ of $I^{\alpha }$, we denote by $F_{\downarrow }$ its downward closure. Notice
also that if $F\subseteq I^{\alpha }$ is finite, and $\left( n;\beta \right)
\in I_{\gamma }^{\alpha }$ for some $\gamma \geq 1$ is such that $\left(
k,n;\gamma _{k},\beta \right) \in F_{\downarrow }$ for infinitely many $k\in 
\mathbb{N}$, then $\left( n;\beta \right) \in F_{\downarrow }$.

Fix a countable ordinal $\alpha $. We define, by recursion on $\gamma
\leq\alpha $, a decreasing sequence $\left( P_{\gamma }\right) _{\gamma \leq\alpha
}$ of CLI Polish subgroups of $G^{I_{0}^{\alpha }}$. Furthermore, for $x\in P_{\gamma }$, we define the values $x\left( n;\beta \right) \in G$ for $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$. If $\gamma \geq 1$ and $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$, then we let $\boldsymbol{x
}\left( n;\beta \right) $ be the convergent sequence $\left( x\left(
k,n;\gamma _{k},\beta \right) \right) _{k\in \mathbb{N}}$ in $G$ with limit $x\left( n;\beta \right) $. If $\left( n;\beta \right) \in I_{0}^{\alpha }$,
then we let $\boldsymbol{x}\left( n;\beta \right) $ be the sequence
constantly equal to $x\left( n;\beta \right) $.

Define $P_{0}$ to be $G^{I_{0}^{\alpha }}$. This is an abelian CLI Polish group with
topology induced by the pseudo-length functions 

$$
L_{0}^{\left( n;\beta \right) }\left( x\right) =L_{G}(x\left( n;\beta
\right) )
$$

for $\left( n;\beta \right) \in I_{0}^{\alpha }$. Suppose that $1\leq \gamma
\leq \alpha $, and that $P_{\delta }$ has been defined for every $\delta
<\gamma $. Define $P_{<\gamma }=\bigcap_{\delta <\gamma }P_{\delta }$, and $P_{\gamma }\subseteq P_{<\gamma }$ to contain those $x\in P_{<\gamma }$ such
that, for every $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$, the
sequence $\boldsymbol{x}\left( n;\beta \right) :=\left( x\left( i,n;\gamma
_{i},\beta \right) \right) _{i\in \mathbb{N}}$ is convergent. For $x\in
P_{\gamma }$ and $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$, we
define $x\left( n;\beta \right) $ to be the limit of $\boldsymbol{x}\left(
n;\beta \right) $. Then we have that the Polish topology on $P_{\gamma }$ is
induced by the restriction to $P_{\gamma }$ of the continuous pseudo-length
functions on $P_{\delta }$ for $\delta <\gamma $, together with the
pseudo-length functions $L_{\gamma }^{\left( n;\beta \right) }\left(
x\right) =L_{\infty }(\boldsymbol{x}\left( n;\beta \right) )$ for $\left(
n;\beta \right) \in I_{\gamma }^{\alpha }$. Indeed, the map
$x\mapsto\bigl(x,(\boldsymbol x(n;\beta))_{(n;\beta)\in I_\gamma^\alpha}\bigr)$
identifies $P_\gamma$ with a closed subgroup of the product of
$P_{<\gamma}$ with countably many copies of the Polish group
$\mathrm c(G)$ of convergent sequences, with the supremum length
$L_\infty$; the displayed pseudo-lengths generate the product
topology. This concludes the recursive
definition of the CLI Polish subgroups $P_{\gamma }$ of $G^{I_{0}^{\alpha }}$ for $\gamma \leq \alpha $. Notice that in particular $P_{\alpha }$ contains the elements $x\in P_{<\alpha }$ such that the
sequence $\boldsymbol{x}\left( \alpha \right) :=\left( x\left( n,\alpha
_{n}\right) \right) _{n\in \mathbb{N}}$ belongs to $\mathrm{c}\left(
G\right) $. We also define $S_{\alpha }$ and $D_{\alpha }$ to be the
subgroups of $P_{\alpha }$ containing the elements $x\in P_{<\alpha }$ such
that the sequence $\boldsymbol{x}\left( \alpha \right) $ belongs to $\ell
_{1}\left( G,L_{G}\right) $ and $\mathrm{bv}_{0}\left( G,L_{G}\right) $,
respectively. {prf:ref}`thm-cc-main` will be a consequence of the
following.

:::{prf:theorem}
:label: thm-cc-complexityp

Let $G$ be a nondiscrete abelian Polish group with a compatible
complete invariant length. Fix $\alpha=1+\lambda+n$, where
$\lambda$ is zero or a countable limit and $n<\omega$.

1. At a positive limit $\lambda$, $P_{<\lambda}$ has Solecki rank
   $\lambda$ and complexity class $\boldsymbol\Pi^0_\lambda$ in
   $G^{I_0^\alpha}$.
2. If $n=0$, the groups $S_{1+\lambda}$, $D_{1+\lambda}$,
   and $P_{1+\lambda}$ have rank $\lambda+1$ and complexity classes
   $\boldsymbol\Sigma^0_{1+\lambda+1}$,
   $D(\boldsymbol\Pi^0_{1+\lambda+1})$, and
   $\boldsymbol\Pi^0_{1+\lambda+2}$, respectively.
3. If $n\geq1$, all three groups indexed by $1+\lambda+n$
   have rank $\lambda+n+1$. The complexity classes of $D_{1+\lambda+n}$
   and $P_{1+\lambda+n}$ are
   $D(\boldsymbol\Pi^0_{1+\lambda+n+1})$ and
   $\boldsymbol\Pi^0_{1+\lambda+n+2}$, respectively. The complexity
   class of $S_{1+\lambda+n}$ is
   $D(\boldsymbol\Pi^0_{1+\lambda+n+1})$.

:::

In Item (3) the relative classes in the last Solecki stage do not
decide the class of $S_{1+\lambda+n}$; the proof uses the two-stage
test of {prf:ref}`thm-cc-complexity`(2d).

We prove the closure and stage identities by finite-subtree truncations.
For this argument only, write the abelian group operation additively
and write $\ell=L_G$. Node notation abbreviates the tuple notation
already defined; the resulting groups and topologies are the same.

(sec-cc-finite-child-closure)=
### Finite-child approximation and Solecki stages

**The construction and finite truncations.** 
Fix $0<\beta<\omega_1$. We recall the tree form of the index sets $I_\delta^\beta$ defined above. There is a root $r$ of level $\beta$. A node $u$ of positive level $\delta$ has children $u_i$, $i\in\mathbb N$, of levels $\delta_i<\delta$. For successor $\delta$, all $\delta_i$ equal its predecessor; for limit $\delta$, the sequence $(\delta_i)$ is increasing and cofinal in $\delta$. Level-zero nodes are leaves. This is the same tree as the finite-tuple construction above, with descent corresponding to extension of tuples. Write $I_{<\gamma}^\beta$ and $I_{\leq\gamma}^\beta$ for unions of levels, and $F_\downarrow$ for the descendants of a set $F$, including $F$ itself.

Set $A=G^{I_0^\beta}=P_0$. Recursively put $P_{<\gamma}=\bigcap_{\delta<\gamma}P_\delta$, and let $P_\gamma$ consist of the $x\in P_{<\gamma}$ for which $(x(u_i))_i$ converges at every node $u$ of level $\gamma$. Define $x(u)=\lim_i x(u_i)$. The Polish topologies from the tuple construction above are generated by the pseudolengths

$$
 q_u(x)=
 \begin{cases}
 \ell(x(u)),&u\text{ has level }0,\\
 \sup_i\ell(x(u_i)),&u\text{ has positive level},
 \end{cases}
$$

using levels at most $\gamma$ for $P_\gamma$ and strictly below $\gamma$ for $P_{<\gamma}$. Node evaluations are continuous, and $\ell(x(u))\leq q_u(x)$ whenever defined.

Let $v_i=r_i$ be the children of the root, of levels $\beta_i$. The subgroup $S_\beta$ consists of those $x\in P_\beta$ for which

$$
 t(x)=\sum_i\ell(x(v_i))<\infty.
$$

Its Polish topology is generated by $t$ and the $q_u$. These are the groups of the tuple construction above; only the finite approximations used in their analysis change below.

:::{prf:lemma}
:label: lem-cc-construct-element

Let $\sigma<\beta$, $x\in P_\sigma$, and let $F\subseteq I_{\leq\sigma}^\beta$ be finite. Define $z\in A$ by retaining $x$ on the leaves of $F_\downarrow$ and setting all other leaf values to zero. Then $z\in S_\beta$, and at every node $u$,

$$
 z(u)=\begin{cases}x(u),&u\in F_\downarrow,\\0,&u\notin F_\downarrow.\end{cases}
$$

In particular, $S_\beta$ is dense in $P_\sigma$.
:::

:::{prf:proof}

If $u\notin F_\downarrow$, only finitely many children of $u$ lie in $F_\downarrow$. Indeed, no member of $F$ is an ancestor of $u$, and each child in $F_\downarrow$ requires a member of $F$ in its own branch. This is the finite-branch observation established above.

Induct on the level of $u$. The assertion holds at leaves by definition. If $u\in F_\downarrow$ has positive level, its children also lie there, their values are unchanged, and they converge to $x(u)$; all these levels are at most $\sigma$. If $u\notin F_\downarrow$, its sequence of child values is eventually zero by the preceding observation, and hence converges to zero. This proves the assertion through the root, and proves $z\in P_\beta$. The root is outside $F_\downarrow$, since $\sigma<\beta$. Its child sequence is therefore eventually zero, so $t(z)<\infty$.

For density, choose $F$ to contain the finitely many nodes whose pseudolengths control a prescribed neighbourhood of $x$ in $P_\sigma$. At each such node the leaf value or entire child sequence is retained, so $q_u(z-x)=0$. Thus the neighbourhood meets $S_\beta$.
:::

:::{prf:lemma}
:label: lem-cc-closure-neighborhood

Let $1\leq\gamma<\beta$. For every open neighbourhood $V$ of zero in $S_\beta$, there is an open neighbourhood $W$ of zero in $P_\gamma$ such that

$$
 W\subseteq\overline V^{\,P_{<\gamma}}\cap P_\gamma.
$$

:::

:::{prf:proof}

Choose $\epsilon>0$ and a finite set $F$ of nodes, including the root, such that

$$
 \{z\in S_\beta:t(z)<\epsilon,\ q_u(z)<\epsilon\ (u\in F)\}\subseteq V.
$$

Set

$$
 B=(F\cap I_{\leq\gamma}^\beta)
 \cup\{u_i:u\in F\text{ has level }\delta>\gamma,\ \delta_i<\gamma\}.
$$

This set is finite. At a successor level $\delta>\gamma$, no child has level strictly below $\gamma$; at a limit level, only finitely many children do, by increasing cofinality. Moreover, $B\subseteq I_{\leq\gamma}^\beta$. The same observation applies to the root. Consequently

$$
 W=\left\{x\in P_\gamma:
       \sum_{\beta_i<\gamma}\ell(x(v_i))<\epsilon\right\}
       \cap\bigcap_{u\in B}\{x\in P_\gamma:q_u(x)<\epsilon\}
$$

is an open neighbourhood of zero. The sum is finite and all its node evaluations are defined and continuous on $P_\gamma$.

Fix $x\in W$, and let $U$ be any neighbourhood of $x$ in $P_{<\gamma}$. Choose a finite set $E\subseteq I_{<\gamma}^\beta$ and $\eta>0$ such that

$$
 \{y\in P_{<\gamma}:q_u(y-x)<\eta\ (u\in E)\}\subseteq U.
$$

Apply {prf:ref}`lem-cc-construct-element` with $\sigma=\gamma$ and $F=E$. The resulting truncation $z$ belongs to $S_\beta\cap U$. Since $E_\downarrow$ has only levels strictly below $\gamma$, all root children at levels at least $\gamma$ have value zero for $z$. Thus

$$
 t(z)\leq\sum_{\beta_i<\gamma}\ell(x(v_i))<\epsilon.
$$

If $u\in F$ has level at most $\gamma$, deleting child values cannot increase the supremum, and hence $q_u(z)\leq q_u(x)<\epsilon$, because $u\in B$.

If $u\in F$ has level $\delta>\gamma$, all its children of level at least $\gamma$ vanish for $z$. Each remaining child belongs to $B$. There are finitely many of them, and

$$
 q_u(z)\leq\max_{\delta_i<\gamma}\ell(x(u_i))
       \leq\max_{\delta_i<\gamma}q_{u_i}(x)<\epsilon
$$

when this set is nonempty. If it is empty then $q_u(z)=0$. Therefore $z\in V\cap U$. Since $U$ was arbitrary, $x\in\overline V^{\,P_{<\gamma}}$.
:::

The range $1\leq\gamma<\beta$ is the one needed in the successor-stage argument. Stage zero is supplied directly by density.

**The Solecki-stage identity.** 

:::{prf:proposition}
:label: prop-cc-solecki-subgroups-p0

Let $N$ be a Polish subgroup of $A$, and let $\xi$ be a countable
ordinal such that $1+\xi\leq\beta$ and
$S_\beta\subseteq N\subseteq P_{<(1+\xi)}$. Then

$$
 s_\eta^{N}(A)=P_{<(1+\eta)}\qquad(\eta\leq\xi).
$$

In particular, this holds for $N\in\{S_\beta,D_\beta,P_\beta,P_{<\beta}\}$
and every $\xi$ with $1+\xi\leq\beta$, including $\xi=\beta$ when
$\beta$ is infinite, so that $1+\beta=\beta$; and it holds for
$N=P_{<\mu}$ and $\xi=\mu$, where $\mu\leq\beta$ is a positive limit.
:::

:::{prf:proof}

For $1\leq\gamma<\beta$, membership in $P_\gamma$ requires countably many sequences of continuous node evaluations to be Cauchy in the complete metric of $G$. Each requirement is of the form

$$
 \bigcap_{m\geq1}\ \bigcup_N\ \bigcap_{i,j\geq N}
 \{x\in P_{<\gamma}:\ell(x(u_i)-x(u_j))\leq 2^{-m}\}.
$$

The innermost sets are closed. Therefore $P_\gamma$ is $\boldsymbol\Pi^0_3$ in $P_{<\gamma}$. {prf:ref}`lem-cc-construct-element` gives density of $S_\beta$ in $P_\gamma$, and {prf:ref}`lem-cc-closure-neighborhood` gives the neighbourhood-closure hypothesis of {prf:ref}`lem-cc-characterize-solecki`. That lemma, with ambient group $P_{<\gamma}$, subgroup $N=S_\beta$, and $H=P_\gamma$, yields

$$
 s_1^{S_\beta}(P_{<\gamma})=P_\gamma.
$$

We first prove the identity for $N=S_\beta$ and every $\xi$ with
$1+\xi\leq\beta$, by transfinite induction on $\xi$. At zero, density in $A$ gives $s_0^{S_\beta}(A)=A=P_{<1}$. At a successor $\xi=\eta+1$ satisfying the stated bound, set $\gamma=1+\eta$. Then $1\leq\gamma<\beta$, so the induction hypothesis and the preceding identity give

$$
 s_{\eta+1}^{S_\beta}(A)
 =s_1^{S_\beta}(P_{<(1+\eta)})
 =P_{1+\eta}=P_{<(1+\xi)}.
$$

At a nonzero limit $\xi$, one has $1+\xi=\xi$, and the ordinals $1+\eta$, $\eta<\xi$, are cofinal in $\xi$. Taking intersections gives $P_{<\xi}$. Uniqueness of the Polish group topology on a Polish subgroup identifies the cover topologies at each step.

Now let $N$ be as in the statement, and let $\eta\leq\xi$. By
{prf:ref}`thm-cc-characterize-solecki`, $s_\eta^N(A)$ is a
$\boldsymbol\Pi^0_{1+\eta+1}$ subgroup of $A$ containing $S_\beta$, so it
contains $s_\eta^{S_\beta}(A)=P_{<(1+\eta)}$. For the reverse
inclusion we induct on $\eta$. The zero case is immediate. At a
successor $\eta=\zeta+1$, put $\gamma=1+\zeta$. Then
$\gamma<1+\xi$, so $N\subseteq P_\gamma$, and
$s_\zeta^N(A)\subseteq P_{<\gamma}$ by the induction hypothesis. Since
the inclusion of $s_\zeta^N(A)$ into $P_{<\gamma}$ is continuous and
$P_\gamma$ is $\boldsymbol\Pi^0_3$ in $P_{<\gamma}$, the subgroup
$P_\gamma\cap s_\zeta^N(A)$ is $\boldsymbol\Pi^0_3$ in $s_\zeta^N(A)$ and
contains $N$. {prf:ref}`thm-cc-characterize-solecki` gives

$$
 s_{\eta}^N(A)=s_1^N\bigl(s_\zeta^N(A)\bigr)\subseteq P_\gamma
 =P_{<(1+\eta)}.
$$

Limit stages follow by intersections. Finally, the subgroups listed
in the last assertion satisfy the hypothesis: $D_\beta$ is a subgroup
because the base is abelian, and $S_\beta\subseteq D_\beta\subseteq
P_\beta\subseteq P_{<\beta}\subseteq P_{<(1+\xi)}$ when
$1+\xi\leq\beta$, while $S_\beta\subseteq P_{<\mu}$ and
$1+\mu=\mu$.
:::

:::{prf:lemma}
:label: lem-cc-proper

For every $1\leq\gamma \leq \alpha $, there exists a
continuous group homomorphism $\Phi :G^{I_{<\gamma }^{\alpha }}\rightarrow
P_{<\gamma }$ such that $\Phi \left( z\right) \left( k,n;\gamma _{k},\beta
\right) =z\left( k,n;\gamma _{k},\beta \right) $ for every $z\in
G^{I_{<\gamma }^{\alpha }}$, $\left( n;\beta \right) \in I_{\gamma }^{\alpha
}$, and $k\in \mathbb{N}$.
:::

:::{prf:proof}

For $z\in G^{I_{<\gamma }^{\alpha }}$, define $\Phi \left( z\right) :=x\in
G^{I_{0}^{\alpha }}$ by setting, for $\left( m;\tau \right) \in
I_{0}^{\alpha }$,

$$
x\left( m;\tau \right) :=\left\{
\begin{array}{ll}
z\left( k,n;\gamma _{k},\beta \right) & \text{if }\left( m,\tau \right) \leq
\left( k,n;\gamma _{k},\beta \right) \text{ for some }k\in \mathbb{N}\text{
and }\left( n;\beta \right) \in I_{\gamma }^{\alpha }\text{;} \\
1_{G} & \text{otherwise.}
\end{array}
\right.
$$

One can prove by induction on $\delta <\gamma $ that $x\in P_{\delta }$, and
for $\left( m,\tau \right) \in I_{\delta }^{\alpha }$,

$$
x\left( m;\tau \right) =\left\{
\begin{array}{ll}
z\left( k,n;\gamma _{k},\beta \right) & \text{if }\left( m,\tau \right) \leq
\left( k,n;\gamma _{k},\beta \right) \text{ for some }k\in \mathbb{N}\text{
and }\left( n;\beta \right) \in I_{\gamma }^{\alpha }\text{;} \\
1_{G} & \text{otherwise.}
\end{array}
\right.
$$

Thus, $\Phi :G^{I_{<\gamma }^{\alpha }}\rightarrow P_{<\gamma }$ is a
well-defined group homomorphism. Since $P_{<\gamma }$ is a Polish
subgroup of $G^{I_{0}^{\alpha }}$, its Borel structure is the one inherited
from $G^{I_{0}^{\alpha }}$. This easily implies that $\Phi $ is Borel, and
hence continuous.
:::

:::{prf:lemma}
:label: lem-cc-complexity-sequences

We have that:

1. $\boldsymbol{\Sigma }_{2}^{0}$ is the complexity class of 
   
   $\ell
   _{1}\left( G,L_{G}\right) $
   
    in $G^{\mathbb{N}}$;
2. $D(\boldsymbol{\Pi }_{2}^{0})$ is the complexity class of 
   
   $\mathrm{bv}
   _{0}\left( G,L_{G}\right) $
   
    in $G^{\mathbb{N}}$;
3. $\boldsymbol{\Pi }_{3}^{0}$ is the complexity class of 
   
   $\mathrm{c}
   \left( G\right) $
   
    in $G^{\mathbb{N}}$.

:::

:::{prf:proof}

(1): It is clear that $\ell _{1}\left( G,L_{G}\right) $ is $\boldsymbol{
\Sigma }_{2}^{0}$ in $G^{\mathbb{N}}$. Since $\ell _{1}\left( G,L_{G}\right) 
$ is a dense, proper subgroup of $G^{\mathbb{N}}$, it is not closed.
A $G_\delta$ subgroup is closed, by the Pettis argument in the proof
of {prf:ref}`thm-cc-characterize-solecki`; hence it is not
$\boldsymbol\Pi^0_2$ either.

(2): We have that $\left( g_{n}\right) _{n\in \mathbb{N}}\in \mathrm{bv}
_{0}\left( G,L_{G}\right) $ if and only if

$$
\sum_{n\in \mathbb{N}}L_{G}\left( g_{n+1}^{-1}g_{n}\right) <+\infty
$$

and for all $\varepsilon >0$ and $n_{0}\in \mathbb{N}$ there exists $n\geq
n_{0}$ such that $L_{G}\left( g_{n}\right) <\varepsilon $. This shows that $\mathrm{bv}_{0}\left( G,L_{G}\right) $ is $D(\boldsymbol{\Pi }_{2}^{0})$ in $G^{\mathbb{N}}$. By {prf:ref}`lem-cc-difference`, it remains to show
that it is neither $\boldsymbol\Pi^0_2$ nor $\boldsymbol\Sigma^0_2$.
It is a dense proper subgroup of $G^{\mathbb N}$, so it is not
closed, and hence not $\boldsymbol\Pi^0_2$, as in (1). It remains to
prove that it is not $\boldsymbol{\Sigma }
_{2}^{0}$. Suppose by contradiction that

$$
\mathrm{bv}_{0}\left( G,L_{G}\right) =\bigcup_{k\in \mathbb{N}}F_{k}
$$

where $F_{k}\subseteq G^{\mathbb{N}}$ is closed for every $k\in \mathbb{N}$.
By the Baire Category Theorem, we can assume without loss of generality that 
$F_{0}$ contains a neighbourhood of the identity. Thus, there exists $\varepsilon >0$ such that

$$
\left\{ \left( g_{n}\right) _{n\in \mathbb{N}}\in \mathrm{bv}_{0}\left(
G,L_{G}\right) :\sum_{n\in \mathbb{N}}L_{G}\left( g_{n+1}^{-1}g_{n}\right)
<\varepsilon \text{ and }\mathrm{\mathrm{sup}}_{n\in \mathbb{N}}L_{G}\left(
g_{n}\right) <\varepsilon \right\} \subseteq F_{0}\text{.}
$$

Since we are assuming that $G$ is not discrete—see {prf:ref}`rem-cc-nondiscrete`—there exists $g\in G$ such that $0<L_{G}(g)<
\varepsilon $. Define for $N\in \mathbb{N}$, $x^{\left( N\right) }\in 
\mathrm{bv}_{0}\left( G,L_{G}\right) $ by setting

$$
x_{k}^{\left( N\right) }=\left\{
\begin{array}{cc}
g & \text{if }k\leq N\text{;} \\
1_{G} & \text{otherwise.}
\end{array}
\right.
$$

Then we have that $x^{\left( N\right) }\in F_{0}$ for every $N\in \mathbb{N}$
. The sequence $\left( x^{\left( N\right) }\right) _{N\in \mathbb{N}}$
converges in $G^{\mathbb{N}}$ to the element $x\in G^{\mathbb{N}}$ that is
the sequence constantly equal to $g$. Since $F_{0}$ is closed in $G^{\mathbb{
N}}$, we have that $x\in \mathrm{bv}_{0}\left( G,L_{G}\right) $, which is a
contradiction to the fact that $L_{G}\left( g\right) >0$.

(3): By definition, we have that $\mathrm{c}\left( G\right) $ is $\boldsymbol{\Pi }_{3}^{0}$ in $G^{\mathbb{N}}$. By {prf:ref}`thm-cc-polishable-complexity`, it suffices to prove that $\mathrm{c}\left(
G\right) $ is not potentially $\boldsymbol{\Sigma }_{3}^{0}$. Let $E_{0}$ be
the relation of tail equivalence in $2^{\mathbb{N}}$, and let $E_{0}^{
\mathbb{N}}$ be the corresponding product equivalence relation on $\left( 2^{
\mathbb{N}}\right) ^{\mathbb{N}}=2^{\mathbb{N}\times \mathbb{N}}$. The finite-support subgroup of $(\mathbb Z/2\mathbb Z)^{\mathbb N}$ is dense, proper, and $\boldsymbol\Sigma^0_2$, hence has rank $1$. {prf:ref}`lem-cc-product2` gives exact $\boldsymbol\Pi^0_3$ complexity for its countable power. Its coset relation is $E_0^{\mathbb N}$, so {prf:ref}`thm-cc-polishable-complexity` excludes potential $\boldsymbol\Sigma^0_3$ complexity.

Thus, it suffices to define a Borel function $2^{\mathbb{N}\times \mathbb{N}
}\rightarrow G^{\mathbb{N}}$ that is a Borel reduction from $E_{0}^{\mathbb{N
}}$ to the coset relation of $\mathrm{c}\left( G\right) $ inside $G^{\mathbb{
N}}$. We argue as in Lemma 8.5.3 of {cite}`Gao2009`. Fix a bijection 
$\left\langle \cdot ,\cdot \right\rangle :\mathbb{N}\times \mathbb{N}
\rightarrow \mathbb N $ such that, if $n\leq n^{\prime }$ and $m\leq m^{\prime
} $, then $\left\langle n,m\right\rangle \leq \left\langle n^{\prime
},m^{\prime }\right\rangle $. Fix also a sequence $\left( g_{n}\right)
_{n\in \mathbb{N}}$ in $G$ such that $0<L_{G}\left( g_{n}\right) <2^{-(n+1)}$
for every $n\in \mathbb{N}$. Define $\Xi :2^{\mathbb{N}\times \mathbb{N}
}\rightarrow G^{\mathbb N }$, $\varphi \mapsto a$ by setting

$$
a_{\left\langle n,m\right\rangle }=\left\{
\begin{array}{cc}
g_{n} & \varphi \left( n,m\right) =1\text{;} \\
1_{G} & \varphi \left( n,m\right) =0\text{.}
\end{array}
\right.
$$

Fix $\varphi ,\psi \in 2^{\mathbb{N}\times \mathbb{N}}$. Define $\Xi \left(
\varphi \right) =a$ and $\Xi \left( \psi \right) =b$.

Suppose that $\varphi E_{0}^{\mathbb{N}}\psi $. Thus we have that for every $n\in \mathbb{N}$ there exists $M_{n}\in \mathbb{N}$ such that $\varphi
\left( n,m\right) =\psi \left( n,m\right) $ for $m\geq M_{n}$. Fix $\varepsilon >0$ and fix $N\in \mathbb{N}$ such that $2^{-N}<\varepsilon $.
Define then

$$
M=\max \left\{ M_{n}:n<N\right\} \text{.}
$$

We claim that for $k\geq \left\langle N,M\right\rangle $ we have that $L_{G}\left( a_{k}^{-1}b_{k}\right) <\varepsilon $. Indeed, suppose that $k\geq \left\langle N,M\right\rangle $. Then $k=\left\langle n,m\right\rangle 
$ for some $n,m\in \mathbb{N}$. If $n\geq N$ then we have that

$$
\begin{aligned}
L_{G}\left( a_{k}^{-1}b_{k}\right) &\leq L_{G}\left( a_{k}\right)
+L_{G}\left( b_{k}\right) \\
&\leq 2L_{G}\left( g_{n}\right) <2^{-n}\leq 2^{-N}<\varepsilon \text{.}
\end{aligned}
$$

If $n<N$ then we must have that $m\geq M\geq M_{n}$, and hence $\varphi
\left( n,m\right) =\psi \left( n,m\right) $ and $a_{k}=b_{k}$. This shows
that $a^{-1}b\in \mathrm{c}\left( G\right) $.

Conversely, suppose that $a^{-1}b\in\mathrm c(G)$. Its difference
sequence has a subsequence tending to $1_G$, obtained by choosing
pairing indices whose first coordinates tend to infinity, since
$g_n\to1_G$. Thus the limit of the whole convergent sequence is
$1_G$. Fix $n_{0}\in \mathbb{N}$. Then we have that there exists $k_{0}\in \mathbb{N}$
such that for $k\geq k_{0}$, $L_{G}\left( a_{k}^{-1}b_{k}\right)
<L_{G}\left( g_{n_{0}}\right) $. Thus, for $k\geq k_{0}$, if $k=\left\langle
n_{0},m\right\rangle $ for some $m\in \mathbb{N}$, we must have $a_{k}=b_{k}$
and $\varphi \left( n_{0},m\right) =\psi \left( n_{0},m\right) $. Thus, if $m_{0}\in \mathbb{N}$ is such that $\left\langle n_{0},m_{0}\right\rangle
\geq k_{0}$, we must have that $\varphi \left( n_{0},m\right) =\psi \left(
n_{0},m\right) $ for all $m\geq m_{0}$. As this holds for every $n_{0}\in 
\mathbb{N}$, $\varphi E_{0}^{\mathbb{N}}\psi $, concluding the proof.
:::

:::{prf:corollary}
:label: cor-cc-basic-complexity

For every $0<\gamma \leq\alpha $, $P_{\gamma }$
is a proper subgroup of $P_{<\gamma }$. The complexity class of $S_{\alpha }$
, $D_{\alpha }$, $P_{\alpha }$, respectively, inside $P_{<\alpha }$ is $\boldsymbol{\Sigma }_{2}^{0}$, $D(\boldsymbol{\Pi }_{2}^{0})$, and $\boldsymbol{\Pi }_{3}^{0}$, respectively.
:::

:::{prf:proof}

Fix $0<\gamma \leq\alpha $ and $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$
. By {prf:ref}`lem-cc-proper` there exists $x\in P_{<\gamma }$ such that $\boldsymbol{x}\left( n;\beta \right) $ is not convergent. Such an $x$ does
not belong to $P_{\gamma }$, thus showing that $P_{\gamma }$ is a proper
subgroup of $P_{<\gamma }$.

We now prove the assertion about $P_{\alpha }$, as the other assertions are
proved in a similar fashion. Recall that $I_{\alpha }^{\alpha }=\left\{
\left( \varnothing ;\varnothing \right) \right\} $. Define 

$$
H=\left\{ x\in G^{I_{<\alpha }^{\alpha }}:\left( x\left( k;\alpha _{k}\right) \right)
_{k\in \mathbb{N}}\in \mathrm{c}\left( G\right) \right\} \text{.}
$$

By {prf:ref}`lem-cc-complexity-sequences` we have that $\boldsymbol{\Pi }
_{3}^{0}$ is the complexity class of $H$ in $G^{I_{<\alpha }^{\alpha }}$ and of $\mathrm{c}\left( G\right) $ in $G^{\mathbb{N}}$.

By {prf:ref}`lem-cc-proper` there exists a continuous group homomorphism $\Phi :G^{I_{<\alpha }^{\alpha }}\rightarrow P_{<\alpha }$ such that $\Phi \left(
x\right) \left( k;\alpha _{k}\right) =x\left( k;\alpha _{k}\right) $ for
every $k\in \mathbb{N}$, and hence $\Phi ^{-1}\left( P_{\alpha }\right) =H$.
Similarly, the function $\Psi :P_{<\alpha }\rightarrow G^{\mathbb{N}}$, $x\mapsto \boldsymbol{x}\left( \alpha \right) $ is a continuous group
homomorphism such that $\Psi ^{-1}\left( \mathrm{c}\left( G\right) \right)
=P_{\alpha }$. Thus, $\boldsymbol{\Pi }_{3}^{0}$ is the complexity class of $P_{\alpha }$ in $P_{<\alpha }$.
:::

We are now in position to present the proof of {prf:ref}`thm-cc-complexityp`.

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-complexityp`.* Put $\rho=\lambda+n$, so $1+\rho=\alpha$.
{prf:ref}`prop-cc-solecki-subgroups-p0` gives
$s_\rho^{N}(P_0)=P_{<\alpha}$ for $N\in\{S_\alpha,D_\alpha,P_\alpha\}$.
{prf:ref}`cor-cc-basic-complexity` gives their properness
and their relative complexity classes
$\boldsymbol\Sigma^0_2$, $D(\boldsymbol\Pi^0_2)$, and
$\boldsymbol\Pi^0_3$ in $P_{<\alpha}$.
Consequently each has exact rank $\rho+1$.
{prf:ref}`thm-cc-complexity`(2a)–(2d) gives the stated
successor classes, apart from deciding the case of $S_\alpha$
when $n\geq1$. In that case write $\alpha=\delta+1$, so
$\delta\geq1$, and choose one child $u$ of the root; it has
level $\delta$. In {prf:ref}`lem-cc-proper`, prescribe arbitrary
values $y_i$ at the children $u_i$, and the identity at the
children of every other level-$\delta$ node. This gives a
continuous map

$$
 \Psi:G^{\mathbb N}\longrightarrow P_{<\delta}.
$$

Its support lies in the subtree below $u$. If $y$ converges,
all level-$\delta$ rows converge, and the root row has just one
possibly nonidentity entry, namely the limit of $y$. It is
therefore summable. Conversely, membership in $S_\alpha$
requires convergence of the row at $u$. Thus

$$
 \Psi^{-1}(S_\alpha)=\mathrm c(G).
$$

{prf:ref}`lem-cc-complexity-sequences` gives
$\mathrm c(G)\notin\boldsymbol\Sigma^0_3(G^{\mathbb N})$.
{prf:ref}`prop-cc-solecki-subgroups-p0` identifies
$P_{<\delta}=s_{\lambda+n-1}^{S_\alpha}(P_0)$.
Hence {prf:ref}`thm-cc-complexity`(2d), or directly
{prf:ref}`cor-cc-relativize`, excludes the global additive
alternative. The class of $S_\alpha$ is the asserted difference
class, including when $\delta$ is a limit.

For Item (1), let $\mu\leq\alpha$ be a positive limit.
{prf:ref}`prop-cc-solecki-subgroups-p0`, with
$N=P_{<\mu}$, gives

$$
 s_\xi^{P_{<\mu}}(P_0)=P_{<(1+\xi)}\quad(\xi\leq\mu).
$$

Properness of the earlier stages gives
exact rank $\mu$, and {prf:ref}`thm-cc-complexity`(1) gives
complexity $\boldsymbol\Pi^0_\mu$. Taking $\mu=\lambda$
proves Item (1), also when the root is higher than $\lambda$.
:::

(sec-cc-relative-lower-bounds)=
### Realisation in an arbitrary Polish target

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-main`.* Over an abelian base, the groups of {prf:ref}`thm-cc-complexityp`,
together with $P_{<\lambda}$ and closed subgroups, realise every index
in $\mathcal I_{\mathbb Z}$. We now remove the assumptions on the base.
To prove {prf:ref}`thm-cc-main` for an arbitrary nontrivial
Polish group $K$, choose $g\ne1_K$ and let
$A=\overline{\langle g\rangle}^{\,K}$. This is a nontrivial closed
abelian Polish group. Every abelian Polish group admits a compatible
complete invariant metric, so $A$ is CLI. Apply the construction to the nondiscrete
abelian group $A^{\mathbb N}$. The resulting subgroup embeds in
the closed subgroup $(A^{\mathbb N})^{\mathbb N}$ of
$(K^{\mathbb N})^{\mathbb N}\cong K^{\mathbb N}$.
All required upper bounds extend from a closed subspace, and all
lower bounds persist by restriction. The constructed complete
invariant metric also proves the CLI assertion.
:::

:::{prf:remark} Ranks and classes
:label: rem-cc-hjorth-ranks

For Solecki ranks alone, the existence of subgroups of every rank in
$K^{\mathbb N}$ also follows from a theorem of Hjorth: every
uncountable abelian Polish group has Polish subgroups of arbitrarily
high Borel complexity
(Introduction and Corollary 3.5 of {cite}`Hjorth2006`). Indeed,
$K^{\mathbb N}$ contains the uncountable abelian Polish group
$A^{\mathbb N}$ as a closed subgroup, and Solecki stages computed in a
closed subgroup containing $H$ agree with those computed in the
ambient group, by {prf:ref}`thm-cc-characterize-solecki`.
Moreover, if a Polish subgroup $H$ of a Polish group $G$ has Solecki
rank $\rho$ and $\alpha\leq\rho$, then $s_\alpha^H(G)$ has Solecki
rank exactly $\alpha$, again by the minimality in
{prf:ref}`thm-cc-characterize-solecki`. What
{prf:ref}`thm-cc-main` adds is the exact complexity class at
each rank, that is, every index in $\mathcal I_{\mathbb Z}$. Farah and
Solecki asked whether every uncountable Polish group contains
Polish subgroups of every prescribed rank, and noted that Hjorth's
theorem gives a positive answer for abelian groups
(Question 6.1, p. 540 of {cite}`FarahSolecki2006`). The groups
$K^{\mathbb N}$ contain uncountable closed abelian subgroups, so
{prf:ref}`thm-cc-main` does not bear on that question beyond the
abelian case.
:::

The use of an abelian base is needed for the bounded-variation
subgroup. The following example explains why it cannot simply be
dropped.

:::{prf:example} Bounded variation in a nonabelian group
:label: ex-cc-bv-nonabelian

Let $G=\prod_{i\geq1}\mathfrak S_3$, let $a=(12)$ and $b=(23)$,
and let $\ell_i$ be the weighted word length on $\mathfrak S_3$
assigning weights $\varepsilon_i=2^{-3i}$ to $a$ and
$\delta_i=2^{-i}$ to $b$. Then

$$
 L_G((g_i))=\sum_{i\geq1}\ell_i(g_i)
$$

is a compatible complete length on this compact group: each
$\ell_i$ is positive off the identity and bounded by $3\delta_i$.
Write $a_i,b_i$ for the elements supported in coordinate $i$.
Start each block at $(x,y)=(1_G,1_G)$, change $y$ to $b_i$,
and alternate $x$ between $1_G$ and $a_i$ for $2^{i+1}$
transitions while keeping $y=b_i$. Then $x=1_G$ again;
return $y$ to $1_G$ and proceed to the next block.
Both sequences tend to $1_G$, and
their variations are bounded by

$$
 \sum_i2^{i+1}\varepsilon_i<\infty,
 \qquad 2\sum_i\delta_i<\infty,
$$

respectively. At each internal transition, the increment of $xy$
is $b_i^{-1}a_i b_i$, whose length is at least $\delta_i$, because
any word representing $b^{-1}ab$ must use the letter $b$.
Thus the variation of $xy$ is at least
$\sum_i2^{i+1}\delta_i=\infty$.
:::

Recall that a (pseudo-)ultralength function on a group $H$ is a
(pseudo-)length function $L$ such that $L\left( hh^{\prime }\right) \leq
\max \left\{ L\left( h\right) ,L\left( h^{\prime }\right) \right\} $ for $h,h^{\prime }\in H$. A Polish group $G$ is non-Archimedean if and only if it
admits a compatible ultralength function (Theorem 2.4.1 of {cite}`Gao2009`). We now give the non-Archimedean realisation;
compare (Section 5 of {cite}`HKL1998`).

:::{prf:theorem}
:label: thm-cc-nonarch-cli-realization

Let $\xi\in\omega_1[1/2]$ and let $G$ be a nontrivial countable
discrete group. There exists a nonopen non-Archimedean CLI Polish subgroup
$N$ of $G^{\mathbb N}$ with
$\ell_{\boldsymbol\Delta}(G^{\mathbb N}/N)=\xi$.
:::

For this construction we may replace $G$ by any of its nontrivial
cyclic subgroups: the resulting ambient countable power is a closed
subgroup of the original target. Thus we may assume that $G$ is
abelian. Define $H:=G^{\mathbb N}$. This is a non-Archimedean CLI group. The
topology on $H$ is induced by the ultralength function

$$
L_{H}\left( \left( g_{n}\right) _{n\in \mathbb{N}}\right) =\exp \left( -\min
\left\{ n\in \mathbb{N}:g_{n}\neq 1_{G}\right\} \right) \text{.}
$$

Notice that the subgroup $\mathrm{c}\left( H\right) $ of $H^{\mathbb{N}}$ of
convergent sequences is a non-Archimedean CLI Polish subgroup of $H^{
\mathbb{N}}$ of complexity class $\boldsymbol{\Pi }_{3}^{0}$ with topology
induced by the ultralength function 

$$
L_{\infty }\left( \left( h_{n}\right) _{n\in \mathbb{N}}\right) =\max
\left\{ L_{H}\left( h_{n}\right) :n\in \mathbb{N}\right\} \text{.}
$$

The subgroup $\sigma \left( H\right) $ of $H^{\mathbb{N}}$ consisting of
sequences $\left( h_{n}\right) _{n\in \mathbb{N}}$ such that the sequence $\left( h_{n}\left( 1\right) \right) _{n\in \mathbb{N}}$ in $G$ is eventually
equal to $1_{G}$ is a non-Archimedean CLI Polish subgroup of $H^{\mathbb{
N}}$ of complexity class $\boldsymbol{\Sigma }_{2}^{0}$.
Its Polish topology is the product topology under the identification

$$
 \sigma(H)\cong G^{(\mathbb N)}\times
 G^{\mathbb N\times(\mathbb N\setminus\{1\})},
$$

where the countable group $G^{(\mathbb N)}$ of finite-support first
columns is discrete, and the second factor has its product topology.
The inclusion into $H^{\mathbb N}$ is continuous. This description
also proves completeness and the non-Archimedean and CLI properties.

Fix $\alpha <\omega _{1}$. We define by recursion on $\gamma \leq \alpha $ a
decreasing sequence $\left( F_{\gamma }\right) _{\gamma \leq\alpha }$ of
non-Archimedean Polish subgroups of $H^{I_{0}^{\alpha }}$. We also
recursively define, for $x\in F_{\gamma }$ and $\left( n;\beta \right) \in
I_{\leq\gamma}^{\alpha }$, the values $x\left( n;\beta \right) \in H$. We set $F_{0}=H^{I_{0}^{\alpha }}$. If $F_{\delta }$ has been defined for every $\delta <\gamma $, define $F_{<\gamma }=\bigcap_{\delta <\gamma }F_{\delta }$
. Let $F_{\gamma }$ contain those $x\in F_{<\gamma }$ such that, for every $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$, the sequence $\boldsymbol{
x}\left( n;\beta \right) :=\left( x\left( k,n;\gamma _{k},\beta \right)
\right) _{k\in \omega }$ is convergent in $H$. For $x\in F_{\gamma }$ and $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$, we define $x\left(
n;\beta \right) $ to be the limit of $\boldsymbol{x}\left( n;\beta \right) $
. Then we have that the non-Archimedean Polish group topology on $F_{\gamma
} $ is induced by the restriction of the continuous pseudo-ultralength
functions on $F_{\delta }$ for $\delta <\gamma $ together with the
pseudo-ultralength function

$$
L_{\gamma }^{\left( n;\beta \right) }\left( x\right) =L_{\infty }\left(
\boldsymbol{x}\left( n;\beta \right) \right)
$$

for $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$. This concludes the
recursive definition of the non-Archimedean Polish subgroups $F_{\gamma
} $ of $H^{I_{0}^{\alpha }}$ for $\gamma \leq \alpha $. Notice that in
particular $F_{\alpha }$ contains the elements $x\in F_{<\alpha }$ such that 
$\boldsymbol{x}\left( \alpha \right) :=\left( x\left( n,\alpha _{n}\right)
\right) _{n\in \mathbb{N}}$ belongs to $c\left( H\right) $. Define $Z_{\alpha }$ to contain those elements $x\in F_{<\alpha }$ such that $\boldsymbol{x}\left( \alpha \right) $ belongs to $\sigma \left( H\right) $.
Give $Z_\alpha$ its graph topology: it is identified with the
closed subgroup

$$
 \{(x,z)\in F_{<\alpha}\times\sigma(H):
                 \boldsymbol x(\alpha)=z\}.
$$

The top-row map is continuous into $H^{\mathbb N}$, so this is
indeed closed. The same closed-graph construction at each earlier
stage, using $\mathrm c(H)$ with its supremum ultralength, proves
inductively that all $F_\gamma$, $F_{<\gamma}$, and $Z_\alpha$
are non-Archimedean CLI Polish groups. Their Borel structures
are inherited from the leaf-coordinate space, by continuous
injectivity and the Lusin–Souslin theorem.
We obtain the following exact complexity statements.

:::{prf:theorem}
:label: thm-cc-complexitynap

Adopt the notations above. Suppose that $\alpha
=1+\lambda +n$ where $\lambda <\omega _{1}$ is either limit or zero and $n<\omega $.

1. If $n=0$ and $\lambda $ is limit, then $F_{<\lambda }$ has Solecki
   rank $\lambda $ and complexity class $\boldsymbol{\Pi }_{\lambda }^{0}$ in $H^{I_{0}^{\alpha }}$.
2. If $n=0$, then $Z_{1+\lambda }$ and $F_{1+\lambda }$ have Solecki rank
   $\lambda +1$ in $H^{I_{0}^{\alpha }}$, and complexity class 
   
   $\boldsymbol{
   \Sigma }_{1+\lambda +1}^{0}$
   
    and $\boldsymbol{\Pi }_{1+\lambda +2}^{0}$,
   respectively;
3. if $n\geq 1$, then $Z_{1+\lambda+n }$ and $F_{1+\lambda+n }$ have Solecki
   rank $\lambda +n+1$ in $H^{I_{0}^{\alpha }}$, and complexity class 
   
   $D(
   \boldsymbol{\Pi }_{1+\lambda +n+1}^{0})$
   
    and 
   
   $\boldsymbol{\Pi }_{1+\lambda
   +n+2}^{0}$
   
   , respectively.

:::

:::{prf:proof}

Use the summable construction $S_\alpha$ over the abelian base
$H$ and the same length $L_H$. Summability forces all but
finitely many first coordinates of the root row to be the identity,
since each nonidentity first coordinate contributes $e^{-1}$.
Consequently

$$
 S_\alpha\subseteq Z_\alpha\subseteq F_{<\alpha},
 \qquad F_\gamma=P_\gamma\quad(\gamma\leq\alpha).
$$

The latter equalities hold also topologically. Monotonicity in
the generating subgroup and
{prf:ref}`prop-cc-solecki-subgroups-p0` give

$$
 F_{<(1+\xi)}\subseteq s_\xi^{Z_\alpha}(F_0)
                  \quad(1+\xi\leq\alpha).
$$

For the reverse inclusion, argue by induction. At a successor step
put $\gamma=1+\eta<\alpha$. The subgroup $F_\gamma$ is
$\boldsymbol\Pi^0_3$ in $F_{<\gamma}$, by the Cauchy criterion
for its countably many rows, and contains $Z_\alpha$. Minimality
of the first Solecki subgroup therefore puts the next stage in
$F_\gamma=F_{<(\gamma+1)}$. At limits take intersections;
at stage zero use the density of $S_\alpha$ in $F_0$. We have proved

$$
 s_\xi^{Z_\alpha}(F_0)=F_{<(1+\xi)}
                  \quad(1+\xi\leq\alpha).
$$

Thus the required density and interior stage identities follow from
the finite-child closure argument for $S_\alpha$.
The identical sandwich argument applies to $F_\alpha$ and, at
a positive limit $\mu\leq\alpha$, to $F_{<\mu}$.

The root insertion map of {prf:ref}`lem-cc-proper` is a continuous
right inverse of the top-row map into $H^{\mathbb N}$. It
therefore transfers the relative complexity classes of
$\sigma(H)$ and $\mathrm c(H)$ to $Z_\alpha$ and $F_\alpha$
inside $F_{<\alpha}$. The former is a dense proper
$\boldsymbol\Sigma^0_2$ subgroup: a union over $N$ of the closed
conditions $h_i(1)=1_G$ for $i\geq N$; it is not
$\boldsymbol\Pi^0_2$, since a dense $G_\delta$ subgroup would
be the whole group. The latter has exact class
$\boldsymbol\Pi^0_3$ by {prf:ref}`lem-cc-complexity-sequences`.
Writing $\alpha=1+\rho$, the displayed stage identity and these
proper relative classes give exact rank $\rho+1$. The
non-Archimedean cases of {prf:ref}`thm-cc-complexity`
give Items (2)–(3). At a positive limit, the preceding stage
identity and properness give exact rank $\lambda$ and class
$\boldsymbol\Pi^0_\lambda$, proving Item (1).
:::

:::{prf:proof}
*Proof of {prf:ref}`thm-cc-nonarch-cli-realization`.* {prf:ref}`thm-cc-complexitynap` proves {prf:ref}`thm-cc-nonarch-cli-realization`, since
a countable power of $H$ is isomorphic to $G^{\mathbb N}$.
:::
