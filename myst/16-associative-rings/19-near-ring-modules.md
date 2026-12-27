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
$(nn')\gamma=n(n'\gamma)$. Examples are
$N$ itself, modules over rings, and every group $\Gamma$ as an
$M(\Gamma)$-group. An *$N$-subgroup* is
a subgroup $A$ with $NA\subseteq A$, and $N$-homomorphisms are the group
homomorphisms $h$ with $h(n\gamma)=nh(\gamma)$. The $N$-group is *faithful* if $n\Gamma=\{o\}$
only for $n=0$. An $N$-group structure on $\Gamma$ is the same as a homomorphism
$N\to M(\Gamma)$, a *representation* of $N$; for left near-rings one uses right modules instead.
:::

:::{prf:definition} Ideals
:label: def-near-ring-ideal

Let $N$ be a near-ring and $\Gamma$ an $N$-group. A normal subgroup $I$ of
$(N,+)$ is an *ideal* of $N$ if $IN\subseteq I$ and
$n(n'+i)-nn'\in I$ for all $n,n'\in N$ and $i\in I$; it is a *right
ideal* if the first condition holds and a *left ideal* if the second
does. A normal subgroup $A$ of $\Gamma$ is an *ideal* of $\Gamma$ if
$n(\gamma+\delta)-n\gamma\in A$ for all $n\in N$, $\gamma\in\Gamma$, and
$\delta\in A$. The left ideals of $N$ are
the ideals of the $N$-group $N$, and a subgroup is an ideal exactly when
congruence modulo it is compatible with the operations, so that factor
near-rings $N/I$ and factor $N$-groups $\Gamma/A$ are defined. A near-ring or an $N$-group is
*simple* if its only ideals are the trivial ones. In a left near-ring $R$ an
ideal is a normal subgroup $I$ with $RI\subseteq I$ and $(r+i)s-rs\in I$.
:::

:::{prf:proposition}
:label: prop-near-ring-ideals

Let $N$ be a near-ring.

1. The ideals of $N$ are exactly the kernels of homomorphisms $h$ of
     near-rings, and then $N/\ker h\cong h(N)$; the same holds for $N$-groups.
1. $N_0$ is a left ideal of $N$, but not in general a right ideal: in
     $M(\mathbb{R})$ the identity lies in $M_0(\mathbb{R})$, while its product
     with the constant map $1$ does not. The constant part $N_c$ satisfies
     $NN_c\subseteq N_c$ and $N_cN\subseteq N_c$, but need not be a normal
     subgroup: $M_c(\Gamma)$ is normal in $M(\Gamma)$ if and only if $\Gamma$
     is abelian.
1. $N$ is zero-symmetric if and only if every left ideal of $N$ is an
     $N$-subgroup of $N$; if $N$ is zero-symmetric, every ideal of an
     $N$-group is an $N$-subgroup. In general the
     ideals of an $N$-group are not $N$-subgroups; for this
     reason the terms near-module and submodule are avoided here.
1. If $\Gamma$ is a faithful $N$-group, then $n\mapsto(\gamma\mapsto
     n\gamma)$ embeds $N$ in $M(\Gamma)$; every near-ring has a faithful
     $N$-group.
:::

:::{prf:proposition}
:label: prop-centraliser-near-ring

For a group $\Gamma$ and a set $S$ of endomorphisms of $\Gamma$, the maps
commuting with every element of $S$ form a subnear-ring
$M_S(\Gamma)=\{f\in M(\Gamma):f\circ s=s\circ f\text{ for all }s\in S\}$
of $M(\Gamma)$, with $M_{\{\mathrm{id}\}}(\Gamma)=M(\Gamma)$ and
$M_{\{0\}}(\Gamma)=M_0(\Gamma)$. Every
near-ring $N$ with identity is of this form: $N\cong M_S(N,+)$, where $S$
is the set of right multiplications $x\mapsto xr$.
:::

:::{prf:proof}
By right distributivity each $\rho_r\colon x\mapsto xr$ is an endomorphism
of $(N,+)$. Let $\lambda_n\colon x\mapsto nx$. Then $\lambda_n\circ
\rho_r=\rho_r\circ\lambda_n$ by associativity, $\lambda_{n+n'}=
\lambda_n+\lambda_{n'}$ by right distributivity, and $\lambda_{nn'}=
\lambda_n\circ\lambda_{n'}$, so $n\mapsto\lambda_n$ is a homomorphism into
$M_S(N,+)$, injective since $\lambda_n(1)=n$. If $f\in M_S(N,+)$, then
$f(x)=f(\rho_x(1))=\rho_x(f(1))=f(1)x$, so $f=\lambda_{f(1)}$.
:::

:::{prf:theorem}
:label: thm-map-near-rings-simple

Let $\Gamma$ be a group.

1. The near-ring $M_0(\Gamma)$ is simple.
1. There are no subnear-rings strictly between $M_0(\Gamma)$ and
     $M(\Gamma)$.
1. The near-ring $M(\Gamma)$ is simple if and only if $\Gamma$ does not
     have exactly two elements; if it has two, $M_c(\Gamma)$ is the only
     non-trivial ideal.
1. $M_0(\Gamma)$ satisfies the descending chain condition on left
     ideals if and only if it satisfies the ascending one, if and only if
     $\Gamma$ is finite.
1. If $\Gamma$ is finite, the left ideals of $M_0(\Gamma)$ are exactly
     the annihilators $\{f\in M_0(\Gamma):f(\Delta)=\{o\}\}$ of subsets
     $\Delta\subseteq\Gamma$; the minimal ones are the annihilators of the sets
     $\Gamma\setminus\{\delta\}$ with $\delta\neq o$, and the maximal ones the
     annihilators of single elements $\gamma\neq o$.

:::

% history

Groups with a near-ring as domain of operators appear in the 1950s. Meldrum calls the results in
Blackett's paper of 1953 on simple and semisimple near-rings the first major ones of the
structure theory {cite:p}`Blackett1953`. Fröhlich developed in 1958 an ideal theory
{cite:p}`Froehlich1958a` and a representation theory {cite:p}`Froehlich1958Rep` for the
near-rings of [](#sec-dg-near-rings). Betsch carried the Jacobson radical over to near-rings,
starting with a paper of 1962 {cite:p}`Betsch1962`; it splits into several radicals, which agree
in the case of rings (Chapter 3 of {cite}`Meldrum1985`). The density theorem for primitive
near-rings, a counterpart of {prf:ref}`thm-jacobson-density`, is due to Wielandt, in manuscripts
that were not published, and to Betsch {cite:p}`Betsch1973`.

The simplicity of the near-rings of maps, {prf:ref}`thm-map-near-rings-simple`, was studied by
Berman and Silverman in 1959 {cite:p}`BermanSilverman1959`. Pilz credits them with part (2), and
credits parts (1) and (3) to them and to Meldrum's book, then in preparation. For the chain
conditions of part (4) Pilz refers to Heatherly's paper of 1972 on one-sided ideals
{cite:p}`Heatherly1972` and to M. Johnson, and for the maximal left ideals behind part (5) to M.
Johnson (Section 7b of {cite}`Pilz1983`). Johnson's paper of 1975 on the maximal ideals
{cite:p}`JohnsonMJ1975` speaks of right ideals, since it uses the opposite convention.

The near-rings of maps that commute with a set of endomorphisms were studied by Maxson and Smith
in a series of papers which began with one on the centraliser of a single automorphism
{cite:p}`MaxsonSmith1978`. Meldrum attributes to them the theorem that every near-ring with
identity is of this form (Theorem 2.8 of {cite}`Meldrum1985`). The proof in the text is the
mirror image of the one given there, which is for left near-rings.

The text follows Pilz {cite:p}`Pilz1983`, who speaks of $N$-groups and not of near-modules, for
the reason stated in {prf:ref}`prop-near-ring-ideals`. Meldrum {cite:p}`Meldrum1985` speaks of
modules, with submodules for the $N$-subgroups, and introduces modules as representations.
