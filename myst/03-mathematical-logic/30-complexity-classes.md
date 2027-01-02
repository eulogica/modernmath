(sec-complexity-classes)=
# Complexity classes of Polish subgroups

Which Borel complexity classes occur for Polish subgroups, and how is the
class reflected in the intrinsic topology? The Solecki rank of a Polish
subgroup determines the least multiplicative class containing it
({prf:ref}`thm-cc-solecki-minimality` and {prf:ref}`thm-farah-solecki`). At a
successor rank three complexity classes remain possible, an additive, a
difference, and a multiplicative one, and the classification decides among them by examining
the subgroup inside its last two Solecki subgroups. The classes that occur form
a single increasing scale, which is indexed by fractional ordinals: each nonopen Polish
subgroup receives one fractional index, its Borel index, which records its complexity
class and its Solecki rank.

Listed rank by rank, the possible complexity classes of nonopen Polish
subgroups form one increasing sequence of cumulative classes:
$\boldsymbol{\Pi}^0_{1+\lambda}$ at a rank $\lambda$ that is zero or a limit,
followed at the rank $\lambda+1$ by $\boldsymbol{\Sigma}^0_{1+\lambda+1}$,
$D(\boldsymbol{\Pi}^0_{1+\lambda+1})$, and $\boldsymbol{\Pi}^0_{1+\lambda+2}$.
At a rank $\sigma+1$ with $\sigma$ a successor the additive class
$\boldsymbol{\Sigma}^0_{1+\sigma+1}$ is not comparable with the multiplicative
class $\boldsymbol{\Pi}^0_{1+\sigma+1}$ of the rank $\sigma$, so the sequence
continues there with the union of the two, then with
$D(\boldsymbol{\Pi}^0_{1+\sigma+1})$ and $\boldsymbol{\Pi}^0_{1+\sigma+2}$. To
index this sequence, one uses fractional ordinals
and cumulative pointclasses: an ordinal for each
multiplicative class, a half-stage value $\alpha+\tfrac12$, and a formal
symbol $\varepsilon$ to place the remaining classes just before or just after a
half-stage value.

:::{prf:definition} Fractional indices and the Borel index
:label: def-cc-fractional-classes

The ordered set $\omega_1[1/2]$ contains $\alpha$ and $\alpha+1/2$ for every
$\alpha<\omega_1$, with $\alpha<\alpha+\tfrac12<\alpha+1$. The ordered set
$\omega_1^{\mathrm{Ph}}$ contains $\omega_1[1/2]$ and also
$\alpha+1/2+\varepsilon$ for every $\alpha<\omega_1$ and
$\sigma+1/2-\varepsilon$ for every countable successor $\sigma$. Thus, for
$\lambda$ zero or a countable limit and $\sigma$ a countable successor,

$$
\lambda<\lambda+\tfrac12<\lambda+\tfrac12+\varepsilon<\lambda+1,\qquad
\sigma<\sigma+\tfrac12-\varepsilon<\sigma+\tfrac12<\sigma+\tfrac12+\varepsilon<\sigma+1.
$$

The indices are the *ordinals* $\alpha$, the *half-stage* values
$\alpha+\tfrac12$, the *upper fractional* values
$\alpha+\tfrac12+\varepsilon$, and the *lower fractional* values
$\sigma+\tfrac12-\varepsilon$, $\sigma$ a successor. These are formal symbols,
not ordinal fractions or real perturbations; the
symbol $\varepsilon$ occurs only as part of them. Addition on the left by a
countable ordinal $\beta$ is extended by
$\beta+(\alpha+\tfrac12)=(\beta+\alpha)+\tfrac12$ and
$\beta+(\alpha+\tfrac12\pm\varepsilon)=(\beta+\alpha)+\tfrac12\pm\varepsilon$
whenever the symbols are defined. To each $\xi\in\omega_1^{\mathrm{Ph}}$ is
assigned a *cumulative pointclass* $\Gamma_\xi$ by the table of
fractional indices below, where a union of pointclasses means membership in
either pointclass, not a union of two sets. The family $(\Gamma_\xi)_\xi$ is
increasing. The *Borel index* of a Borel subset $A$ of a Polish space $X$
is

$$
\ell_{\boldsymbol\Delta}(A;X)=\min\{\xi\in\omega_1^{\mathrm{Ph}}:A\in\Gamma_\xi(X)\},
$$

so that $\ell_{\boldsymbol\Delta}(A;X)\leq\xi$ exactly when $A\in\Gamma_\xi(X)$; it is also
called the *Borel class* of $A$ in $X$. For every successor $\sigma$ the pointclasses
$\Gamma_{\sigma+1/2}$ and $\Gamma_{\sigma+1/2+\varepsilon}$ are equal, so the upper fractional
value $\sigma+\tfrac12+\varepsilon$ is never a least index, and the Borel index belongs to

$$
\omega_1^{\boldsymbol\Delta}=\omega_1^{\mathrm{Ph}}\setminus
\{\sigma+\tfrac12+\varepsilon:\sigma<\omega_1\text{ a successor}\}.
$$

For a Polish subgroup $H$ of a Polish group $G$ one writes
$\ell_{\boldsymbol\Delta}(G/H)=\ell_{\boldsymbol\Delta}(H;G)$, with no
normality assumption. Finally,

$$
\mathcal I_{\mathbb Z}=\omega_1[1/2]\cup
\{\lambda+\tfrac12+\varepsilon:\lambda<\omega_1\text{ zero or a limit}\},\qquad
\mathcal I_{\mathrm B}=\omega_1^{\boldsymbol\Delta}\setminus
\{\lambda:0<\lambda<\omega_1\text{ a limit}\}.
$$
:::

:::{table} Fractional indices: $\lambda$ is zero or a countable limit, and $\sigma$ is a countable successor. The last column gives the complexity class of a nonopen Polish subgroup of Borel index $\xi$, by {prf:ref}`thm-cc-polish-subgroup-classification`.
:name: tab-fractional-classes

| Index $\xi$ | Cumulative pointclass $\Gamma_\xi$ | Exact nonselfdual class |
|---|---|---|
| $\lambda$ | $\boldsymbol\Pi^0_{1+\lambda}$ | $\boldsymbol\Pi^0_{1+\lambda}$ |
| $\sigma$ | $\boldsymbol\Pi^0_{1+\sigma+1}$ | $\boldsymbol\Pi^0_{1+\sigma+1}$ |
| $\lambda+1/2$ | $\boldsymbol\Sigma^0_{1+\lambda+1}$ | $\boldsymbol\Sigma^0_{1+\lambda+1}$ |
| $\lambda+1/2+\varepsilon$ | $D(\boldsymbol\Pi^0_{1+\lambda+1})$ | $D(\boldsymbol\Pi^0_{1+\lambda+1})$ |
| $\sigma+1/2-\varepsilon$ | $\boldsymbol\Pi^0_{1+\sigma+1}\cup\boldsymbol\Sigma^0_{1+\sigma+1}$ | $\boldsymbol\Sigma^0_{1+\sigma+1}$ |
| $\sigma+1/2$ | $D(\boldsymbol\Pi^0_{1+\sigma+1})$ | $D(\boldsymbol\Pi^0_{1+\sigma+1})$ |
| $\sigma+1/2+\varepsilon$ | $D(\boldsymbol\Pi^0_{1+\sigma+1})$ | never a least index |
:::

The cumulative class at $\sigma+1/2-\varepsilon$ is selfdual, so the Borel index must be
distinguished from the complexity class: the sets whose least index is $\sigma+1/2-\varepsilon$
are exactly the $\boldsymbol\Sigma^0_{1+\sigma+1}$ sets that are not
$\boldsymbol\Pi^0_{1+\sigma+1}$. For arbitrary Borel sets a least index alone need not determine
a nonselfdual complexity class; for Polish subgroups it does, by
{prf:ref}`thm-cc-polish-subgroup-classification`. For example, the complexity classes
$\boldsymbol{\Sigma}^0_3$ and $D(\boldsymbol{\Pi}^0_3)$ correspond to the indices
$1+1/2-\varepsilon$ and $1+1/2$, and for a positive countable limit $\lambda$ the class
$D(\boldsymbol{\Pi}^0_{\lambda+1})$ corresponds to $\lambda+1/2+\varepsilon$. For every
$\xi\in\omega_1^{\mathrm{Ph}}$, the coset relation $E_H^G$ of a Polish subgroup $H$ of $G$ is
potentially $\Gamma_\xi$ ({prf:ref}`def-cc-potential-complexity`) exactly when
$\ell_{\boldsymbol\Delta}(G/H)\leq\xi$ (compare {prf:ref}`thm-cc-potential-coset`).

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

Suppose that $G$ is a Polish group, and $H$ is a Polish subgroup of $G$. For a complexity class
$\Gamma$, we define $\Gamma (G)|_{H}$ to be the collection of sets of the form $A\cap H$ for
$A\in \Gamma (G)$. In the statements and proofs, we adopt the Vaught transform notation in
reference to the left translation action $h\cdot x=hx$ of $H$ on $G$. This is a separate action
from the right translation action used to represent the left-coset relation $E_H^G$. The
subgroup calculations here use the indicated left action. Every subgroup containing $H$ is
invariant under both actions, so the convention does not change the subgroup relativisation or
canonical approximation statements.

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
For $\alpha\leq\rho$, one has

$$
\boldsymbol{\Sigma }_{1}^{0}\left( s_{\alpha }^{H}(G)\right)
\subseteq \boldsymbol{\Sigma }_{1+\alpha }^{0}(G)|_{s_{\alpha }^{H}(G)}.
$$

This inclusion is given here without proof.

For $\alpha>\rho$, we have $s_\alpha^H(G)=H=s_\rho^H(G)$,
so the same inclusion follows from its case $\rho$ and monotonicity
of the Borel hierarchy. By taking complements, we have that $\boldsymbol{\Pi }_{1}^{0}\left( s_{\alpha
}^{H}(G)\right) \subseteq \boldsymbol{\Pi }_{1+\alpha }^{0}(G)|_{s_{\alpha
}^{H}(G)}$. This is the case $\beta =0$ of the statement above. The rest
follows by induction on $\beta$.
:::

:::{prf:lemma}
:label: lem-cc-relativize

Suppose that $G$ is a Polish group, $H$ is a
Polish subgroup of $G$, $\alpha ,\beta <\omega _{1}$, and $U\subseteq H$
is open in $H$. If $A\in \boldsymbol{\Sigma }_{1+\alpha +\beta }^{0}(G)$ and
$B\in \boldsymbol{\Pi }_{1+\alpha +\beta }^{0}(G)$, then $A^{\Delta U}\cap
s_{\alpha }^{H}(G)\in \boldsymbol{\Sigma }_{1+\beta }^{0}\left( s_{\alpha
}^{H}(G)\right)$, and $B^{\ast U}\cap s_{\alpha }^{H}(G)\in \boldsymbol{\Pi
}_{1+\beta }^{0}\left( s_{\alpha }^{H}(G)\right)$.
:::

:::{prf:proof}
Put $\rho=\operatorname{rank}_{\mathrm{Sol}}(H,G)$ and first suppose
$\alpha\leq\rho$. When $\beta =0$, the assertion about $A$ is given here without
proof. The assertion about $B$
follows by taking complements. This concludes the proof when $\beta =0$. The
case of an arbitrary $\beta$ is established by induction on $\beta$ using
the properties of the Vaught transform.
If $\alpha>\rho$, then $s_\alpha^H(G)=H$. For any Borel $A\subseteq G$,
choose open $O\subseteq H$ such that $(A\cap H)\mathbin\triangle O$
is meager in $H$. Left translation gives
$A^{\Delta U}\cap H=U^{-1}O$, which is open in $H$.
The dual transform of $B$ is closed, by complements. These stronger
conclusions prove all the asserted bounds beyond $\rho$.
:::

:::{prf:corollary}
:label: cor-cc-relativize

Suppose that $G$ is a Polish group, $H$ is a
Polish subgroup of $G$, and $\alpha ,\beta <\omega _{1}$. Let $L$ be a
Borel subgroup of $G$ containing $H$. If $L\in \boldsymbol{\Sigma }
_{1+\alpha +\beta }^{0}(G)$, then $L\cap s_{\alpha }^{H}(G)\in \boldsymbol{
\Sigma }_{1+\beta }^{0}\left( s_{\alpha }^{H}(G)\right)$. If $L\in
\boldsymbol{\Pi }_{1+\alpha +\beta }^{0}(G)$, then $L\cap s_{\alpha
}^{H}(G)\in \boldsymbol{\Pi }_{1+\beta }^{0}\left( s_{\alpha }^{H}(G)\right)$. If $L\in D(\boldsymbol{\Pi }_{1+\alpha +\beta }^{0})\left( G\right)$,
then $L\cap s_{\alpha }^{H}(G)\in D(\boldsymbol{\Pi }_{1+\beta }^{0})\left(
s_{\alpha }^{H}(G)\right)$.
:::

:::{prf:proof}
Observe that $L=L^{\ast H}=L^{\Delta H}$. Thus, the first two assertions
follow immediately from {prf:ref}`lem-cc-relativize`. If $L=A\cap B$ where $A$ is $\boldsymbol{\Sigma }_{1+\alpha+\beta}^{0}$ in $G$ and $B$ is $\boldsymbol{\Pi }_{1+\alpha+\beta}^{0}$ in $G$, then we have that $L\cap
s_{\alpha }^{H}(G)=A^{\Delta H}\cap B^{\ast H}\cap s_{\alpha }^{H}(G)$ where
$A^{\Delta H}\cap s_{\alpha }^{H}(G)\in \boldsymbol{\Sigma }_{1+\beta
}^{0}\left( s_{\alpha }^{H}(G)\right)$ and $B^{\ast H}\cap s_{\alpha
}^{H}(G)\in \boldsymbol{\Pi }_{1+\beta }^{0}\left( s_{\alpha }^{H}(G)\right)$ by {prf:ref}`lem-cc-relativize`. Hence, $L\cap s_{\alpha }^{H}(G)\in D(
\boldsymbol{\Pi }_{1+\beta }^{0})\left( s_{\alpha }^{H}(G)\right)$.
:::

