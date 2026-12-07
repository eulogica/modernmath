(sec-n-groups)=
# N-groups and ideals of near-rings

Groups on which a near-ring acts, the N-groups, play the part of modules.
Ideals of near-rings and of N-groups are defined so that they are exactly
the kernels of homomorphisms; because one distributive law is missing, the
definition of a left ideal differs from that of a submodule, and the two
notions agree only for zero-symmetric near-rings. For near-rings of maps
the ideal structure is extreme: $M_0(\Gamma)$ is simple for every group
$\Gamma$.

:::{prf:definition} N-group
:label: def-n-group

Let $N$ be a near-ring. An *$N$-group* is a group $(\Gamma,+)$, with
neutral element $o$, together with a map $N\times\Gamma\to\Gamma$,
$(n,\gamma)\mapsto n\gamma$, such that $(n+n')\gamma=n\gamma+n'\gamma$ and
$(nn')\gamma=n(n'\gamma)$ (Definition 1.17 of {cite}`Pilz1983`). Examples are
$N$ itself, modules over rings, and every group $\Gamma$ as an
$M(\Gamma)$-group (Examples 1.18 of {cite}`Pilz1983`). An *$N$-subgroup* is
a subgroup $A$ with $NA\subseteq A$, and $N$-homomorphisms are the group
homomorphisms $h$ with $h(n\gamma)=nh(\gamma)$ (Definitions 1.21
and 1.25 of {cite}`Pilz1983`). The $N$-group is *faithful* if $n\Gamma=\{o\}$
only for $n=0$ (Definition 1.47 of {cite}`Pilz1983`). For his left near-rings
Meldrum uses right modules, which he introduces as representations
$R\to M(G)$ (Definition 2.1 of {cite}`Meldrum1985`).
:::

:::{prf:definition} Ideals
:label: def-near-ring-ideal

Let $N$ be a near-ring and $\Gamma$ an $N$-group. A normal subgroup $I$ of
$(N,+)$ is an *ideal* of $N$ if $IN\subseteq I$ and
$n(n'+i)-nn'\in I$ for all $n,n'\in N$ and $i\in I$; it is a *right
ideal* if the first condition holds and a *left ideal* if the second
does. A normal subgroup $A$ of $\Gamma$ is an *ideal* of $\Gamma$ if
$n(\gamma+\delta)-n\gamma\in A$ for all $n\in N$, $\gamma\in\Gamma$ and
$\delta\in A$ (Definition 1.27 of {cite}`Pilz1983`). The left ideals of $N$ are
the ideals of the $N$-group $N$, and a subgroup is an ideal exactly when
congruence modulo it is compatible with the operations, so that factor
near-rings $N/I$ and factor $N$-groups $\Gamma/A$ are defined
(Remarks 1.28 of {cite}`Pilz1983`). A near-ring or an $N$-group is
*simple* if its only ideals are the trivial ones
(Definition 1.36 of {cite}`Pilz1983`). In Meldrum's left-handed convention an
ideal is a normal subgroup $I$ with $RI\subseteq I$ and $(r+i)s-rs\in I$
(Definition 1.21 of {cite}`Meldrum1985`).
:::

:::{prf:proposition}
:label: prop-near-ring-ideals

Let $N$ be a near-ring.

1. The ideals of $N$ are exactly the kernels of homomorphisms $h$ of
     near-rings, and then $N/\ker h\cong h(N)$; the same holds for $N$-groups
     (Theorem 1.29 of {cite}`Pilz1983`). Meldrum proves these statements for left
     near-rings (pp. 14–17 of {cite}`Meldrum1985`).
1. $N_0$ is a left ideal of $N$, but not in general a right ideal: in
     $M(\mathbb{R})$ the identity lies in $M_0(\mathbb{R})$, while its product
     with the constant map $1$ does not. The constant part $N_c$ satisfies
     $NN_c\subseteq N_c$ and $N_cN\subseteq N_c$, but need not be a normal
     subgroup: $M_c(\Gamma)$ is normal in $M(\Gamma)$ if and only if $\Gamma$
     is abelian (Proposition 1.32 of {cite}`Pilz1983`).
1. $N$ is zero-symmetric if and only if every left ideal of $N$ is an
     $N$-subgroup of $N$; if $N$ is zero-symmetric, every ideal of an
     $N$-group is an $N$-subgroup (Proposition 1.34 of {cite}`Pilz1983`). For this
     reason Pilz avoids the terms near-module and submodule: in general the
     ideals of an $N$-group are not $N$-subgroups (Remark 1.33 of {cite}`Pilz1983`).
1. If $\Gamma$ is a faithful $N$-group, then $n\mapsto(\gamma\mapsto
     n\gamma)$ embeds $N$ in $M(\Gamma)$; every near-ring has a faithful
     $N$-group (Proposition 1.48 and Theorem 1.89 of {cite}`Pilz1983`).
:::

:::{prf:proposition}
:label: prop-centraliser-near-ring

For a group $\Gamma$ and a set $S$ of endomorphisms of $\Gamma$, the maps
commuting with every element of $S$ form a subnear-ring
$M_S(\Gamma)=\{f\in M(\Gamma):f\circ s=s\circ f\text{ for all }s\in S\}$
of $M(\Gamma)$, with $M_{\{\mathrm{id}\}}(\Gamma)=M(\Gamma)$ and
$M_{\{0\}}(\Gamma)=M_0(\Gamma)$ (Examples 1.4 of {cite}`Pilz1983`). Every
near-ring $N$ with identity is of this form: $N\cong M_S(N,+)$, where $S$
is the set of right multiplications $x\mapsto xr$. Meldrum proves this
theorem of Maxson and Smith in his left-handed convention
(Theorem 2.8 of {cite}`Meldrum1985`); the proof below is the
mirror image of his.
:::

:::{prf:proof}
By right distributivity each $\rho_r\colon x\mapsto xr$ is an endomorphism
of $(N,+)$. Let $\lambda_n\colon x\mapsto nx$. Then $\lambda_n\circ
\rho_r=\rho_r\circ\lambda_n$ by associativity, $\lambda_{n+n'}=
\lambda_n+\lambda_{n'}$ by right distributivity, and $\lambda_{nn'}=
\lambda_n\circ\lambda_{n'}$, so $n\mapsto\lambda_n$ is a homomorphism into
$M_S(N,+)$, injective since $\lambda_n(1)=n$. If $f\in M_S(N,+)$, then
$f(x)=f(\rho_x(1))=\rho_x(f(1))=f(1)x$, so $f=\lambda_{f(1)}$
(Theorem 2.8 of {cite}`Meldrum1985`).
:::

:::{prf:theorem}
:label: thm-map-near-rings-simple

Let $\Gamma$ be a group.

1. The near-ring $M_0(\Gamma)$ is simple (Theorem 7.30 of {cite}`Pilz1983`).
1. There are no subnear-rings strictly between $M_0(\Gamma)$ and
     $M(\Gamma)$ (Theorem 7.32 of {cite}`Pilz1983`).
1. The near-ring $M(\Gamma)$ is simple if and only if $\Gamma$ does not
     have exactly two elements; if it has two, $M_c(\Gamma)$ is the only
     non-trivial ideal (Example 7.31 and Theorem 7.33 of {cite}`Pilz1983`).
1. $M_0(\Gamma)$ satisfies the descending chain condition on left
     ideals if and only if it satisfies the ascending one, if and only if
     $\Gamma$ is finite (Corollary 7.19 of {cite}`Pilz1983`).
1. If $\Gamma$ is finite, the left ideals of $M_0(\Gamma)$ are exactly
     the annihilators $\{f\in M_0(\Gamma):f(\Delta)=\{o\}\}$ of subsets
     $\Delta\subseteq\Gamma$; the minimal ones are the annihilators of the sets
     $\Gamma\setminus\{\delta\}$ with $\delta\neq o$, and the maximal ones the
     annihilators of single elements $\gamma\neq o$
     (Corollary 7.28 of {cite}`Pilz1983`).

Pilz attributes (1) and (3) to Berman and Silverman and to Meldrum, (2) to
Berman and Silverman, (4) to Heatherly and to M. Johnson, and the
description of the maximal left ideals behind (5) to M. Johnson
(Section 7b of {cite}`Pilz1983`).
:::