Recall that, by {prf:ref}`prop-cc-fs-reduce`, if $\alpha$ is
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
The subgroup $s_\alpha^H(G)$ belongs to
$\boldsymbol\Pi^0_{1+\alpha+1}(G)$ when
$\alpha\leq\rho=\operatorname{rank}_{\mathrm{Sol}}(H,G)$; this is given here without proof.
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

1. If $L\in \boldsymbol{\Pi }_{3}^{0}\left( s_{\alpha }^{H}(G)\right)$,
   then $L\in \boldsymbol{\Pi }_{1+\alpha +2}^{0}(G)$.
2. If $L\in D(\boldsymbol{\Pi }_{2}^{0})(s_{\alpha }^{H}(G))$, then $L\in
   D(\boldsymbol{\Pi }_{1+\alpha +1}^{0})(G)$.
3. If $L\in \boldsymbol{\Sigma }_{2}^{0}\left( s_{\alpha }^{H}(G)\right)$
   and $\alpha$ is either zero or limit, then $L\in \boldsymbol{\Sigma }
   _{1+\alpha +1}^{0}(G)$.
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

When $\alpha$ is either zero or limit, we have by {prf:ref}`thm-cc-characterize-solecki` and {prf:ref}`prop-cc-fs-reduce`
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

Suppose that, for every $k\in \omega$, $G_{k}$ is a
Polish group and $H_{k}$ is a subgroup of $G_{k}$. Define $G=\prod_{k\in
\omega }G_{k}$ and $H=\prod_{k\in \omega }H_{k}$. Assume that, for every $k\in \omega$, $H_{k}$ is $\boldsymbol{\Pi }_{\alpha }^{0}$ in $G_{k}$, and
for every $\beta <\alpha$ there exist infinitely many $k\in \omega$ such
that $H_{k}$ is not $\boldsymbol{\Pi }_{\beta }^{0}$ in $G_{k}$. Assume $\alpha\geq2$. Then $\boldsymbol{\Pi }_{\alpha }^{0}$ is the complexity class of $H$ in $G$.
:::

:::{prf:proof}
We first explain the zero-dimensional parametrisation used to apply the
completeness theorem for Borel classes in zero-dimensional Polish spaces. Every nonempty Polish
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

Suppose that, for every $k\in \omega$, $G_{k}$ is a
Polish group, $H_{k}$ is a Polish subgroup of $G_{k}$, and $0<\alpha
<\omega _{1}$. Define $G=\prod_{k\in \omega }G_{k}$ and $H=\prod_{k\in
\omega }H_{k}$. If $H_{k}$ has Solecki rank $\alpha$ in $G_{k}$ for every $k\in \omega$, then $\boldsymbol{\Pi }_{1+\alpha +1}^{0}$ is the complexity
class of $H$ in $G$ if $\alpha$ is a successor ordinal, and $\boldsymbol{
\Pi }_{1+\alpha }^{0}$ is the complexity class of $H$ in $G$ if $\alpha$ is
a nonzero limit ordinal.
:::

:::{prf:proof}
Define $\lambda =1+\alpha +1$ if $\alpha$ is a successor ordinal, and $\lambda =1+\alpha$ if $\alpha$ is a nonzero limit ordinal. By
{prf:ref}`thm-cc-characterize-solecki` and, in the limit case,
{prf:ref}`prop-cc-fs-reduce`, for every $k\in \omega$, $H_{k}$
is $\boldsymbol{\Pi }_{\lambda }^{0}$ but not $\boldsymbol{\Pi }_{\beta
}^{0}$ for $\beta <\lambda$ in $G_{k}$. Therefore, by {prf:ref}`lem-cc-product`, $\boldsymbol{\Pi }_{\lambda }^{0}$ is the complexity of $H$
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
non-Archimedean subgroups ({prf:ref}`thm-hkl-nonarchimedean`), the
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

:::{prf:proof}
Since $H$ is a Polish $\boldsymbol{\Pi}^0_3$ subgroup,
{prf:ref}`thm-cc-characterize-solecki` gives $H=s_1^H(G)$. The description of the first
Solecki subgroup of an arbitrary
Polish subgroup in [](#sec-cc-solecki) then shows that, for a basis $(W_n)$ of open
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

The multiplicative hypothesis cannot be omitted: a
$\boldsymbol\Sigma^0_3$ Polish subgroup need not be
$D(\boldsymbol\Pi^0_2)$ ({prf:ref}`cor-cc-additive-counterexample`).
For ranges of injective operators between separable Fréchet spaces,
the $\boldsymbol\Delta^0_3$ implication is the case $\alpha=1$ of
{prf:ref}`thm-bdp-restrictions`(3). The present proposition applies without a
linear structure.

:::{prf:proposition}
:label: prop-cc-delta03

Let $H$ be a Polish subgroup of a Polish group $G$. If $H$ is both
$\boldsymbol{\Sigma}^0_3$ and $\boldsymbol{\Pi}^0_3$ in $G$, then
$H\in D(\boldsymbol{\Pi}^0_2)(G)$: it is the intersection of an $F_\sigma$
set and a $G_\delta$ set. The hypothesis that $H$ is $\boldsymbol{\Pi}^0_3$
cannot be dropped: there is a Banach subspace of $\ell_2$ that is
$\boldsymbol{\Sigma}^0_3$ but not $\boldsymbol{\Pi}^0_3$, and hence not the
intersection of an $F_\sigma$ set and a $G_\delta$ set.
:::

:::{prf:proof}
The first assertion is the last part of {prf:ref}`prop-cc-pi3-local`,
and the example is {prf:ref}`cor-cc-additive-counterexample`.
:::

For ranges of continuous linear maps between separable Fréchet spaces the
first assertion already follows from {prf:ref}`thm-bdp-restrictions`; its consequence for coefficient
spaces of Schauder bases is {prf:ref}`cor-cc-coefficient-spaces`.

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
the section is $F_k^{-1}x$, and off $H$ it is empty. The Vaught-transform bound gives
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

:::{prf:proof}
Fix a countable open basis $\left\{ V_{j}:j\in \omega \right\}$ for $H$.
Since $H\in\boldsymbol\Pi^0_{1+\lambda+n+1}(G)$,
{prf:ref}`thm-cc-characterize-solecki` gives

$$
H=s_{\lambda +n}^{H}(G)=s_{1}^{H}\left( s_{\lambda +n-1}^{H}(G)\right) \in
\boldsymbol{\Pi }_{3}^{0}\left( s_{\lambda +n-1}^{H}(G)\right) \text{.}
$$

Furthermore, we can write $H=\bigcup_{k\in \omega }F_{k}$ where $F_{k}$ is $\boldsymbol{\Pi }_{1+\lambda +n}^{0}$ in $G$ for every $k\in \omega$. Thus,
we have that $H=\bigcup_{k,\ell \in \omega }F_{k}^{\ast V_{\ell }}$, where $F_{k}^{\ast V_{\ell }}\in \boldsymbol{\Pi }_{2}^{0}\left( s_{\lambda
+n-1}^{H}(G)\right)$ by {prf:ref}`lem-cc-relativize`. Thus, we have that $H\in \boldsymbol{\Sigma }_{3}^{0}\left( s_{\lambda +n-1}^{H}(G)\right)$.
Hence, by {prf:ref}`prop-cc-pi3-local` we have that $H\in D(
\boldsymbol{\Pi }_{2}^{0})\left( s_{\lambda +n-1}^{H}(G)\right)$.
Furthermore, $D(\boldsymbol{\Pi }_{2}^{0})\left( s_{\lambda
+n-1}^{H}(G)\right)$ is contained in $D(\boldsymbol{\Pi }_{1+\lambda
+n}^{0})(G)$ by {prf:ref}`lem-cc-unrelativize-subgroup`, concluding the
proof.
:::

For ranges of injective operators between separable Fréchet spaces,
{prf:ref}`lem-cc-delta-complexity2` is contained in
{prf:ref}`thm-bdp-restrictions`(3).

(sec-cc-nonarch-base)=
### The non-Archimedean base case

:::{prf:theorem} Collapse for non-Archimedean subgroups
:label: thm-hkl-nonarchimedean

Let $H$ be a Polish subgroup of a Polish group $G$ whose Polish group topology
is non-Archimedean, and let $\lambda<\omega_1$ be zero or a limit ordinal. If
$H\in\boldsymbol{\Sigma}^0_{1+\lambda+2}(G)$, then
$H\in\boldsymbol{\Sigma}^0_{1+\lambda+1}(G)$.
:::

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

The collapse of {prf:ref}`thm-hkl-nonarchimedean` uses the non-Archimedean topology on $H$
itself.

For orbit relations of Polish spaces of closed subgroups of
$S_\infty$, the potential classes collapse in the same way.

(sec-cc-rank-classification)=
### The classification by Solecki rank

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
We prove the corresponding exact pointclass statements in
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

For non-Archimedean $H$, {prf:ref}`thm-hkl-nonarchimedean`, applied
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
between the two alternatives in that case. The upper bounds in
{prf:ref}`thm-cc-polish-subgroup-classification` and {prf:ref}`thm-cc-classifiable-classes`
follow from the theorem; the realisations are constructed in
[](#sec-cc-existence) and in [](#sec-operator-ranges).

:::{prf:remark} Conditions that cannot be simplified
:label: rem-cc-earlier-formulations

Several conditions of this section and the next cannot be replaced by simpler ones.

1.  That $E_H^G$ is potentially
   $\boldsymbol\Sigma^0_2$ is not equivalent to $H\in D(\boldsymbol\Pi^0_2)(G)$.
   The criterion is {prf:ref}`thm-cc-polishable-complexity`(2),
   and {prf:ref}`ex-cc-bv` shows that the two conditions differ.
2.  A $\boldsymbol\Sigma^0_3$
   Polish subgroup need not be $D(\boldsymbol\Pi^0_2)$,
   by
   {prf:ref}`cor-cc-additive-counterexample`;
   {prf:ref}`prop-cc-pi3-local` proves that it is under the additional
   hypothesis $H\in\boldsymbol\Pi^0_3(G)$.
3. The additive alternative in Item (2d) cannot be omitted, since
   {prf:ref}`cor-cc-additive-counterexample` exhibits a subgroup for which it
   holds. The two-stage test in Item (2d) decides the
   alternative between the additive and the difference class.
4.  These points apply to abelian groups as well: the classification needs the additive classes in
   {prf:ref}`thm-cc-polish-subgroup-classification`, and the criterion for
   potentially $\boldsymbol\Sigma^0_2$ coset relations is that of
   {prf:ref}`thm-cc-polishable-complexity`(2).
5.  In a countable product, factors of rank zero have to be treated separately
   ({prf:ref}`rem-cc-rank-zero-products`).
6.  By {prf:ref}`thm-cc-complexityp`, the complexity class of $S_{1+\lambda+n}$ is the
   additive one for $n=0$, but the difference class for $n\geq1$.
7. The Banach tree spaces of [](#sec-cc-tree-spaces) require both
   defining $c_0$ conditions at limit stages:
   {prf:ref}`ex-cc-banach-limit` shows that convergence of the top row
   alone does not characterise the space at the first limit stage.
:::

:::{prf:theorem}
:label: thm-cc-solecki-rank-classes

Let $H$ be a nonopen Polish subgroup of a Polish group $G$, with Solecki rank
$\rho=\lambda+n$, where $\lambda$ is zero or a countable limit and $n<\omega$.

1. If $n=0$, that is, if $\rho$ is zero or a limit, the complexity class of
   $H$ is $\boldsymbol{\Pi}^0_{1+\rho}$.
2. If $n\geq1$, that is, if $\rho$ is a successor, the complexity class of
   $H$ is one of $\boldsymbol{\Sigma}^0_{1+\rho}$, $D(\boldsymbol{\Pi}^0_{1+\rho})$,
   and $\boldsymbol{\Pi}^0_{1+\rho+1}$. Put $S=s^H_{\rho-1}(G)$, with its own
   Polish group topology. The complexity class of $H$ is
   $\boldsymbol{\Pi}^0_{1+\rho+1}$ if $H\notin D(\boldsymbol{\Pi}^0_2)(S)$. If
   $H\in D(\boldsymbol{\Pi}^0_2)(S)$, it is $\boldsymbol{\Sigma}^0_{1+\rho}$ if
   $H\in\boldsymbol{\Sigma}^0_2(S)$ and, when $n\geq2$, also
   $H\in\boldsymbol{\Sigma}^0_3(s^H_{\rho-2}(G))$; otherwise it is
   $D(\boldsymbol{\Pi}^0_{1+\rho})$.

If the Polish group $H$ is non-Archimedean, the class
$\boldsymbol{\Sigma}^0_{1+\rho}$ does not occur when $n\geq2$, and the class
$D(\boldsymbol{\Pi}^0_{1+\rho})$ does not occur when $n=1$.
:::

:::{prf:proof}
Read {prf:ref}`thm-cc-complexity` through the table of fractional indices,
with $\alpha=\rho$ and $\delta=\rho-1$, so that $1+\delta+1=1+\rho$ and, when
$n=1$, $1+\lambda+1=1+\rho$. In case (1) the class is
$\boldsymbol{\Pi}^0_{1+\lambda}=\boldsymbol{\Pi}^0_{1+\rho}$, and in
case (2a) it is $\boldsymbol{\Pi}^0_{1+\rho+1}$. In case (2b) the index is
$\lambda+1/2+\varepsilon$ or $\delta+1/2$, and the class is
$D(\boldsymbol{\Pi}^0_{1+\rho})$. In case (2c), and in the first alternative
of case (2d), the index is $\lambda+1/2$ or $\delta+1/2-\varepsilon$, and the
class is $\boldsymbol{\Sigma}^0_{1+\rho}$; in the second alternative of
case (2d) it is $D(\boldsymbol{\Pi}^0_{1+\rho})$. The last assertion is the
final sentence of {prf:ref}`thm-cc-complexity`.
:::

When $n\geq2$, that is, when $\rho-1$ is a successor, the condition at the
earlier stage decides the alternative on its own.

:::{prf:corollary} The two-stage test
:label: cor-cc-two-stage-test

Let $H$ be a nonopen Polish subgroup of a Polish group $G$ whose Solecki rank
$\rho$ is a successor with $\rho-1$ a successor. Then the complexity class of
$H$ is $\boldsymbol{\Sigma}^0_{1+\rho}$ if and only if
$H\in\boldsymbol{\Sigma}^0_3\bigl(s^H_{\rho-2}(G)\bigr)$, and in this case
$H\in\boldsymbol{\Sigma}^0_2\bigl(s^H_{\rho-1}(G)\bigr)$.
:::

:::{prf:proof}
Put $\beta=1+\rho$ and $T=s^H_{\rho-2}(G)$, so that
$1+(\rho-2)+2=1+(\rho-1)+1=\beta$. If $H\in\boldsymbol{\Sigma}^0_\beta(G)$,
{prf:ref}`cor-cc-relativize`, applied with $L=H$ at the stages $\rho-2$
and $\rho-1$, gives $H\in\boldsymbol{\Sigma}^0_3(T)$ and
$H\in\boldsymbol{\Sigma}^0_2\bigl(s^H_{\rho-1}(G)\bigr)$. Conversely, if
$H\in\boldsymbol{\Sigma}^0_3(T)$, {prf:ref}`lem-cc-unrelativize` gives
$A\in\boldsymbol{\Sigma}^0_\beta(G)$ with $H=A\cap T$, and
$T\in\boldsymbol{\Pi}^0_{\beta-1}(G)\subseteq\boldsymbol{\Sigma}^0_\beta(G)$
by {prf:ref}`thm-cc-characterize-solecki`, so
$H\in\boldsymbol{\Sigma}^0_\beta(G)$. Finally, $H\notin\boldsymbol{\Pi}^0_\beta(G)$:
otherwise $H$ would be the smallest $\boldsymbol{\Pi}^0_{1+(\rho-1)+1}$
subgroup of $G$ containing $H$, so $s^H_{\rho-1}(G)=H$ by
{prf:ref}`thm-cc-characterize-solecki`, and the Solecki rank of $H$ would be
at most $\rho-1$. Hence the complexity class of $H$ is
$\boldsymbol{\Sigma}^0_\beta$ exactly when $H\in\boldsymbol{\Sigma}^0_\beta(G)$,
that is, exactly when $H\in\boldsymbol{\Sigma}^0_3(T)$.
:::

Together, {prf:ref}`thm-cc-solecki-rank-classes` and {prf:ref}`cor-cc-two-stage-test` give the
classification in the following form: at a successor rank $\rho$ the class is
$\boldsymbol{\Pi}^0_{1+\rho+1}$ unless $H\in D(\boldsymbol{\Pi}^0_2)(S)$; it is
$\boldsymbol{\Sigma}^0_{1+\rho}$ if and only if $H\in\boldsymbol{\Sigma}^0_2(S)$ when $\rho-1$
is zero or a limit, and if and only if $H\in\boldsymbol{\Sigma}^0_3(s^H_{\rho-2}(G))$ when
$\rho-1$ is a successor. In the second case relative $\boldsymbol{\Sigma}^0_2$ membership in $S$
leaves both alternatives open, and both occur: the summable sequence groups of
{prf:ref}`thm-cc-complexityp`(3) have the difference class, and the operator ranges of
{prf:ref}`thm-cc-successor-additive` have the additive class. So the two-stage test cannot be
shortened.

(sec-cc-coset-maps)=
## Coset maps and canonical approximations

Potential complexity translates Borel reductions of coset relations
into bounds for the subgroups themselves. The first consequence
requires only an injection of coset spaces; preservation of an
individual canonical stage requires more structure.

:::{prf:corollary} Coset injections and bijections
:label: cor-cc-coset-bijection

Let $G,H$ be Polish groups and let $N\leq G$, $M\leq H$ be
Polish subgroups. Suppose that a Borel function $f:G\to H$
induces an injection

$$
 \overline f:G/N\longrightarrow H/M,
 \qquad gN\longmapsto f(g)M.
$$

Then, for every $1\leq\alpha<\omega_1$ and

$$
 \Gamma\in
 \{\boldsymbol{\Sigma}^0_\alpha,\boldsymbol{\Pi}^0_\alpha,
 D(\boldsymbol{\Pi}^0_\alpha)\},
$$

one has

$$
 M\in\Gamma(H)
 \quad\Longrightarrow\quad N\in\Gamma(G).
$$

In particular, if $\overline f$ is bijective, then

$$
 N\in\Gamma(G)
 \quad\Longleftrightarrow\quad M\in\Gamma(H).
$$
:::

:::{prf:proof}
Put $E=E_N^G$ and $F=E_M^H$. The injection hypothesis means
exactly that $f$ is a Borel reduction from $E$ to $F$.
If $M\in\Gamma(H)$, then
$F\in\Gamma(H^2)$ by continuity of
$(u,v)\mapsto u^{-1}v$. Hence $E$ is potentially
$\Gamma$, and {prf:ref}`thm-cc-polishable-complexity` gives
$N\in\Gamma(G)$.

Now suppose that $\overline f$ is bijective, so the range of
$f$ meets every $F$-class. The relation $E$ is idealistic,
since it is the orbit relation of the continuous action
$n\cdot x=xn^{-1}$ of the Polish group $N$ on $G$.
Equivalently, its cosets carry the comeager filters transported
from $N$. The classwise lifting theorem for idealistic
equivalence relations, in the form of the Kechris–Macdonald theorem,
whose target relation $F=E_M^H$ is Borel since $M$ is Polish,
supplies a Borel lift $g:H\to G$ of $\overline f^{-1}$.
In particular,

$$
 f(g(h))\,F\,h\quad(h\in H),\qquad
 g(f(x))\,E\,x\quad(x\in G),
$$

and $g$ is a Borel reduction from $F$ to $E$.
Applying the first assertion to $f$ and $g$ proves the equivalence.
:::

The complexity invariance in {prf:ref}`cor-cc-coset-bijection`
does not imply that the given map preserves the individual
Solecki subgroups. Recall that $s_0^N(G)=\overline N^{\,G}$.

:::{prf:example} Coset bijections need not preserve Solecki stages
:label: ex-cc-solecki-coset-swap

There exist a locally compact Polish abelian group $G$, a Polish
subgroup $N$, and a Borel involution $f:G\to G$ fixing $N$ pointwise
and inducing a bijection of $N$-cosets, such that

$$
 f(s_0^N(G))\ne s_0^N(G).
$$

This failure persists after passing to coset spaces or saturating
the image by $N$.
:::

:::{prf:proof}
Take

$$
 G=\mathbb R\times\mathbb Z/2\mathbb Z,\qquad
 N=\mathbb Q\times\{0\},\qquad S=s_0^N(G)=\mathbb R\times\{0\}.
$$

The countable subgroup $N$ is Polish in its discrete topology.
Put $a=(\sqrt2,0)$, $b=(0,1)$, $C=a+N$, and $D=b+N$, and define

$$
 f(x)=
 \begin{cases}
  x+b-a,&x\in C,\\
  x+a-b,&x\in D,\\
  x,&x\notin C\cup D.
 \end{cases}.
$$

The sets $C,D$ are disjoint Borel cosets, neither equal to $N$.
The map swaps them by translations and fixes every other coset
pointwise. Thus $f$ is a Borel involution, fixes $N$ pointwise,
and induces a coset bijection. Nevertheless

$$
 f(S)=(S\setminus C)\cup D\ne S.
$$

Since the displayed image is already $N$-saturated, saturation
does not repair the failure.

In fact $f(x-n)=f(x)-n$ for every $x\in G$ and $n\in N$.
For the action $n\cdot x=x-n$, its action cocycle

$$
 (n,x)\longmapsto f(x)-f(x-n)=n
$$

is continuous as a map $N\times G\to N$.
Even continuity of the action cocycle everywhere does not
force preservation of the Solecki stages.
:::

More generally, the same construction applies to any intermediate
Solecki subgroup $N\subsetneq s_\alpha^N(G)\subsetneq G$:
swap an $N$-coset inside it with one outside it, fixing $N$.
For nonabelian groups, the left translation $x\mapsto ba^{-1}x$
maps $aN$ onto $bN$. Thus the same construction works with left
cosets and is not confined to the zero stage.

Coset injections do not increase the Solecki rank
$\operatorname{rank}_{\mathrm{Sol}}$ defined in
[](#sec-cc-solecki).

:::{prf:corollary} Solecki rank under coset injections
:label: cor-cc-solecki-rank-borel

Let $N\leq G$ and $M\leq H$ be Polish subgroups of arbitrary
Polish groups. Suppose that a Borel function $f:G\to H$ induces
an injection $\overline f:G/N\to H/M$, $gN\mapsto f(g)M$. Then

$$
 \operatorname{rank}_{\mathrm{Sol}}(N,G)
 \leq \operatorname{rank}_{\mathrm{Sol}}(M,H).
$$

If $\overline f$ is bijective, then the Solecki ranks are equal.
:::

:::{prf:proof}
The injection hypothesis means that $f$ is a Borel reduction from
$E_N^G$ to $E_M^H$.
Put $\rho=\operatorname{rank}_{\mathrm{Sol}}(M,H)$ and
$\xi=1+\rho+1$. By {prf:ref}`thm-cc-characterize-solecki`,
$M=s_\rho^M(H)\in\boldsymbol{\Pi}^0_\xi(H)$, so $E_M^H\in\boldsymbol{\Pi}^0_\xi(H^2)$.
The reduction and {prf:ref}`prop-cc-criterion`
give $N\in\boldsymbol{\Pi}^0_\xi(G)$. Minimality in {prf:ref}`thm-cc-characterize-solecki`
therefore gives $s_\rho^N(G)=N$, proving the inequality.
For a coset bijection, the inverse admits a Borel lift by
{prf:ref}`cor-cc-coset-bijection`; apply the inequality in
both directions.
:::

:::{prf:corollary} Nonnormal subgroups and compatible lifts
:label: cor-cc-solecki-nonnormal

Let $N\leq G$ and $M\leq H$ be Polish subgroups of arbitrary
Polish groups. Suppose that a Borel function $f:G\to H$ satisfies

$$
 f(N)\subseteq M,\qquad
 f(xy)M=f(x)f(y)M\quad(x,y\in G).
$$ (eq-cc-coset-multiplicativity)

The expression $f(x)f(y)M$ denotes a left coset in $H$;
no multiplication on $H/M$ is being defined.
Write $S_\alpha=s_\alpha^N(G)$ and $T_\alpha=s_\alpha^M(H)$.
Then:

1. The function $f$ induces a well-defined pointed map

   $$
    F:G/N\longrightarrow H/M,\qquad
    xN\longmapsto f(x)M,
   $$

   and, for every $\alpha<\omega_1$,

   $$
    f(S_\alpha)\subseteq T_\alpha,\qquad
    F(S_\alpha/N)\subseteq T_\alpha/M.
   $$ (eq-cc-nonnormal-stage-inclusion)
2. The map $F$ is injective if and only if $f^{-1}(M)=N$.
   In that case its restrictions to the displayed stage coset
   spaces are injective, and the rank inequality of
   {prf:ref}`cor-cc-solecki-rank-borel` applies.
3. Suppose that $F$ is bijective and its inverse has a Borel
   lift $g:H\to G$ satisfying

   $$
    g(M)\subseteq N,\qquad
    g(hk)N=g(h)g(k)N\quad(h,k\in H).
   $$

   Then, for every $\alpha<\omega_1$,

   $$
   \begin{aligned}
   F(S_\alpha/N)=T_\alpha/M,
   \end{aligned}
   $$ (eq-cc-nonnormal-stage-quotient)

   $$
   \begin{aligned}
   f^{-1}(T_\alpha)=S_\alpha,\qquad
 f(S_\alpha)M=T_\alpha.
   \end{aligned}
   $$ (eq-cc-nonnormal-stage-equality)

   If $f:G\to H$ itself is surjective, then
   $f(S_\alpha)=T_\alpha$.
:::

:::{prf:proof}
For $n\in N$ and $x\in G$, the assumptions give
$f(xn)M=f(x)f(n)M=f(x)M$. Also $f(1_G)\in M$.
Thus $F$ is well-defined and pointed.

Fix $\alpha$, put $\xi=1+\alpha+1$, and set
$K=f^{-1}(T_\alpha)$. This is a Borel subgroup containing $N$.
Indeed, {eq}`eq-cc-coset-multiplicativity` gives
$f(xy)\in f(x)f(y)M$, so $K$ is closed under products because
$M\leq T_\alpha$. Applying the same identity to $xx^{-1}$ gives
$f(x)f(x^{-1})\in M$, since $f(1_G)\in M$. Thus $x\in K$
implies $x^{-1}\in K$.
Next apply the identity to $y=x(x^{-1}y)$ and multiply the
resulting coset equality on the left by $f(x)^{-1}$. This gives

$$
 f(x^{-1}y)M=f(x)^{-1}f(y)M.
$$ (eq-cc-nonnormal-difference)

Consequently,

$$
 x^{-1}y\in K
 \quad\Longleftrightarrow\quad
 f(x)^{-1}f(y)\in T_\alpha.
$$

Thus $f$ reduces $E_K^G$ to $E_{T_\alpha}^H$.
By {prf:ref}`thm-cc-characterize-solecki`, $T_\alpha\in\boldsymbol{\Pi}^0_\xi(H)$.
{prf:ref}`prop-cc-criterion`, applied to the Borel subgroup $K$,
yields $K\in\boldsymbol{\Pi}^0_\xi(G)$. The minimality assertion of
{prf:ref}`thm-cc-characterize-solecki` concerns arbitrary
subgroups in this class, and gives $S_\alpha\subseteq K$.
This proves Item (1).

The fibre of $F$ over the distinguished coset is represented
by $f^{-1}(M)$. Equation {eq}`eq-cc-nonnormal-difference` gives

$$
 x^{-1}y\in f^{-1}(M)
 \quad\Longleftrightarrow\quad f(x)^{-1}f(y)\in M.
$$

Thus $F$ is injective exactly when $f^{-1}(M)=N$, proving Item (2).

For Item (3), apply Item (1) to both $f$ and $g$. The fact
that their induced coset maps are inverse gives
{eq}`eq-cc-nonnormal-stage-quotient`. Since the stages contain
$N$ and $M$, respectively, this equality gives both identities
in {eq}`eq-cc-nonnormal-stage-equality`. If $f$ itself is
surjective, the preimage equality gives literal equality of the
stage images.
:::

:::{prf:corollary} Normal subgroups and quotient homomorphisms
:label: cor-cc-solecki-isomorphism

Let $G,H$ be arbitrary Polish groups, and let $N\lhd G$,
$M\lhd H$ be normal Polish subgroups. Suppose that a Borel
function $f:G\to H$ induces a group homomorphism

$$
 \varphi:G/N\longrightarrow H/M.
$$

For $\alpha<\omega_1$, write
$S_\alpha=s_\alpha^N(G)$ and $T_\alpha=s_\alpha^M(H)$.
Then the following hold.

1. For every $\alpha<\omega_1$,

   $$
    f(S_\alpha)\subseteq T_\alpha,\qquad
    \varphi(S_\alpha/N)\subseteq T_\alpha/M.
   $$ (eq-cc-solecki-hom-inclusion)
2. If $\varphi$ is injective, its restriction is an injective
   homomorphism $S_\alpha/N\to T_\alpha/M$ for every $\alpha$, and

   $$
    \operatorname{rank}_{\mathrm{Sol}}(N,G)
    \le \operatorname{rank}_{\mathrm{Sol}}(M,H).
   $$ (eq-cc-solecki-rank-monotonicity)
3. If $\varphi$ is an isomorphism, then

   $$
    \varphi(S_\alpha/N)=T_\alpha/M
   $$ (eq-cc-solecki-quotient-isomorphism)

   and, equivalently,

   $$
    f^{-1}(T_\alpha)=S_\alpha,\qquad
    f(S_\alpha)M=T_\alpha.
   $$ (eq-cc-solecki-lift-saturation)

   If in addition $f:G\to H$ is surjective, then
   $f(S_\alpha)=T_\alpha$ for every $\alpha$.

In Item (2), injectivity of $\varphi$ alone does not imply Item (3),
or equality of the stage preimages.
:::

:::{prf:proof}
Conjugations preserve the distinguished normal subgroups and
therefore their canonical Solecki stages. Thus $S_\alpha$
and $T_\alpha$ are normal.

The quotient homomorphism assumption gives
$f(N)\subseteq M$ and
$f(xy)M=f(x)f(y)M$. Item (1) follows from
{prf:ref}`cor-cc-solecki-nonnormal`(1).
For an injective quotient homomorphism, $f^{-1}(M)=N$;
the restrictions are injective homomorphisms, and
{prf:ref}`cor-cc-solecki-rank-borel` gives Item (2).

If $\varphi$ is an isomorphism, its inverse has a Borel lift
by the classwise lifting argument in
{prf:ref}`cor-cc-coset-bijection`. Since the inverse is also
a quotient homomorphism, this lift satisfies the reverse
compatibility condition of
{prf:ref}`cor-cc-solecki-nonnormal`(3).
That result gives Item (3), including the assertion for a
surjective lift.

For the final assertion, take $G=\mathbb R$, $N=\{0\}$,
$H=\mathbb R^2$, $M=\mathbb Q^2$, and $f(x)=(x,\sqrt2x)$.
Then $f^{-1}(M)=\{0\}$, so the quotient homomorphism is injective,
but $T_0=\overline M=H$ and $S_0=\{0\}$, whence
$f^{-1}(T_0)=\mathbb R\ne S_0$.
:::

:::{prf:theorem} Coset injections
:label: thm-cc-coset-injections

Let $N\leq G$ and $M\leq H$ be Polish subgroups of Polish groups, and let
$f\colon G\to H$ be a Borel function inducing an injection
$G/N\to H/M$, $gN\mapsto f(g)M$; neither the subgroups need be normal nor $f$
a homomorphism. Then, for every $1\leq\xi<\omega_1$ and every
$\Gamma\in\{\boldsymbol{\Sigma}^0_\xi,\boldsymbol{\Pi}^0_\xi,D(\boldsymbol{\Pi}^0_\xi)\}$,
$M\in\Gamma(H)$ implies $N\in\Gamma(G)$, and
$\operatorname{rank}_{\mathrm{Sol}}(N,G)\leq\operatorname{rank}_{\mathrm{Sol}}(M,H)$.
If the induced map is a bijection, the two subgroups have the same complexity
classes and the same Solecki rank.
:::

:::{prf:proof}
These are Corollaries {prf:ref}`cor-cc-coset-bijection`
and {prf:ref}`cor-cc-solecki-rank-borel`.
:::

Coset bijections need not preserve the individual Solecki subgroups
({prf:ref}`ex-cc-solecki-coset-swap`); under a compatibility condition the stages correspond (Corollaries {prf:ref}`cor-cc-solecki-nonnormal` and {prf:ref}`cor-cc-solecki-isomorphism`).

The next theorem gives the same list under a hypothesis on the coset relation. Recall that an
equivalence relation on a standard Borel space is *classifiable by countable structures* if it
Borel reduces to isomorphism of countable structures in some countable language, equivalently to
isomorphism of binary relations on $\mathbb N$. To apply the collapse of potential classes for
the orbit relations of closed subgroups of $S_\infty$, we first replace the target by a Borel
orbit relation. For an equivalence relation $E$ on a standard Borel space $X$, let $E^{+}$ be
the equivalence relation on $X^{\mathbb N}$ given by $(x_n)_n\mathrel{E^{+}}(y_n)_n$ if and only
if every $x_n$ is $E$-related to some $y_m$ and every $y_m$ is $E$-related to some $x_n$. Define
equivalence relations $T(\alpha)$, for $\alpha<\omega_1$, by letting $T(0)$ be equality on
$\mathbb N$, $T(\alpha+1)=T(\alpha)^{+}$, and letting $T(\lambda)$ be the disjoint sum of the
relations $T(\alpha)$, $\alpha<\lambda$, at limits $\lambda$.

:::{prf:lemma}
:label: lem-cc-css-borel-target

Let $E$ be a Borel equivalence relation on a standard Borel space $X$.
If $E$ is classifiable by countable structures, then there are a
non-Archimedean Polish group $Q$, a standard Borel space $Y$ with a
Borel action of $Q$ whose orbit equivalence relation $F$ is Borel,
and a Borel reduction of $E$ to $F$.
:::

:::{prf:proof}
The relation $E$ is Borel reducible to $T(\alpha)$
for some $\alpha<\omega_1$; this is given here without proof. It therefore suffices to show, by
induction on $\alpha$, that $T(\alpha)$ is Borel reducible to the
orbit relation $F_\alpha$ of a Borel action of a non-Archimedean
Polish group $Q_\alpha$ on a standard Borel space $Y_\alpha$, with
$F_\alpha$ Borel. For $\alpha=0$, let $Q_0$ be trivial and $Y_0=\mathbb N$.

Suppose that $f\colon X_\alpha\to Y_\alpha$ reduces $T(\alpha)$, on
its domain $X_\alpha$, to $F_\alpha$. Let $Q_{\alpha+1}$ be the
semidirect product $Q_\alpha^{\mathbb N}\rtimes S_\infty$, in which
$S_\infty$ permutes the coordinates, acting on $Y_\alpha^{\mathbb N}$ by

$$
 \bigl((q_n)_n,\pi\bigr)\cdot(y_n)_n
   =\bigl(q_{\pi^{-1}(n)}\cdot y_{\pi^{-1}(n)}\bigr)_n.
$$

This is a Borel action of a non-Archimedean Polish group: for
$k\in\mathbb N$ and an open subgroup $V$ of $Q_\alpha$, the elements with
$q_n\in V$ and $\pi(n)=n$ for $n<k$ form an open subgroup, and these
subgroups form a basis at the identity. Two sequences $(y_n)_n$ and
$(z_n)_n$ lie in the same orbit if and only if there is a bijection
$\pi$ of $\mathbb N$ with $z_n\mathrel{F_\alpha}y_{\pi^{-1}(n)}$ for every $n$,
that is, if and only if every $F_\alpha$-class contains as many
terms of $(y_n)_n$ as of $(z_n)_n$. Equivalently, for every $n$ the
sets $\{m:y_m\mathrel{F_\alpha}y_n\}$ and
$\{m:z_m\mathrel{F_\alpha}y_n\}$ have the same cardinality, and
likewise with the roles of the two sequences interchanged. For each
$k$, the condition that such a set has at least $k$ elements is
Borel, so the orbit relation $F_{\alpha+1}$ is Borel. Fix a surjection
$p\colon\mathbb N\to\mathbb N$ whose fibres are all infinite, and put
$g((x_n)_n)=(f(x_{p(n)}))_n$. Each $F_\alpha$-class meets a sequence
in the range of $g$ in either no term or infinitely many terms.
Hence $g((x_n)_n)$ and $g((x'_n)_n)$ lie in the same orbit if and only
if the terms of the two sequences meet the same $F_\alpha$-classes,
that is, if and only if $(x_n)_n\mathrel{T(\alpha+1)}(x'_n)_n$.

At a limit $\lambda$, with reductions
$f_\alpha\colon X_\alpha\to Y_\alpha$ for $\alpha<\lambda$, let
$Y_\lambda$ be the disjoint sum of the spaces $Y_\alpha$, and let the
non-Archimedean Polish group $Q_\lambda=\prod_{\alpha<\lambda}Q_\alpha$
act on $Y_\alpha$ through its $\alpha$-th coordinate. The orbit
relation is the disjoint sum of the relations $F_\alpha$, which is
Borel, and the disjoint sum of the maps $f_\alpha$ reduces
$T(\lambda)$ to it.
:::

:::{prf:theorem} Coset relations classifiable by countable structures
:label: thm-cc-countable-structures

Let $N$ be a nonopen Polish subgroup of a Polish group $G$.
Suppose that $E_N^G$ is classifiable by countable structures. Then

$$
 \ell_{\boldsymbol\Delta}(G/N)\in\omega_1[1/2].
$$ (eq-cc-countable-structures-list)

Conversely, every $\xi\in\omega_1[1/2]$ is realised by a nonopen
non-Archimedean Polish subgroup $N$ of $\mathbb Z^{\mathbb N}$
whose coset relation is classifiable by countable structures.

Moreover, for every Polish subgroup $K$ of $G$ with $N\leq K\leq G$,

$$
 N\in\boldsymbol\Sigma^0_3(K)
 \quad\Longrightarrow\quad
 \ell_{\boldsymbol\Delta}(K/N)\leq\tfrac12,
$$ (eq-cc-countable-structures-collapse)

equivalently, $N\in\Gamma_{1/2}(K)=\boldsymbol\Sigma^0_2(K)$.
:::

:::{prf:proof}
We first prove {eq}`eq-cc-countable-structures-collapse`.
The inclusion $K\to G$ is continuous and reduces $E_N^K$ to
$E_N^G$, so $E_N^K$ is classifiable by countable structures.
Since $N$ is Polish, $E_N^K$ is a Borel orbit equivalence
relation, induced by the continuous action $n\cdot x=xn^{-1}$.

By {prf:ref}`lem-cc-css-borel-target`, there are a non-Archimedean
Polish group $Q$, a standard Borel $Q$-space $Y$ whose orbit relation
$F$ is Borel, and a Borel reduction $f\colon K\to Y$ of $E_N^K$ to $F$.
Orbit equivalence relations are idealistic: on each orbit $xN$,
the subsets $A$ for which

$$
 \{n\in N:xn^{-1}\in A\}
$$

is meager in $N$ form the corresponding orbit $\sigma$-ideal, independent of the representative
$x$. For every standard Borel parameter space $Z$ and Borel $B\subseteq Z\times K$, the
condition that $\{n\in N:(z,xn^{-1})\in B\}$ is meager is Borel in $(z,x)$ by the category
quantifier. This is the parameter-dependent definition of idealistic. If a Borel equivalence
relation that is idealistic in this sense is reduced to a Borel equivalence relation by a Borel
function, then the saturation of the range is Borel, and the restriction of the target to this
saturation has a Borel reduction to the source that induces the inverse map of classes; this is
given here without proof. Thus the $F$-saturation $Y_0$ of $f(K)$ is a $Q$-invariant Borel
subset of $Y$, and $E_N^K$ is classwise Borel isomorphic, and hence Borel bireducible, with
$F\mathbin{\upharpoonright}Y_0$. This restriction is the orbit relation of the Borel action of
$Q$ on $Y_0$. By the Becker–Kechris theorem, $Y_0$ carries a Polish topology, with the same
Borel sets, for which this action is continuous, and $Q$ is isomorphic to a closed subgroup of
$S_\infty$. The change of topology affects neither $F\mathbin{\upharpoonright}Y_0$ nor its
potential complexity classes.

If $N\in\boldsymbol{\Sigma}^0_3(K)$, continuity of $(x,y)\mapsto x^{-1}y$ gives
$E_N^K\in\boldsymbol{\Sigma}^0_3(K\times K)$. Potential pointclass membership is invariant under
Borel bireducibility. Hence $F\mathbin{\upharpoonright}Y_0$ is potentially
$\boldsymbol{\Sigma}^0_3$. As an orbit relation of a closed subgroup of $S_\infty$, it is then
potentially $\boldsymbol{\Sigma}^0_2$; this is given here without proof. The same holds for
$E_N^K$, and {prf:ref}`thm-cc-polishable-complexity`(2) therefore gives
$N\in\boldsymbol{\Sigma}^0_2(K)$. This proves {eq}`eq-cc-countable-structures-collapse`, in
particular when $K$ is any Solecki subgroup relative to $N$.

Write the Solecki rank of $N$ in $G$ as $\alpha=\lambda+n$.
Apply {prf:ref}`thm-cc-complexity` with $H=N$.
When $n\geq1$, put $S=s_{\lambda+n-1}^N(G)$.
Case (2b) is impossible: membership in
$D(\boldsymbol{\Pi}^0_2)(S)$ implies membership in
$\boldsymbol{\Sigma}^0_3(S)$, and
{eq}`eq-cc-countable-structures-collapse` then gives
$N\in\boldsymbol{\Sigma}^0_2(S)$, contrary to that case.

For case (2d), suppose that $n\geq2$ and that the
additive alternative holds. Put
$T=s_{\lambda+n-2}^N(G)$.
Since $N\in\boldsymbol{\Sigma}^0_{1+\lambda+n}(G)$,
{prf:ref}`cor-cc-relativize` gives
$N\in\boldsymbol{\Sigma}^0_3(T)$.
Equation {eq}`eq-cc-countable-structures-collapse` yields
$N\in\boldsymbol{\Sigma}^0_2(T)\subseteq\boldsymbol{\Pi}^0_3(T)$.
As $s_1^N(T)$ is the smallest Polish
$\boldsymbol{\Pi}^0_3$ subgroup of $T$ containing $N$, this implies

$$
 N=s_1^N(T)=s_{\lambda+n-1}^N(G),
$$

contradicting the rank $\lambda+n$.
The remaining alternatives in {prf:ref}`thm-cc-complexity`
are precisely those in {eq}`eq-cc-countable-structures-list`.

Finally, {prf:ref}`thm-cc-nonarch-cli-realization`, applied with
$G=\mathbb Z$, supplies a non-Archimedean Polish subgroup of $\mathbb Z^\mathbb N$
for each listed index.
Every Borel action of a non-Archimedean Polish group has an
orbit relation classifiable by countable structures: up to
isomorphism the group is a closed subgroup of $S_\infty$, its action extends to a
Borel $S_\infty$-action in which every orbit contains exactly one of
the original orbits,
and the logic action of a language with symbols of unbounded arity is
a universal Borel $S_\infty$-action. Applying this to the
translation action proves the converse.
:::

The first step of the proof shows that $E_N^K$ is Borel bireducible
with the orbit relation of a Polish $Q$-space, where $Q$ is
isomorphic to a closed subgroup of $S_\infty$. Applied with $K=G$,
this allows one to read off the list {eq}`eq-cc-countable-structures-list`
also from the potential-complexity classification, together with
{prf:ref}`thm-cc-polishable-complexity`. We derive it instead from
{prf:ref}`thm-cc-complexity` and the relative collapse
{eq}`eq-cc-countable-structures-collapse`.

Relative to the indices $\omega_1^{\boldsymbol\Delta}$ of
{prf:ref}`thm-cc-polish-subgroup-classification`, {prf:ref}`thm-cc-countable-structures`
excludes precisely the least indices

$$
 \sigma+\tfrac12-\varepsilon
 \quad(\sigma\text{ a countable successor}),\qquad
 \lambda+\tfrac12+\varepsilon
 \quad(\lambda\text{ zero or a countable limit}).
$$

The exclusion concerns exact complexity classes, not membership in
the corresponding cumulative pointclasses. The realisation assertion
shows that no further index in {eq}`eq-cc-countable-structures-list`
can be excluded under this hypothesis alone.

:::{prf:theorem} Borel indices of classifiable coset relations
:label: thm-cc-classifiable-classes

Let $H$ be a nonopen Polish subgroup of a Polish group $G$. If the coset
relation $E_H^G$ is classifiable by countable structures, in particular if
the Polish group $H$ is non-Archimedean, then
$\ell_{\boldsymbol\Delta}(G/H)\in\omega_1[1/2]$; neither $G$ need be abelian
nor $H$ normal. Conversely, every index in $\omega_1[1/2]$ is the Borel index
of a nonopen non-Archimedean Polish subgroup of $\mathbb{Z}^{\mathbb{N}}$.
:::

:::{prf:proof}
This is {prf:ref}`thm-cc-countable-structures`. If the Polish group $H$ is
non-Archimedean, then $E_H^G$, the orbit relation of the translation action of
$H$ on $G$, is classifiable by countable structures, as the last paragraph of
the proof of that theorem shows.
:::

A different question concerns a single group acting on many spaces.

:::{prf:theorem} Potential classes for countable powers of a discrete group
:label: thm-allison-spectrum

Consider the list of classes

$$
\boldsymbol\Delta^0_1,\ \boldsymbol\Pi^0_1,\ \boldsymbol\Sigma^0_2,\
\boldsymbol\Pi^0_m,\ D(\boldsymbol\Pi^0_m),\
\textstyle\bigoplus_{\alpha<\lambda}\boldsymbol\Pi^0_\alpha,\ \boldsymbol\Pi^0_\lambda,\
\boldsymbol\Sigma^0_{\lambda+1},\ \boldsymbol\Pi^0_{\lambda+n},\ D(\boldsymbol\Pi^0_{\lambda+n})
$$

for $3\leq m<\omega$, $2\leq n<\omega$, and countable limit ordinals $\lambda$, ordered by inclusion;
here $\bigoplus_{\alpha<\lambda}\boldsymbol\Pi^0_\alpha$ is the class of the subsets $A$ of a Polish
space $X$ for which $X$ has a countable partition into clopen sets $X_k$ such that every
$A\cap X_k$ is $\boldsymbol\Pi^0_\alpha$ for some $\alpha<\lambda$.
Let $\Delta$ be a countable discrete group. The classes $\Gamma$ in this list for which some continuous action of
$\Delta^{\mathbb{N}}$ on a Polish space has an orbit equivalence relation that
is potentially in $\Gamma$ but not potentially in any earlier class of the list
form an initial segment of the list. For
$\Delta=\mathbb{Z}$ they form the whole list.
:::

(sec-cc-sr)=
## The Saint Raymond rank

Saint Raymond ranks, also called *degrees*, are defined for Fréchet subspaces of Fréchet spaces;
see [](#sec-cc-frechetable). We consider in this section the natural generalisation of such a
notion to Polish subgroups of Polish groups. Recall that for a complexity class $\Gamma$, and a
Polish subgroup $H$ of a Polish group $G$, we define $\Gamma (G)|_{H}$ to be the collection of
sets of the form $A\cap H$ for $A\in \Gamma (G)$.

:::{prf:definition}
:label: def-cc-degree

Suppose that $G$ is a Polish group, and $H\subseteq
G$ is a Polish subgroup. The *Saint Raymond* *rank* of $H$ is
the least countable ordinal $\alpha$ such that every open subset in the
Polish group topology of $H$ belongs to $\boldsymbol{\Sigma }_{1+\alpha
}^{0}(G)|_{H}$.
:::

Suppose that $X,Y$ are Polish spaces, and $\alpha$ is a countable ordinal. One defines
$\mathcal{B
}_{\alpha }\left( X,Y\right)$ to be the set of Borel functions that have class at
most $\alpha$, meaning that they are $\boldsymbol{\Sigma }_{1+\alpha }^{0}$-measurable. For
infinite $\alpha$ this indexing differs from the usual Baire-class indexing, which uses
$\boldsymbol\Sigma^0_{\alpha+1}$-measurability. By definition, the Saint Raymond rank of $H$ is
the least countable ordinal $\alpha$ such that the identity function of $H$ belongs to
$\mathcal{B}_{\alpha }\left( X,Y\right)$, where $X$ is equal to $H$ endowed with the subspace
topology inherited from $G$, and $Y$ is equal to $H$ endowed with its Polish group topology. We
now show that the Saint Raymond rank and the Solecki rank of a Polish subgroup of $G$ coincide.

:::{prf:theorem}
:label: thm-cc-saint-raymond-rank

Suppose that $G$ is a Polish group, and $H\subseteq G$ is a Polish
subgroup. Then the Saint Raymond rank is equal to the Solecki rank.
:::

:::{prf:proof}
By {prf:ref}`lem-cc-unrelativize` we have that the Saint Raymond rank is
less than or equal to the Solecki rank. We prove the converse inequality. If $H$ has Saint Raymond rank $\alpha$, then every open set in $H$ belongs to $\boldsymbol{\Sigma }_{1+\alpha }^{0}(G)|_{H}$. Suppose that $U$ is an open
neighbourhood of the identity in $H$, and let $V$ be an open neighbourhood of
the identity in $H$ such that $V^{-1}V\subseteq U$. Then there exists $A\in
\boldsymbol{\Sigma }_{1+\alpha }^{0}(G)$ such that $A\cap H=V$. Thus, $1\in
A^{\Delta V}$, where $A^{\Delta V}\cap s_{\alpha }^{H}(G)$ is open in $s_{\alpha }^{H}(G)$ by {prf:ref}`lem-cc-relativize`. Furthermore, we have
that $A^{\Delta V}\cap H\subseteq V^{-1}V\subseteq U$. This shows that $U$
contains a neighbourhood of the identity with respect to the topology on $H$
induced by $s_{\alpha }^{H}(G)$. This shows that the Polish topology on $H$
is the subspace topology induced by $s_{\alpha }^{H}(G)$, whence $H$ is
closed in $s_{\alpha }^{H}(G)$. As $H$ is dense in $s_{\alpha }^{H}(G)$, we
have that $H=s_{\alpha }^{H}(G)$. This shows that $H$ has Solecki rank at
most $\alpha$.
:::

For Fréchet subspaces, the underlying linear rank criterion
is part of {prf:ref}`thm-cc-oi-saint-raymond`.
The theorem extends this identification to arbitrary Polish subgroups.

:::{prf:theorem} Saint Raymond rank
:label: thm-cc-saint-raymond

Let $H$ be a Polish subgroup of a Polish group $G$. The *Saint Raymond
rank* of $H$ in $G$ is the least countable ordinal $\alpha$ such that every
open subset of the Polish group $H$ is the intersection with $H$ of a
$\boldsymbol{\Sigma}^0_{1+\alpha}$ subset of $G$. It equals the Solecki rank
of $H$ in $G$.
:::

:::{prf:proof}
The rank is that of {prf:ref}`def-cc-degree`, and the equality is
{prf:ref}`thm-cc-saint-raymond-rank`.
:::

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
$D_\alpha$, and $P_\alpha$. [](#sec-cc-finite-child-closure)
computes their Solecki stages by finite-child approximation, and
{prf:ref}`thm-cc-complexity` then gives their exact classes
({prf:ref}`thm-cc-complexityp`).
[](#sec-cc-relative-lower-bounds) removes the assumptions on
the base and gives the non-Archimedean realisations.

Recall that a Polish group is *CLI* if it admits a compatible complete left-invariant metric or,
equivalently, its left uniformity is complete.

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
- $L\left( h^{-1}\right) =L\left( h\right)$;
- $L\left( hh^{\prime }\right) \leq L\left( h\right) +L\left( h^{\prime
  }\right)$.

A length function is a pseudo-length function $L$ such that $L\left(
h\right) =0\Rightarrow h=1_{H}$ for $h\in H$. A (pseudo-)length function $L$
gives rise to a left-invariant (pseudo-)metric $d$ defined by setting $d\left( h,h^{\prime }\right) =L\left( h^{-1}h^{\prime }\right)$, and every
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
if $L_{1}(\left( g_{n}\right) _{n\in \mathbb{N}})<\infty$, and has
bounded (left) $L_{G}$-variation if $\sum_{n\in \mathbb{N}
}L_{G}(g_{n+1}^{-1}g_{n})<\infty$. We let $\ell _{1}\left( G,L_{G}\right)
\subseteq G^{\mathbb{N}}$ to be the CLI Polish subgroup of $L_{G}$
-summable sequences, $\mathrm{bv}_{0}\left( G,L_{G}\right) \subseteq G^{
\mathbb{N}}$ to be the CLI Polish subgroup of vanishing sequences of
bounded $L_{G}$-variation, and $\mathrm{c}\left( G\right) \subseteq G^{
\mathbb{N}}$ be the CLI Polish subgroup of convergent sequences.

Fix, for each limit ordinal $\lambda <\omega _{1}$, an increasing cofinal
sequence $\left( \lambda _{i}\right) _{i\in \mathbb{N}}$ in $\lambda$. If $\gamma =\delta +1$ is a successor ordinal, define $\gamma _{i}=\delta$ for
every $i\in \mathbb{N}$. Define by recursion on $\alpha <\omega _{1}$, $I_{0}^{0}=\left\{ \left( \varnothing ,\varnothing \right) \right\}$ where $\varnothing$ is the empty tuple, and $I_{0}^{\alpha }$ to be the set of
tuples $\left( n_{0},\ldots ,n_{d};\beta _{0},\ldots ,\beta _{d}\right)$
for $d\in \omega$, $n_{0},\ldots ,n_{d}\in \mathbb{N}$, $0=\beta
_{0}<\cdots <\beta _{d}=\alpha _{n_{d}}$, and $\left( n_{0},\ldots
,n_{d-1};\beta _{0},\ldots ,\beta _{d-1}\right) \in I_{0}^{\alpha _{n_{d}}}$.

Similarly for a fixed $\gamma <\omega _{1}$ we define $I_{\gamma }^{\alpha }$
by recursion on $\alpha \geq \gamma$, by setting $I_{\gamma }^{\gamma
}=\left\{ \left( \varnothing ,\varnothing \right) \right\}$, and $I_{\gamma
}^{\alpha }$ to be the set of tuples $\left( n_{0},\ldots ,n_{d};\beta
_{0},\ldots ,\beta _{d}\right)$ for $d\in \omega$, $n_{0},\ldots ,n_{d}\in
\mathbb{N}$, $\gamma =\beta _{0}<\cdots <\beta _{d}=\alpha _{n_{d}}$, and $\left( n_{0},\ldots ,n_{d-1};\beta _{0},\ldots ,\beta _{d-1}\right) \in
I_{\gamma }^{\alpha _{n_{d}}}$. Notice that, by definition, if $\left(
n_{0},\ldots ,n_{d};\beta _{0},\ldots ,\beta _{d}\right) \in I_{\gamma
}^{\alpha }$ for some $\gamma \geq 1$, then $\left( m,n_{0},\ldots
,n_{d};\gamma _{m},\beta _{0},\ldots ,\beta _{d}\right) \in I_{\gamma
_{m}}^{\alpha }$ for every $m\in \mathbb{N}$.

Thus, for example we have that, for $1\leq k<\omega$, $I_{\gamma }^{\gamma
+k}$ is the set of tuples

$$
\left( n_{0},\ldots ,n_{k-1};\gamma ,\gamma +1,\ldots ,\gamma +k-1\right)
$$

for $n_{0},\ldots ,n_{k-1}\in \mathbb{N}$, and $I_{\gamma }^{\gamma +\omega
}$ is the set of tuples

$$
(n_{0},\ldots ,n_{d};\gamma ,\gamma +1,\ldots ,\left( \gamma +\omega \right)
_{n_{d}})
$$

for $d\in \omega$ such that $\left( \gamma +\omega \right) _{n_{d}}\geq
\gamma$, and $n_{0},\ldots ,n_{d}\in \mathbb{N}$.

We also define $I_{\alpha }^{\alpha }=\left\{ \left( \varnothing
;\varnothing \right) \right\}$. We denote by $I^{\alpha }$ the union of $I_{\gamma }^{\alpha }$ for $\gamma \leq \alpha$. If $\gamma \leq \alpha$,
we denote by $I_{\leq \gamma }^{\alpha }$ the union of $I_{\delta }^{\alpha
}$ for $\delta \leq \gamma$, and by $I_{<\gamma }^{\alpha }$ to be the
union of $I_{\delta }^{\alpha }$ for $\delta <\gamma$. For $\left( n;\beta
\right)$ and $\left( m;\tau \right)$ in $I^{\alpha }$ we define $\left(
n;\beta \right) \leq \left( m;\tau \right)$ if and only if there exist $\gamma _{0}\leq \gamma _{1}\leq \alpha$ such that $\left( n;\beta \right)
\in I_{\gamma _{0}}^{\alpha }$, $\left( m;\tau \right) \in I_{\gamma
_{1}}^{\alpha }$, $m$ is a tail of $n$, and $\tau$ is a tail of $\beta$,
i.e. we have that, for some $\ell \leq d<\omega$, $\left( n;\beta \right)
=\left( n_{0},\ldots ,n_{d};\beta _{0},\ldots ,\beta _{d}\right)$, $\left(
m;\tau \right) =\left( m_{0},\ldots ,m_{\ell };\tau _{0},\ldots ,\tau _{\ell
}\right)$, and for $0\leq i\leq \ell$, $m_{i}=n_{i+d-\ell }$ and $\tau
_{i}=\beta _{i+d-\ell }$ . We regard $I^{\alpha }$ as an ordered set with
respect to this order relation. Observe that $I_{\leq \gamma }^{\alpha }$
and $I_{<\gamma }^{\alpha }$ are downward-closed. For a subset $F$ of $I^{\alpha }$, we denote by $F_{\downarrow }$ its downward closure. Notice
also that if $F\subseteq I^{\alpha }$ is finite, and $\left( n;\beta \right)
\in I_{\gamma }^{\alpha }$ for some $\gamma \geq 1$ is such that $\left(
k,n;\gamma _{k},\beta \right) \in F_{\downarrow }$ for infinitely many $k\in
\mathbb{N}$, then $\left( n;\beta \right) \in F_{\downarrow }$.

Fix a countable ordinal $\alpha$. We define, by recursion on $\gamma
\leq\alpha$, a decreasing sequence $\left( P_{\gamma }\right) _{\gamma \leq\alpha
}$ of CLI Polish subgroups of $G^{I_{0}^{\alpha }}$. Furthermore, for $x\in P_{\gamma }$, we define the values $x\left( n;\beta \right) \in G$ for $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$. If $\gamma \geq 1$ and $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$, then we let $\boldsymbol{x
}\left( n;\beta \right)$ be the convergent sequence $\left( x\left(
k,n;\gamma _{k},\beta \right) \right) _{k\in \mathbb{N}}$ in $G$ with limit $x\left( n;\beta \right)$. If $\left( n;\beta \right) \in I_{0}^{\alpha }$,
then we let $\boldsymbol{x}\left( n;\beta \right)$ be the sequence
constantly equal to $x\left( n;\beta \right)$.

Define $P_{0}$ to be $G^{I_{0}^{\alpha }}$. This is an abelian CLI Polish group with
topology induced by the pseudo-length functions

$$
L_{0}^{\left( n;\beta \right) }\left( x\right) =L_{G}(x\left( n;\beta
\right) )
$$

for $\left( n;\beta \right) \in I_{0}^{\alpha }$. Suppose that $1\leq \gamma
\leq \alpha$, and that $P_{\delta }$ has been defined for every $\delta
<\gamma$. Define $P_{<\gamma }=\bigcap_{\delta <\gamma }P_{\delta }$, and $P_{\gamma }\subseteq P_{<\gamma }$ to contain those $x\in P_{<\gamma }$ such
that, for every $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$, the
sequence $\boldsymbol{x}\left( n;\beta \right) :=\left( x\left( i,n;\gamma
_{i},\beta \right) \right) _{i\in \mathbb{N}}$ is convergent. For $x\in
P_{\gamma }$ and $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$, we
define $x\left( n;\beta \right)$ to be the limit of $\boldsymbol{x}\left(
n;\beta \right)$. Then we have that the Polish topology on $P_{\gamma }$ is
induced by the restriction to $P_{\gamma }$ of the continuous pseudo-length
functions on $P_{\delta }$ for $\delta <\gamma$, together with the
pseudo-length functions $L_{\gamma }^{\left( n;\beta \right) }\left(
x\right) =L_{\infty }(\boldsymbol{x}\left( n;\beta \right) )$ for $\left(
n;\beta \right) \in I_{\gamma }^{\alpha }$. Indeed, the map
$x\mapsto\bigl(x,(\boldsymbol x(n;\beta))_{(n;\beta)\in I_\gamma^\alpha}\bigr)$
identifies $P_\gamma$ with a closed subgroup of the product of
$P_{<\gamma}$ with countably many copies of the Polish group
$\mathrm c(G)$ of convergent sequences, with the supremum length
$L_\infty$; the displayed pseudo-lengths generate the product
topology. This concludes the recursive
definition of the CLI Polish subgroups $P_{\gamma }$ of $G^{I_{0}^{\alpha }}$ for $\gamma \leq \alpha$. Notice that in particular $P_{\alpha }$ contains the elements $x\in P_{<\alpha }$ such that the
sequence $\boldsymbol{x}\left( \alpha \right) :=\left( x\left( n,\alpha
_{n}\right) \right) _{n\in \mathbb{N}}$ belongs to $\mathrm{c}\left(
G\right)$. We also define $S_{\alpha }$ and $D_{\alpha }$ to be the
subgroups of $P_{\alpha }$ containing the elements $x\in P_{<\alpha }$ such
that the sequence $\boldsymbol{x}\left( \alpha \right)$ belongs to $\ell
_{1}\left( G,L_{G}\right)$ and $\mathrm{bv}_{0}\left( G,L_{G}\right)$,
respectively. {prf:ref}`thm-cc-main` will be a consequence of
{prf:ref}`thm-cc-complexityp` below.

We prove the closure and stage identities by finite-subtree truncations.
For this argument only, write the abelian group operation additively
and write $\ell=L_G$. Node notation abbreviates the tuple notation
already defined; the resulting groups and topologies are the same.

(sec-cc-finite-child-closure)=
### Finite-child approximation and Solecki stages

#### The construction and finite truncations.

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

#### The Solecki-stage identity.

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

For every $1\leq\gamma \leq \alpha$, there exists a
continuous group homomorphism $\Phi :G^{I_{<\gamma }^{\alpha }}\rightarrow
P_{<\gamma }$ such that $\Phi \left( z\right) \left( k,n;\gamma _{k},\beta
\right) =z\left( k,n;\gamma _{k},\beta \right)$ for every $z\in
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

One can prove by induction on $\delta <\gamma$ that $x\in P_{\delta }$, and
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
from $G^{I_{0}^{\alpha }}$. This easily implies that $\Phi$ is Borel, and
hence continuous.
:::

:::{prf:lemma}
:label: lem-cc-complexity-sequences

We have that:

1. $\boldsymbol{\Sigma }_{2}^{0}$ is the complexity class of $\ell
   _{1}\left( G,L_{G}\right)$ in $G^{\mathbb{N}}$;
2. $D(\boldsymbol{\Pi }_{2}^{0})$ is the complexity class of $\mathrm{bv}
   _{0}\left( G,L_{G}\right)$ in $G^{\mathbb{N}}$;
3. $\boldsymbol{\Pi }_{3}^{0}$ is the complexity class of $\mathrm{c}
   \left( G\right)$ in $G^{\mathbb{N}}$.
:::

:::{prf:proof}
(1): It is clear that $\ell _{1}\left( G,L_{G}\right)$ is $\boldsymbol{
\Sigma }_{2}^{0}$ in $G^{\mathbb{N}}$. Since $\ell _{1}\left( G,L_{G}\right)$ is a dense, proper subgroup of $G^{\mathbb{N}}$, it is not closed.
A $G_\delta$ subgroup is closed, by the argument in the proof
of {prf:ref}`thm-cc-characterize-solecki`; hence it is not
$\boldsymbol\Pi^0_2$ either.

(2): We have that $\left( g_{n}\right) _{n\in \mathbb{N}}\in \mathrm{bv}
_{0}\left( G,L_{G}\right)$ if and only if

$$
\sum_{n\in \mathbb{N}}L_{G}\left( g_{n+1}^{-1}g_{n}\right) <+\infty
$$

and for all $\varepsilon >0$ and $n_{0}\in \mathbb{N}$ there exists $n\geq
n_{0}$ such that $L_{G}\left( g_{n}\right) <\varepsilon$. This shows that $\mathrm{bv}_{0}\left( G,L_{G}\right)$ is $D(\boldsymbol{\Pi }_{2}^{0})$ in $G^{\mathbb{N}}$. By {prf:ref}`lem-cc-difference`, it remains to show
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
\varepsilon$. Define for $N\in \mathbb{N}$, $x^{\left( N\right) }\in
\mathrm{bv}_{0}\left( G,L_{G}\right)$ by setting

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
N}}$, we have that $x\in \mathrm{bv}_{0}\left( G,L_{G}\right)$, which is a
contradiction to the fact that $L_{G}\left( g\right) >0$.

(3): By definition, we have that $\mathrm{c}\left( G\right)$ is $\boldsymbol{\Pi }_{3}^{0}$ in $G^{\mathbb{N}}$. By {prf:ref}`thm-cc-polishable-complexity`, it suffices to prove that $\mathrm{c}\left(
G\right)$ is not potentially $\boldsymbol{\Sigma }_{3}^{0}$. Let $E_{0}$ be
the relation of tail equivalence in $2^{\mathbb{N}}$, and let $E_{0}^{
\mathbb{N}}$ be the corresponding product equivalence relation on $\left( 2^{
\mathbb{N}}\right) ^{\mathbb{N}}=2^{\mathbb{N}\times \mathbb{N}}$. The finite-support subgroup of $(\mathbb Z/2\mathbb Z)^{\mathbb N}$ is dense, proper, and $\boldsymbol\Sigma^0_2$, hence has rank $1$. {prf:ref}`lem-cc-product2` gives exact $\boldsymbol\Pi^0_3$ complexity for its countable power. Its coset relation is $E_0^{\mathbb N}$, so {prf:ref}`thm-cc-polishable-complexity` excludes potential $\boldsymbol\Sigma^0_3$ complexity.

Thus, it suffices to define a Borel function
$2^{\mathbb{N}\times \mathbb{N}
}\rightarrow G^{\mathbb{N}}$ that is a Borel reduction from
$E_{0}^{\mathbb{N
}}$ to the coset relation of $\mathrm{c}\left( G\right)$ inside
$G^{\mathbb{
N}}$. Fix a bijection
$\left\langle \cdot ,\cdot \right\rangle :\mathbb{N}\times \mathbb{N}
\rightarrow \mathbb N$
such that, if $n\leq n^{\prime }$ and $m\leq m^{\prime
}$, then
$\left\langle n,m\right\rangle \leq \left\langle n^{\prime
},m^{\prime }\right\rangle$. Fix also
a sequence $\left( g_{n}\right)
_{n\in \mathbb{N}}$ in $G$ such that
$0<L_{G}\left( g_{n}\right) <2^{-(n+1)}$ for every $n\in \mathbb{N}$. Define
$\Xi :2^{\mathbb{N}\times \mathbb{N}
}\rightarrow G^{\mathbb N }$, $\varphi \mapsto a$ by
setting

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

Suppose that $\varphi E_{0}^{\mathbb{N}}\psi$. Thus we have that for every $n\in \mathbb{N}$ there exists $M_{n}\in \mathbb{N}$ such that $\varphi
\left( n,m\right) =\psi \left( n,m\right)$ for $m\geq M_{n}$. Fix $\varepsilon >0$ and fix $N\in \mathbb{N}$ such that $2^{-N}<\varepsilon$.
Define then

$$
M=\max \left\{ M_{n}:n<N\right\} \text{.}
$$

We claim that for $k\geq \left\langle N,M\right\rangle$ we have that $L_{G}\left( a_{k}^{-1}b_{k}\right) <\varepsilon$. Indeed, suppose that $k\geq \left\langle N,M\right\rangle$. Then $k=\left\langle n,m\right\rangle$ for some $n,m\in \mathbb{N}$. If $n\geq N$ then we have that

$$
\begin{aligned}
L_{G}\left( a_{k}^{-1}b_{k}\right) &\leq L_{G}\left( a_{k}\right)
+L_{G}\left( b_{k}\right) \\
&\leq 2L_{G}\left( g_{n}\right) <2^{-n}\leq 2^{-N}<\varepsilon \text{.}
\end{aligned}
$$

If $n<N$ then we must have that $m\geq M\geq M_{n}$, and hence $\varphi
\left( n,m\right) =\psi \left( n,m\right)$ and $a_{k}=b_{k}$. This shows
that $a^{-1}b\in \mathrm{c}\left( G\right)$.

Conversely, suppose that $a^{-1}b\in\mathrm c(G)$. Its difference
sequence has a subsequence tending to $1_G$, obtained by choosing
pairing indices whose first coordinates tend to infinity, since
$g_n\to1_G$. Thus the limit of the whole convergent sequence is
$1_G$. Fix $n_{0}\in \mathbb{N}$. Then we have that there exists $k_{0}\in \mathbb{N}$
such that for $k\geq k_{0}$, $L_{G}\left( a_{k}^{-1}b_{k}\right)
<L_{G}\left( g_{n_{0}}\right)$. Thus, for $k\geq k_{0}$, if $k=\left\langle
n_{0},m\right\rangle$ for some $m\in \mathbb{N}$, we must have $a_{k}=b_{k}$
and $\varphi \left( n_{0},m\right) =\psi \left( n_{0},m\right)$. Thus, if $m_{0}\in \mathbb{N}$ is such that $\left\langle n_{0},m_{0}\right\rangle
\geq k_{0}$, we must have that $\varphi \left( n_{0},m\right) =\psi \left(
n_{0},m\right)$ for all $m\geq m_{0}$. As this holds for every $n_{0}\in
\mathbb{N}$, $\varphi E_{0}^{\mathbb{N}}\psi$, concluding the proof.
:::

:::{prf:corollary}
:label: cor-cc-basic-complexity

For every $0<\gamma \leq\alpha$, $P_{\gamma }$
is a proper subgroup of $P_{<\gamma }$. The complexity class of $S_{\alpha }$
, $D_{\alpha }$, $P_{\alpha }$, respectively, inside $P_{<\alpha }$ is $\boldsymbol{\Sigma }_{2}^{0}$, $D(\boldsymbol{\Pi }_{2}^{0})$, and $\boldsymbol{\Pi }_{3}^{0}$, respectively.
:::

:::{prf:proof}
Fix $0<\gamma \leq\alpha$ and $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$
. By {prf:ref}`lem-cc-proper` there exists $x\in P_{<\gamma }$ such that $\boldsymbol{x}\left( n;\beta \right)$ is not convergent. Such an $x$ does
not belong to $P_{\gamma }$, thus showing that $P_{\gamma }$ is a proper
subgroup of $P_{<\gamma }$.

We now prove the assertion about $P_{\alpha }$, as the other assertions are
proved in a similar fashion. Recall that $I_{\alpha }^{\alpha }=\left\{
\left( \varnothing ;\varnothing \right) \right\}$. Define

$$
H=\left\{ x\in G^{I_{<\alpha }^{\alpha }}:\left( x\left( k;\alpha _{k}\right) \right)
_{k\in \mathbb{N}}\in \mathrm{c}\left( G\right) \right\} \text{.}
$$

By {prf:ref}`lem-cc-complexity-sequences` we have that $\boldsymbol{\Pi }
_{3}^{0}$ is the complexity class of $H$ in $G^{I_{<\alpha }^{\alpha }}$ and of $\mathrm{c}\left( G\right)$ in $G^{\mathbb{N}}$.

By {prf:ref}`lem-cc-proper` there exists a continuous group homomorphism $\Phi :G^{I_{<\alpha }^{\alpha }}\rightarrow P_{<\alpha }$ such that $\Phi \left(
x\right) \left( k;\alpha _{k}\right) =x\left( k;\alpha _{k}\right)$ for
every $k\in \mathbb{N}$, and hence $\Phi ^{-1}\left( P_{\alpha }\right) =H$.
Similarly, the function $\Psi :P_{<\alpha }\rightarrow G^{\mathbb{N}}$, $x\mapsto \boldsymbol{x}\left( \alpha \right)$ is a continuous group
homomorphism such that $\Psi ^{-1}\left( \mathrm{c}\left( G\right) \right)
=P_{\alpha }$. Thus, $\boldsymbol{\Pi }_{3}^{0}$ is the complexity class of $P_{\alpha }$ in $P_{<\alpha }$.
:::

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

:::{prf:proof}
Put $\rho=\lambda+n$, so $1+\rho=\alpha$.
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

In Item (3) the relative classes in the last Solecki stage do not
decide the class of $S_{1+\lambda+n}$; the proof uses the two-stage
test of {prf:ref}`thm-cc-complexity`(2d).

(sec-cc-relative-lower-bounds)=
### Realisation in an arbitrary Polish target

:::{prf:theorem}
:label: thm-cc-main

Let $\xi\in\mathcal I_{\mathbb Z}$ and let $G$ be a nontrivial
Polish group. There exists a nonopen abelian CLI Polish subgroup $H$ of
$G^{\mathbb N}$ with
$\ell_{\boldsymbol\Delta}(G^{\mathbb N}/H)=\xi$.
:::

:::{prf:proof}
Over an abelian base, the groups of {prf:ref}`thm-cc-complexityp`,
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
$K^{\mathbb N}$ also follows from {prf:ref}`thm-hjorth-unbounded`: every
uncountable abelian Polish group has Polish subgroups of arbitrarily
high Borel complexity. Indeed,
$K^{\mathbb N}$ contains the uncountable abelian Polish group
$A^{\mathbb N}$ as a closed subgroup, and Solecki stages computed in a
closed subgroup containing $H$ agree with those computed in the
ambient group, by {prf:ref}`thm-cc-characterize-solecki`.
Moreover, if a Polish subgroup $H$ of a Polish group $G$ has Solecki
rank $\rho$ and $\alpha\leq\rho$, then $s_\alpha^H(G)$ has Solecki
rank exactly $\alpha$, again by the minimality in
{prf:ref}`thm-cc-characterize-solecki`. What
{prf:ref}`thm-cc-main` adds is the exact complexity class at
each rank, that is, every index in $\mathcal I_{\mathbb Z}$. The groups
$K^{\mathbb N}$ contain uncountable closed abelian subgroups, so
{prf:ref}`thm-cc-main` does not bear, beyond the
abelian case, on the
question whether every uncountable Polish group contains
Polish subgroups of every prescribed rank.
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

Recall that a (pseudo-)ultralength function on a group $H$ is a (pseudo-)length function $L$
such that
$L\left( hh^{\prime }\right) \leq
\max \left\{ L\left( h\right) ,L\left( h^{\prime }\right) \right\}$
for $h,h^{\prime }\in H$. A Polish group $G$ is non-Archimedean if and only if it admits a
compatible ultralength function. We now give the non-Archimedean realisation.

Let $G$ be a nontrivial countable discrete group, as in
{prf:ref}`thm-cc-nonarch-cli-realization` below. For this construction we may replace $G$ by any of its nontrivial
cyclic subgroups: the resulting ambient countable power is a closed
subgroup of the original target. Thus we may assume that $G$ is
abelian. Define $H:=G^{\mathbb N}$. This is a non-Archimedean CLI group. The
topology on $H$ is induced by the ultralength function

$$
L_{H}\left( \left( g_{n}\right) _{n\in \mathbb{N}}\right) =\exp \left( -\min
\left\{ n\in \mathbb{N}:g_{n}\neq 1_{G}\right\} \right) \text{.}
$$

Notice that the subgroup $\mathrm{c}\left( H\right)$ of $H^{\mathbb{N}}$ of
convergent sequences is a non-Archimedean CLI Polish subgroup of $H^{
\mathbb{N}}$ of complexity class $\boldsymbol{\Pi }_{3}^{0}$ with topology
induced by the ultralength function

$$
L_{\infty }\left( \left( h_{n}\right) _{n\in \mathbb{N}}\right) =\max
\left\{ L_{H}\left( h_{n}\right) :n\in \mathbb{N}\right\} \text{.}
$$

The subgroup $\sigma \left( H\right)$ of $H^{\mathbb{N}}$ consisting of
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

Fix $\alpha <\omega _{1}$. We define by recursion on $\gamma \leq \alpha$ a
decreasing sequence $\left( F_{\gamma }\right) _{\gamma \leq\alpha }$ of
non-Archimedean Polish subgroups of $H^{I_{0}^{\alpha }}$. We also
recursively define, for $x\in F_{\gamma }$ and $\left( n;\beta \right) \in
I_{\leq\gamma}^{\alpha }$, the values $x\left( n;\beta \right) \in H$. We set $F_{0}=H^{I_{0}^{\alpha }}$. If $F_{\delta }$ has been defined for every $\delta <\gamma$, define $F_{<\gamma }=\bigcap_{\delta <\gamma }F_{\delta }$
. Let $F_{\gamma }$ contain those $x\in F_{<\gamma }$ such that, for every $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$, the sequence $\boldsymbol{
x}\left( n;\beta \right) :=\left( x\left( k,n;\gamma _{k},\beta \right)
\right) _{k\in \omega }$ is convergent in $H$. For $x\in F_{\gamma }$ and $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$, we define $x\left(
n;\beta \right)$ to be the limit of $\boldsymbol{x}\left( n;\beta \right)$
. Then we have that the non-Archimedean Polish group topology on $F_{\gamma
}$ is induced by the restriction of the continuous pseudo-ultralength
functions on $F_{\delta }$ for $\delta <\gamma$ together with the
pseudo-ultralength function

$$
L_{\gamma }^{\left( n;\beta \right) }\left( x\right) =L_{\infty }\left(
\boldsymbol{x}\left( n;\beta \right) \right)
$$

for $\left( n;\beta \right) \in I_{\gamma }^{\alpha }$. This concludes the
recursive definition of the non-Archimedean Polish subgroups $F_{\gamma
}$ of $H^{I_{0}^{\alpha }}$ for $\gamma \leq \alpha$. Notice that in
particular $F_{\alpha }$ contains the elements $x\in F_{<\alpha }$ such that
$\boldsymbol{x}\left( \alpha \right) :=\left( x\left( n,\alpha _{n}\right)
\right) _{n\in \mathbb{N}}$ belongs to $c\left( H\right)$. Define $Z_{\alpha }$ to contain those elements $x\in F_{<\alpha }$ such that $\boldsymbol{x}\left( \alpha \right)$ belongs to $\sigma \left( H\right)$.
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
=1+\lambda +n$ where $\lambda <\omega _{1}$ is either limit or zero and $n<\omega$.

1. If $n=0$ and $\lambda$ is limit, then $F_{<\lambda }$ has Solecki
   rank $\lambda$ and complexity class $\boldsymbol{\Pi }_{\lambda }^{0}$ in $H^{I_{0}^{\alpha }}$.
2. If $n=0$, then $Z_{1+\lambda }$ and $F_{1+\lambda }$ have Solecki rank
   $\lambda +1$ in $H^{I_{0}^{\alpha }}$, and complexity class $\boldsymbol{
   \Sigma }_{1+\lambda +1}^{0}$ and $\boldsymbol{\Pi }_{1+\lambda +2}^{0}$,
   respectively;
3. if $n\geq 1$, then $Z_{1+\lambda+n }$ and $F_{1+\lambda+n }$ have Solecki
   rank $\lambda +n+1$ in $H^{I_{0}^{\alpha }}$, and complexity class $D(
   \boldsymbol{\Pi }_{1+\lambda +n+1}^{0})$ and $\boldsymbol{\Pi }_{1+\lambda
   +n+2}^{0}$, respectively.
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

:::{prf:theorem}
:label: thm-cc-nonarch-cli-realization

Let $\xi\in\omega_1[1/2]$ and let $G$ be a nontrivial countable
discrete group. There exists a nonopen non-Archimedean CLI Polish subgroup
$N$ of $G^{\mathbb N}$ with
$\ell_{\boldsymbol\Delta}(G^{\mathbb N}/N)=\xi$.
:::

:::{prf:proof}
{prf:ref}`thm-cc-complexitynap` proves {prf:ref}`thm-cc-nonarch-cli-realization`, since
a countable power of $H$ is isomorphic to $G^{\mathbb N}$.
:::

(sec-cc-classification-theorem)=
## The classification of Polish subgroups

The upper bounds of [](#sec-cc-complexity-polishable) and the realisations of
[](#sec-cc-existence) and of [](#sec-operator-ranges) combine into the
classification of the complexity classes of Polish subgroups.

:::{prf:theorem}
:label: thm-cc-polish-subgroup-classification

Let $G$ be a Polish group and $H$ a nonopen Polish subgroup of $G$. Then
$\ell_{\boldsymbol\Delta}(G/H)\in\omega_1^{\boldsymbol\Delta}$, and the
complexity class of $H$ in $G$ is the class in the last column of the table of
fractional indices at this index. Conversely, every index in
$\omega_1^{\boldsymbol\Delta}$ is the Borel index of a nonopen Polish subgroup
of some Polish group, and every index in $\mathcal I_{\mathbb Z}$ is the Borel
index of a nonopen Polish subgroup of $\mathbb{Z}^{\mathbb{N}}$.
:::

:::{prf:proof}
Translate between indices and their exact pointclasses using the table of
fractional indices. For a nonopen Polish subgroup $H$ of $G$, the indices
displayed in {prf:ref}`thm-cc-complexity` lie in
$\omega_1^{\boldsymbol\Delta}$, and the table gives the complexity class at each
of them. For the converse it suffices to realise each index. The abelian
constructions of {prf:ref}`thm-cc-complexityp`, with a countable discrete
abelian base replaced first by its countable power, realise every index in
$\mathcal I_{\mathbb Z}$ in $\mathbb Z^{\mathbb N}$. Closed nonopen subgroups
give the first closed level. {prf:ref}`thm-cc-additive-ranges` supplies every
remaining successor additive class in a Hilbert target.
:::

Rounding the Borel index up to an ordinal recovers the Solecki rank:
$\operatorname{rank}_{\mathrm{Sol}}(H,G)=\min\{\alpha<\omega_1:\ell_{\boldsymbol\Delta}(G/H)\leq\alpha\}$
(see the discussion after {prf:ref}`thm-cc-complexity`). Read through the table, the converse
assertion therefore says that for every countable ordinal $\rho$ each class listed for $\rho$ in
{prf:ref}`thm-cc-solecki-rank-classes` is the complexity class of a nonopen Polish subgroup of
Solecki rank $\rho$ of some Polish group, and that all of them except
$\boldsymbol\Sigma^0_{1+\rho}$ with $\rho-1$ a successor occur among the Polish subgroups of
$\mathbb{Z}^{\mathbb{N}}$. The indices outside $\mathcal I_{\mathbb Z}$ are the
$\sigma+1/2-\varepsilon$ with $\sigma$ a successor; each of them is the Borel index of a Banach
subspace of $\ell_2$ ({prf:ref}`thm-cc-successor-additive`).

:::{prf:theorem} Realisations in countable powers
:label: thm-cc-powers

Let $G$ be a nontrivial Polish group. For every
$\xi\in\mathcal I_{\mathbb Z}$ there is a nonopen abelian Polish subgroup $H$
of $G^{\mathbb{N}}$ with $\ell_{\boldsymbol\Delta}(G^{\mathbb{N}}/H)=\xi$,
whose Polish group topology admits a compatible complete left-invariant
metric. If $G$ is countable and discrete, then for every
$\xi\in\omega_1[1/2]$ there is a nonopen non-Archimedean Polish subgroup $N$
of $G^{\mathbb{N}}$ with $\ell_{\boldsymbol\Delta}(G^{\mathbb{N}}/N)=\xi$,
again with a compatible complete left-invariant metric.
:::

:::{prf:proof}
These are {prf:ref}`thm-cc-main` and {prf:ref}`thm-cc-nonarch-cli-realization`.
:::

:::{prf:remark} Polish subgroups of every rank
:label: rem-cc-farah-solecki-question

It has been asked whether every uncountable Polish group contains Polish
subgroups of every Solecki rank. {prf:ref}`thm-hjorth-unbounded` gives a positive answer for abelian groups, and hence for every Polish group with an uncountable
abelian subgroup, since the closure of such a subgroup is abelian. This does not settle the question:
there are uncountable Polish groups all of whose abelian subgroups are discrete, even closed subgroups of
$S_\infty$, and for such a group the theorem gives no information. The answer is also positive for
uncountable solvable Polish groups, and for every Polish group that has a continuous homomorphism onto an
uncountable abelian Polish group. For ranks alone,
{prf:ref}`thm-hjorth-unbounded` already gives Polish subgroups of every Solecki rank in
$G^{\mathbb{N}}$ for every nontrivial Polish group $G$; what
{prf:ref}`thm-cc-powers` adds is the exact complexity class at each rank.
Since $G^{\mathbb{N}}$ contains an uncountable closed abelian subgroup, these
results do not bear on the question beyond the abelian case.
:::

:::{prf:remark} The successor additive classes
:label: rem-cc-corrigendum

The successor additive classes
$\boldsymbol{\Sigma}^0_{1+\rho}$, with $\rho-1$ a successor, cannot be left out of the
classification,
since they occur ({prf:ref}`thm-cc-successor-additive`). The two-stage test of
{prf:ref}`thm-cc-solecki-rank-classes` and
{prf:ref}`cor-cc-two-stage-test`, through the subgroup
$s^H_{\rho-2}(G)$, decides the alternative between the additive and the
difference class. The realisations in
$G^{\mathbb{N}}$ hold for every nontrivial Polish group $G$
({prf:ref}`thm-cc-powers`); it is not assumed that $G$ admits a
compatible complete left-invariant metric.
:::

% history

The comparison of a canonical approximation with the Borel hierarchy goes back at least to 1976,
when Saint Raymond attached to a Fréchet subspace of a Fréchet space its degree (Définition 18
of {cite}`SaintRaymond1976`) and a canonical approximation (Théorème 31 and Corollaire 53 of
{cite}`SaintRaymond1976`), and proved the linear form of the rank criterion that
{prf:ref}`thm-cc-saint-raymond-rank` extends to Polish subgroups (Corollaire 45 and Théorème 54
of {cite}`SaintRaymond1976`). The text keeps the indexing of Borel functions of that paper (p.
216 of {cite}`SaintRaymond1976`), which differs at infinite ordinals from the one in the book of
Kechris (Definition 24.2 and Theorem 24.3 of {cite}`Kechris1995`).

Solecki extended the canonical approximation to Polish subgroups in 1999 {cite:p}`Solecki1999`. In
2006 Farah and Solecki compared its length with the least multiplicative class of the subgroup
(Theorem 3.1 of {cite}`FarahSolecki2006`). The results of [](#sec-cc-complexity-solecki) on the
Borel classes of Solecki subgroups are essentially in that paper, and the text takes two of their
steps from it. Their general form is in Section 5 of {cite}`LupiniJEMS2026`. The notation for Vaught
transforms is that of Gao (Section 3.2 of {cite}`Gao2009`). Also in 2006, Tsankov showed for
zero-dimensional groups that a Polish subgroup is $\boldsymbol\Pi^0_3$ exactly when its open sets
are relatively $\boldsymbol\Sigma^0_2$ (Proposition 4.6 of {cite}`Tsankov2006`). The proof of
{prf:ref}`thm-cc-saint-raymond-rank` adapts this argument, and the neighbourhood basis of
{prf:ref}`prop-cc-pi3-local` is in the same paper (Lemma 4.5 and the proof of Proposition 4.6 of
{cite}`Tsankov2006`). For ranges of injective operators between separable Fréchet spaces, the last
assertion of that proposition and {prf:ref}`lem-cc-delta-complexity2` had been proved by Banakh,
Dobrowolski, and Plichko in 2000 (Theorem 1.3 of {cite}`BDP2000`).

Hjorth, Kechris, and Louveau determined in 1998 the potential classes of the Borel equivalence
relations induced by Borel actions of closed subgroups of $S_\infty$; they are the classes listed in
{prf:ref}`thm-allison-spectrum`, and from $\boldsymbol\Pi^0_3$ on each of them occurs for the
countable power of a direct sum of countably many groups of order $2$ (Theorem 5.8 of
{cite}`HKL1998`). For non-Archimedean subgroups the list of {prf:ref}`thm-cc-classifiable-classes`
is implicit in their results, with realisations in $\mathbb{Z}_2^{\mathbb{N}}$ (Theorem 1,
Propositions 5.1–5.2, and Section 5 of {cite}`HKL1998`). The collapse of potential classes is
Theorem 4.1(ii),(iii) of {cite}`HKL1998`. For positive limits {prf:ref}`thm-hkl-nonarchimedean`
follows from it; the case $\lambda=0$ is in Proposition 6.9 of {cite}`LupiniJEMS2026`, where the
whole statement is credited to them, and the proof given here is that of Proposition 6.6 of
{cite}`LupiniPolishSubgroupsArXiv2026`. Allison asked which of these classes occur for a single
group, and {prf:ref}`thm-allison-spectrum` comes from Allison's preprint {cite:p}`Allison2020`,
which also has {prf:ref}`lem-cc-css-borel-target` (Corollary 2.10 of {cite}`Allison2020`).
{prf:ref}`thm-cc-countable-structures` is Lupini's (Theorem 13 of {cite}`LupiniCorrigendum2026`).
Its proof uses the relations $T(\alpha)$ of Friedman (p. 62 of {cite}`Friedman2000`), to which every
Borel relation classifiable by countable structures reduces (Theorem 1.5 of {cite}`Friedman2000`), a
theorem of Kechris and Macdonald on idealistic relations {cite:p}`KechrisMacdonald2016`, and results
on Borel actions in the book of Becker and Kechris {cite:p}`BeckerKechris1996`. The theorem of
Kechris and Macdonald also enters {prf:ref}`cor-cc-coset-bijection`, in the form given to it by
Bergfalk, Lupini, and Panagiotopoulos {cite:p}`BergfalkLupiniPanagiotopoulos2024b`.

Lupini classified the complexity classes of all Polish subgroups in an article posted on arXiv in
2022 and published in 2026 {cite:p}`LupiniJEMS2026`. Some of its statements are wrong or
incomplete, and were corrected in a Corrigendum {cite:p}`LupiniCorrigendum2026`, which also has
the results on maps between coset spaces, from {prf:ref}`cor-cc-coset-bijection` to
{prf:ref}`cor-cc-solecki-isomorphism` (Corollaries 4 and 7–9 of {cite}`LupiniCorrigendum2026`).
The criterion for potentially $\boldsymbol\Sigma^0_2$ coset relations (Theorem 3.3(2) of
{cite}`LupiniJEMS2026`) fails by {prf:ref}`ex-cc-bv`. The assertion that every
$\boldsymbol\Sigma^0_3$ Polish subgroup is $D(\boldsymbol\Pi^0_2)$ (Lemma 6.5 of
{cite}`LupiniJEMS2026`) fails by {prf:ref}`cor-cc-additive-counterexample`. The list of classes at
successor ranks (Theorem 6.1(2b) of {cite}`LupiniJEMS2026`) lacks the additive class of
{prf:ref}`thm-cc-complexity`(2d). The same corrections apply to the restatements for abelian
groups in a paper of 2024 (Theorem 4.18(2b) of {cite}`Lupini2024Heart`; Propositions 4.10 and 4.12
of {cite}`Lupini2024Heart`), which also has the abelian case of
{prf:ref}`cor-cc-solecki-isomorphism`(1) (Theorem 4.17, p. 23 of {cite}`Lupini2024Heart`).
{prf:ref}`rem-cc-rank-zero-products` supplies a qualification to Lemma 5.7 of
{cite}`LupiniJEMS2026`, and the Banach tree spaces of Section 10 of {cite}`LupiniJEMS2026` need a
second condition at limit stages.

The text follows the second arXiv version of the article {cite:p}`LupiniPolishSubgroupsArXiv2026`,
which incorporates these corrections with proofs. New in it are the two-stage test of
{prf:ref}`cor-cc-two-stage-test`, which settles an alternative that the Corrigendum left open, the
proof by finite truncations of the computation of the Solecki subgroups of the sequence groups in
[](#sec-cc-existence), which is already in Proposition 8.7 of {cite}`LupiniJEMS2026` for the groups
that the classification uses, the proof of the class of $S_{1+\lambda+n}$ in
{prf:ref}`thm-cc-complexityp`(3) (Theorem 9.3(3) of {cite}`LupiniPolishSubgroupsArXiv2026`), which
was only stated in Theorem 8.3(3) of {cite}`LupiniJEMS2026`, the realisations in $G^{\mathbb{N}}$
without the assumption that $G$ admits a compatible complete left-invariant metric (for this class
of groups see also Malicki {cite:p}`Malicki2011`), and the Borel index (Subsection 1.6 of
{cite}`LupiniPolishSubgroupsArXiv2026`). That the index measures the potential class of the coset
relation is Theorem 3.3 of {cite}`LupiniPolishSubgroupsArXiv2026`. The fractional ordinals come from
a preprint of LogicArtificialis on $C^*$-algebras (Sections 2.1–2.2 of
{cite}`LupiniDerivationLength2026`), where the Borel index is called the Borel class. The
Corrigendum, the second arXiv version, and the preprints of Lupini and Allison have not been
refereed.

Farah and Solecki asked whether every uncountable Polish group contains Polish subgroups of every
prescribed rank, and noted that Hjorth's theorem gives a positive answer for abelian groups
(Question 6.1, p. 540 of {cite}`FarahSolecki2006`). Hjorth, who worked from a preprint of their
paper, presented the theorem as a partial answer and conjectured that there is an uncountable Polish
group all of whose abelian subgroups are discrete (Introduction and Conjecture 4.1 of
{cite}`Hjorth2006`). Ding and Gao proved the conjecture in 2007 and extended Hjorth's theorem to
uncountable solvable groups (Theorems 1.3, 1.4, and 1.6, pp. 888–889 of {cite}`DingGao2007`). For
further applications to subgroups see also Subsection 8.6 of {cite}`LupiniOperatorImages2026`.
