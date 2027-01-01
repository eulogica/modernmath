(sec-homology-of-groups)=
# Homology and cohomology of groups

The homology and the cohomology of a group $G$ with coefficients in a module on which $G$ acts are sequences of modules that are defined by explicit complexes of functions on the powers of $G$. They begin with familiar objects. For example, $H_1(G;\mathbb{Z})$ is the abelianisation of $G$, and $H^1(G;\mathbb{R})$ is the vector space of the homomorphisms from $G$ to $\mathbb{R}$.

This page contains

- the definitions by the standard complexes ({prf:ref}`def-group-homology`) and the computation from an arbitrary projective resolution ({prf:ref}`thm-group-homology-resolutions`);
- the long exact sequences, functoriality, and duality;
- the groups in degrees $0$ and $1$ ({prf:ref}`thm-group-homology-degree-one`), and the examples of free groups and of cyclic groups;
- the homology of induced modules ({prf:ref}`thm-shapiro-lemma`) and of finite groups ({prf:ref}`thm-homology-finite-groups`).

The bounded cohomology of a group arises from the same complexes if one admits only bounded functions.

Throughout, $G$ is a group and $k$ is a commutative ring with identity. The most important cases are $k=\mathbb{Z}$ and $k=\mathbb{R}$. We use the notions of [](#sec-chain-complexes).

## Modules over a group

:::{prf:definition} Modules over a group
:label: def-g-module

A *$kG$-module* is a $k$-module $M$ with an action of $G$ by $k$-linear maps, written $(g,m)\mapsto gm$. This is the same as a left module over the group ring $kG$. A homomorphism of $kG$-modules, or *$G$-map*, is a $k$-linear map $f$ with $f(gm)=gf(m)$ for all $g\in G$ and $m\in M$. The $kG$-module $M$ is *trivial* if $gm=m$ for all $g$ and $m$. The ring $k$ is always considered as a trivial $kG$-module. The module of *invariants* and the module of *coinvariants* of $M$ are

$$
\begin{aligned}
M^G&=\{m\in M:gm=m\text{ for all }g\in G\}\quad\text{and}\\
M_G&=M/\langle gm-m:g\in G,\ m\in M\rangle.
\end{aligned}
$$

If $M$ and $N$ are $kG$-modules, $G$ acts on $M\otimes_kN$ by $g(m\otimes n)=gm\otimes gn$ and on $\mathrm{Hom}_k(M,N)$ by $(g\varphi)(m)=g\varphi(g^{-1}m)$. We write $M\otimes_GN=(M\otimes_kN)_G$ and $\mathrm{Hom}_G(M,N)$ for the $k$-module of the $G$-maps from $M$ to $N$.
:::

:::{prf:proposition} Invariants and coinvariants
:label: prop-invariants-coinvariants

Let $M$ and $N$ be $kG$-modules.

1. We have $\mathrm{Hom}_G(M,N)=\mathrm{Hom}_k(M,N)^G$ and $\mathrm{Hom}_G(k,M)\cong M^G$, and $k\otimes_GM\cong M_G$.
1. If $N$ is trivial, every $G$-map $M\to N$ factors uniquely through $M_G$, and the image of every $G$-map $N\to M$ is contained in $M^G$.
1. If $0\to M'\to M\to M''\to0$ is an exact sequence of $kG$-modules, the sequences $0\to(M')^G\to M^G\to(M'')^G$ and $M'_G\to M_G\to M''_G\to0$ are exact.

:::

:::{prf:proof}
(1) A $k$-linear map $\varphi$ satisfies $g\varphi=\varphi$ if and only if $g\varphi(g^{-1}m)=\varphi(m)$ for all $m$, which means that $\varphi$ commutes with $g$. A $k$-linear map $k\to M$ is given by the image of $1$, and it is a $G$-map if and only if this image is invariant. The isomorphism $k\otimes_kM\cong M$ is a $G$-map.

(2) A $G$-map $f$ from $M$ to a trivial module satisfies $f(gm-m)=0$. If $N$ is trivial and $f\colon N\to M$ is a $G$-map, then $gf(n)=f(gn)=f(n)$.

(3) The first assertion is clear. Let $p\colon M\to M''$ be the given surjective map. The induced map $M_G\to M''_G$ is surjective. Let $m\in M$ be such that $p(m)$ is a sum of elements $g_im_i''-m_i''$. Choose $m_i\in M$ with $p(m_i)=m_i''$. Then $m-\sum_i(g_im_i-m_i)$ is in the image of $M'$, so the class of $m$ in $M_G$ is in the image of $M'_G$.
:::

## The standard complexes

:::{prf:definition} Standard resolution
:label: def-standard-resolution

For $n\ge0$ let $S_n(G)$ be the free $k$-module with the basis $G^{n+1}$, on which $G$ acts by $g(g_0,\dots,g_n)=(gg_0,\dots,gg_n)$. Let $d_n\colon S_n(G)\to S_{n-1}(G)$ for $n\ge1$ and $\varepsilon\colon S_0(G)\to k$ be the $k$-linear maps with

$$
d_n(g_0,\dots,g_n)=\sum_{i=0}^n(-1)^i(g_0,\dots,g_{i-1},g_{i+1},\dots,g_n)\quad\text{and}\quad\varepsilon(g_0)=1.
$$

The complex $S(G)$ with the augmentation $\varepsilon$ is the *standard resolution*, or *bar resolution*, of the trivial $kG$-module $k$. We write

$$
[g_1|\cdots|g_n]=(1,g_1,g_1g_2,\dots,g_1g_2\cdots g_n)
$$

for $g_1,\dots,g_n\in G$, and $[\,]=(1)$ for $n=0$.
:::

:::{prf:theorem} The standard resolution is a resolution
:label: thm-standard-resolution

The complex $S(G)$ with the augmentation $\varepsilon$ is a free resolution of the $kG$-module $k$. The elements $[g_1|\cdots|g_n]$ with $g_1,\dots,g_n\in G$ form a basis of the $kG$-module $S_n(G)$, and for $n\ge1$

$$
\begin{aligned}
d_n[g_1|\cdots|g_n]={}&g_1[g_2|\cdots|g_n]+\sum_{i=1}^{n-1}(-1)^i[g_1|\cdots|g_ig_{i+1}|\cdots|g_n]\\
&+(-1)^n[g_1|\cdots|g_{n-1}].
\end{aligned}
$$
:::

:::{prf:proof}
In $d_{n-1}(d_n(g_0,\dots,g_n))$ the tuple without $g_i$ and $g_j$, where $i<j$, appears twice. It has the sign $(-1)^{i+j}$ if $g_j$ is omitted first and the sign $(-1)^{i+j-1}$ if $g_i$ is omitted first. So $d_{n-1}\circ d_n=0$, and in the same way $\varepsilon\circ d_1=0$. The maps $d_n$ and $\varepsilon$ are $G$-maps. Consider the $k$-linear maps

$$
\begin{aligned}
s_{-1}&\colon k\to S_0(G),&\quad s_{-1}(1)&=(1),\\
s_n&\colon S_n(G)\to S_{n+1}(G),&\quad s_n(g_0,\dots,g_n)&=(1,g_0,\dots,g_n).
\end{aligned}
$$

The definition of the differentials gives $\varepsilon\circ s_{-1}=\mathrm{id}$, $d_1\circ s_0+s_{-1}\circ\varepsilon=\mathrm{id}$, and $d_{n+1}\circ s_n+s_{n-1}\circ d_n=\mathrm{id}$ for $n\ge1$. So the complex $\cdots\to S_1(G)\to S_0(G)\to k\to0$ of $k$-modules is contractible, and hence it is exact by {prf:ref}`prop-chain-homotopy`(2).

Every orbit of $G$ on $G^{n+1}$ contains exactly one tuple whose first member is $1$, and $G$ acts freely on $G^{n+1}$. The tuples with the first member $1$ are the elements $[g_1|\cdots|g_n]$. So these form a basis of the $kG$-module $S_n(G)$. In the formula for $d_n(1,g_1,g_1g_2,\dots,g_1\cdots g_n)$, omitting the first member gives $g_1[g_2|\cdots|g_n]$, omitting the member with the number $i$, where $0<i<n$, gives $[g_1|\cdots|g_ig_{i+1}|\cdots|g_n]$, and omitting the last member gives $[g_1|\cdots|g_{n-1}]$.
:::

:::{prf:definition} Homology and cohomology of a group
:label: def-group-homology

Let $M$ be a $kG$-module.

1. For $n\ge0$ let $C_n(G;M)$ be the direct sum of copies of $M$ indexed by $G^n$. Its elements are the finite sums of elements $m[g_1|\cdots|g_n]$ with $m\in M$ and $g_1,\dots,g_n\in G$. The differential $d_n\colon C_n(G;M)\to C_{n-1}(G;M)$ is given by

   $$
   \begin{aligned}
   d_n(m[g_1|\cdots|g_n])={}&(g_1^{-1}m)[g_2|\cdots|g_n]\\
&+\sum_{i=1}^{n-1}(-1)^im[g_1|\cdots|g_ig_{i+1}|\cdots|g_n]\\
   &+(-1)^nm[g_1|\cdots|g_{n-1}].
   \end{aligned}
   $$

   The *homology of $G$ with coefficients in $M$* is $H_n(G;M)=H_n(C(G;M))$.
1. For $n\ge0$ let $C^n(G;M)$ be the $k$-module of all functions $f\colon G^n\to M$. The differential $\delta^n\colon C^n(G;M)\to C^{n+1}(G;M)$ is given by

   $$
   \begin{aligned}
   (\delta^nf)(g_1,\dots,g_{n+1})={}&g_1f(g_2,\dots,g_{n+1})\\
&+\sum_{i=1}^n(-1)^if(g_1,\dots,g_ig_{i+1},\dots,g_{n+1})\\
   &+(-1)^{n+1}f(g_1,\dots,g_n).
   \end{aligned}
   $$

   The *cohomology of $G$ with coefficients in $M$* is $H^n(G;M)=H^n(C^\bullet(G;M))$.

Here $G^0$ has one element, and $C_0(G;M)$ and $C^0(G;M)$ are identified with $M$.
:::

For example, $d_1(m[g])=g^{-1}m-m$ and $(\delta^0m)(g)=gm-m$, and for $f\colon G\to M$ we have $(\delta^1f)(g,h)=gf(h)-f(gh)+f(g)$. The next theorem shows in particular that these are complexes. The ring $k$ does not occur in the formulas. So $H_n(G;M)$ and $H^n(G;M)$ depend, as abelian groups, only on the abelian group $M$ with the action of $G$, and $k$ acts on them if $M$ is a $kG$-module.

:::{prf:theorem} Computation from projective resolutions
:label: thm-group-homology-resolutions

Let $M$ be a $kG$-module and let $P$ be a projective resolution of the $kG$-module $k$.

1. There are isomorphisms of complexes $C(G;M)\cong S(G)\otimes_GM$ and $C^\bullet(G;M)\cong\mathrm{Hom}_G(S(G),M)$. The first maps $m[g_1|\cdots|g_n]$ to the class of $[g_1|\cdots|g_n]\otimes m$, and the second maps $f$ to the $G$-map with $[g_1|\cdots|g_n]\mapsto f(g_1,\dots,g_n)$.
1. There are canonical isomorphisms $H_n(G;M)\cong H_n(P\otimes_GM)$ and $H^n(G;M)\cong H^n(\mathrm{Hom}_G(P,M))$ for all $n$.
1. We have $H_n(G;M)\cong\mathrm{Tor}^{kG}_n(k,M)$ and $H^n(G;M)\cong\mathrm{Ext}^n_{kG}(k,M)$ for all $n$.

:::

:::{prf:proof}
(1) The elements $[g_1|\cdots|g_n]$ form a basis of the $kG$-module $S_n(G)$ by {prf:ref}`thm-standard-resolution`. So the maps are isomorphisms of $k$-modules in every degree. In $S(G)\otimes_GM$ we have $gx\otimes m=x\otimes g^{-1}m$. Hence the formula of {prf:ref}`thm-standard-resolution` for $d[g_1|\cdots|g_n]$ becomes the formula for the differential of $C(G;M)$. If $\varphi$ is the $G$-map that corresponds to $f$, then $\varphi(d[g_1|\cdots|g_{n+1}])=(\delta^nf)(g_1,\dots,g_{n+1})$ by the same formula.

(2) By {prf:ref}`thm-comparison-of-resolutions` there is a chain homotopy equivalence $P\to S(G)$ of complexes of $kG$-modules that is compatible with the augmentations, and it is unique up to homotopy. The functors $-\otimes_GM$ and $\mathrm{Hom}_G(-,M)$ are additive. So the assertion follows from (1) and {prf:ref}`prop-chain-homotopy`.

(3) A left $kG$-module $N$ is also a right module with $xg=g^{-1}x$, and then $N\otimes_GM=N\otimes_{kG}M$. So $P$ becomes a projective resolution of the right module $k$, and the assertion follows from (2) and {prf:ref}`def-tor-ext`.
:::

## Exact sequences and functoriality

:::{prf:proposition} Long exact sequences
:label: prop-group-homology-exact-sequence

Let $0\to M'\to M\to M''\to0$ be an exact sequence of $kG$-modules. There are long exact sequences

$$
\begin{aligned}
\cdots\to H_n(G;M')&\to H_n(G;M)\to H_n(G;M'')\\
&\to H_{n-1}(G;M')\to\cdots\to H_0(G;M'')\to0
\end{aligned}
$$

and

$$
\begin{aligned}
0\to H^0(G;M')\to\cdots\to H^n(G;M')&\to H^n(G;M)\to H^n(G;M'')\\
&\to H^{n+1}(G;M')\to\cdots.
\end{aligned}
$$

They are natural with respect to homomorphisms of short exact sequences of $kG$-modules.
:::

:::{prf:proof}
Direct sums and products of exact sequences of $k$-modules are exact. So the sequences $0\to C(G;M')\to C(G;M)\to C(G;M'')\to0$ and $0\to C^\bullet(G;M')\to C^\bullet(G;M)\to C^\bullet(G;M'')\to0$ are exact, and {prf:ref}`thm-long-exact-homology-sequence` applies.
:::

:::{prf:proposition} Functoriality
:label: prop-group-homology-functoriality

Let $\alpha\colon G\to H$ be a homomorphism of groups, $M$ a $kG$-module, and $N$ a $kH$-module.

1. Let $f\colon M\to N$ be a $k$-linear map with $f(gm)=\alpha(g)f(m)$ for all $g\in G$ and $m\in M$. The maps

   $$
   m[g_1|\cdots|g_n]\mapsto f(m)[\alpha(g_1)|\cdots|\alpha(g_n)]
   $$

   form a chain map $C(G;M)\to C(H;N)$. It induces homomorphisms $(\alpha,f)_*\colon H_n(G;M)\to H_n(H;N)$.
1. Let $f\colon N\to M$ be a $k$-linear map with $f(\alpha(g)y)=gf(y)$ for all $g\in G$ and $y\in N$. The maps $u\mapsto f\circ u\circ(\alpha\times\cdots\times\alpha)$ form a chain map $C^\bullet(H;N)\to C^\bullet(G;M)$. It induces homomorphisms $(\alpha,f)^*\colon H^n(H;N)\to H^n(G;M)$.
1. These homomorphisms are compatible with composition, and identity maps induce identity maps.
1. Let $h\in G$, let $\alpha(g)=hgh^{-1}$ for $g\in G$, and let $f(m)=hm$ and $f'(m)=h^{-1}m$ for $m\in M$. Then $(\alpha,f)_*$ is the identity map of $H_n(G;M)$, and $(\alpha,f')^*$ is the identity map of $H^n(G;M)$. In particular every inner automorphism of $G$ induces the identity maps on $H_n(G;k)$ and $H^n(G;k)$.

:::

:::{prf:proof}
(1) and (2) follow directly from the formulas for the differentials, since $\alpha$ is a homomorphism and $f(g_1^{-1}m)=\alpha(g_1)^{-1}f(m)$ in (1), and $f(\alpha(g_1)y)=g_1f(y)$ in (2). (3) is clear.

(4) Let $S'$ be the complex $S(G)$ with the action $g*x=\alpha(g)x$. It is a resolution of the trivial $kG$-module $k$. The maps

$$
(g_0,\dots,g_n)\mapsto(\alpha(g_0),\dots,\alpha(g_n))\qquad\text{and}\qquad x\mapsto hx
$$

are chain maps of complexes of $kG$-modules from $S(G)$ to $S'$ that are compatible with the augmentations. For the second one note that $h(gx)=\alpha(g)(hx)$. By {prf:ref}`thm-comparison-of-resolutions`(1) they are chain homotopic. Under the isomorphism of {prf:ref}`thm-group-homology-resolutions`(1) the chain map of (1) is $x\otimes m\mapsto\alpha(x)\otimes hm$, where $\alpha(x)$ denotes the first of the two maps. So it is homotopic to the chain map $x\otimes m\mapsto hx\otimes hm$ of $S(G)\otimes_GM$, which is the identity map. For cohomology the chain map of (2) maps a $G$-map $\varphi\colon S(G)\to M$ to $x\mapsto h^{-1}\varphi(\alpha(x))$. It is homotopic to the chain map that sends $\varphi$ to $x\mapsto h^{-1}\varphi(hx)=\varphi(x)$. If $M=k$ is the trivial module, $f$ and $f'$ are the identity map.
:::

:::{prf:proposition} Duality of homology and cohomology
:label: prop-group-homology-duality

Let $M$ be a $kG$-module and $A$ a $k$-module with the trivial action of $G$.

1. The map that sends $f\in C^n(G;\mathrm{Hom}_k(M,A))$ to the $k$-linear map $m[g_1|\cdots|g_n]\mapsto f(g_1,\dots,g_n)(m)$ is an isomorphism from the complex $C^\bullet(G;\mathrm{Hom}_k(M,A))$ onto $\mathrm{Hom}_k(C(G;M),A)$.
1. If $k$ is a field, then $H^n(G;\mathrm{Hom}_k(M,A))\cong\mathrm{Hom}_k(H_n(G;M),A)$ for all $n$.
1. If $k=\mathbb{Z}$, there is an exact sequence

   $$
   0\to\mathrm{Ext}^1_{\mathbb{Z}}(H_{n-1}(G;\mathbb{Z}),A)\to H^n(G;A)\to\mathrm{Hom}_{\mathbb{Z}}(H_n(G;\mathbb{Z}),A)\to0
   $$

   for every $n$, where $H_{-1}(G;\mathbb{Z})=0$.

:::

:::{prf:proof}
(1) A $k$-linear map on a direct sum is given by its restrictions to the summands. So the map is bijective in every degree. The action of $G$ on $\mathrm{Hom}_k(M,A)$ is $(g\varphi)(m)=\varphi(g^{-1}m)$. Hence the first term $g_1f(g_2,\dots,g_{n+1})$ of $\delta^nf$ corresponds to the first term $(g_1^{-1}m)[g_2|\cdots|g_{n+1}]$ of the differential of $C(G;M)$, and the other terms agree as well.

(2) and (3) follow from (1) and {prf:ref}`thm-universal-coefficients`. For (3) take $M=\mathbb{Z}$ and note that the groups $C_n(G;\mathbb{Z})$ are free.
:::

## Degrees zero and one

:::{prf:proposition} Degree zero
:label: prop-group-homology-degree-zero

For every $kG$-module $M$ we have $H_0(G;M)=M_G$ and $H^0(G;M)=M^G$.
:::

:::{prf:proof}
The image of $d_1$ is generated by the elements $g^{-1}m-m$, and the kernel of $\delta^0$ consists of the elements $m$ with $gm=m$ for all $g$.
:::

:::{prf:definition} Crossed homomorphisms
:label: def-crossed-homomorphism

Let $M$ be a $kG$-module. A *crossed homomorphism*, or *derivation*, from $G$ to $M$ is a map $D\colon G\to M$ with

$$
D(gh)=D(g)+gD(h)\qquad(g,h\in G).
$$

It is *principal* if there is an $m\in M$ with $D(g)=gm-m$ for all $g\in G$. The crossed homomorphisms form a $k$-module $\mathrm{Der}(G,M)$, and the principal ones form a submodule $\mathrm{PDer}(G,M)$.
:::

If $M$ is trivial, the crossed homomorphisms are the homomorphisms from $G$ to the additive group of $M$, and only $0$ is principal.

:::{prf:theorem} Degree one
:label: thm-group-homology-degree-one

Let $M$ be a $kG$-module, and let $G^{\mathrm{ab}}=G/[G,G]$ be the abelianisation of $G$.

1. We have $H^1(G;M)=\mathrm{Der}(G,M)/\mathrm{PDer}(G,M)$.
1. If $M$ is trivial, then $H^1(G;M)=\mathrm{Hom}(G,M)$, the $k$-module of the group homomorphisms from $G$ to $M$.
1. If $M$ is trivial, there is an isomorphism $H_1(G;M)\to G^{\mathrm{ab}}\otimes_{\mathbb{Z}}M$ that maps the class of $m[g]$ to $g[G,G]\otimes m$. In particular $H_1(G;\mathbb{Z})\cong G^{\mathrm{ab}}$.

:::

:::{prf:proof}
(1) The formula for $\delta^1f$ after {prf:ref}`def-group-homology` shows that the cocycles of degree $1$ are the crossed homomorphisms, and the coboundaries $\delta^0m$ are the principal ones.

(2) follows from (1).

(3) Since $M$ is trivial, $d_1=0$ and $d_2(m[g|h])=m[h]-m[gh]+m[g]$. So $H_1(G;M)$ is the abelian group with the generators $m[g]$, where $m\in M$ and $g\in G$, and the relations $(m+m')[g]=m[g]+m'[g]$ and $m[gh]=m[g]+m[h]$. For fixed $m$ the map $g\mapsto m[g]$ is a homomorphism from $G$ to an abelian group, so it factors through $G^{\mathrm{ab}}$. Hence there is a homomorphism $G^{\mathrm{ab}}\otimes_{\mathbb{Z}}M\to H_1(G;M)$ with $g[G,G]\otimes m\mapsto m[g]$. The homomorphism in the opposite direction is well defined because the relations hold in $G^{\mathrm{ab}}\otimes_{\mathbb{Z}}M$, and the two are inverse to each other.
:::

## Free groups and cyclic groups

:::{prf:lemma} The augmentation ideal
:label: lem-augmentation-ideal

Let $I_G$ be the kernel of the ring homomorphism $\varepsilon\colon kG\to k$ with $\varepsilon(g)=1$ for all $g\in G$. The elements $g-1$ with $g\in G$ and $g\ne1$ form a basis of the $k$-module $I_G$. For every $kG$-module $M$ the map that sends a $G$-map $\varphi\colon I_G\to M$ to the map $g\mapsto\varphi(g-1)$ is an isomorphism from $\mathrm{Hom}_G(I_G,M)$ onto $\mathrm{Der}(G,M)$.
:::

:::{prf:proof}
If $\sum_ga_gg$ is in $I_G$, it equals $\sum_{g\ne1}a_g(g-1)$, because $\sum_ga_g=0$. The elements $g-1$ with $g\ne1$ are linearly independent because the elements $g$ are. For a $G$-map $\varphi$ let $D(g)=\varphi(g-1)$. The equation $gh-1=(g-1)+g(h-1)$ shows that $D(gh)=D(g)+gD(h)$. Conversely let $D$ be a crossed homomorphism. Then $D(1)=0$, and there is exactly one $k$-linear map $\varphi\colon I_G\to M$ with $\varphi(g-1)=D(g)$ for all $g$. We have

$$
\begin{aligned}
\varphi(g(h-1))&=\varphi((gh-1)-(g-1))=D(gh)-D(g)\\
&=gD(h)=g\varphi(h-1),
\end{aligned}
$$

so $\varphi$ is a $G$-map.
:::

:::{prf:proposition} Free groups
:label: prop-homology-free-groups

Let $F$ be a free group with the basis $X$, and let $M$ be a $kF$-module.

1. The $kF$-module $I_F$ is free with the basis $\{x-1:x\in X\}$.
1. We have $H_n(F;M)=0$ and $H^n(F;M)=0$ for all $n\ge2$.
1. There are exact sequences

   $$
   \begin{aligned}
   &0\to H_1(F;M)\to\bigoplus_{x\in X}M\xrightarrow{\ \partial\ }M\to M_F\to0,\\
   &0\to M^F\to M\xrightarrow{\ \partial'\ }\prod_{x\in X}M\to H^1(F;M)\to0
   \end{aligned}
   $$

   with $\partial((m_x)_x)=\sum_x(x^{-1}m_x-m_x)$ and $\partial'(m)=(xm-m)_x$. In particular $H_1(F;k)\cong\bigoplus_{x\in X}k$ and $H^1(F;k)\cong\prod_{x\in X}k$.

:::

:::{prf:proof}
(1) Let $M$ be a $kF$-module, and let $M\rtimes F$ be the semidirect product, the set $M\times F$ with the multiplication $(m,g)(m',g')=(m+gm',gg')$. A map $D\colon F\to M$ is a crossed homomorphism if and only if $g\mapsto(D(g),g)$ is a homomorphism $F\to M\rtimes F$. Since $F$ is free, for every family $(m_x)_{x\in X}$ in $M$ there is exactly one homomorphism $F\to M\rtimes F$ with $x\mapsto(m_x,x)$ for all $x$. Its second component is the identity map because it fixes $X$. So there is exactly one crossed homomorphism $D$ with $D(x)=m_x$ for all $x$. By {prf:ref}`lem-augmentation-ideal` there is exactly one homomorphism $\varphi\colon I_F\to M$ of $kF$-modules with $\varphi(x-1)=m_x$ for all $x\in X$. This is the universal property of a free module with the basis $\{x-1:x\in X\}$, so $I_F$ is free with this basis.

(2) and (3) By (1) the sequence $0\to I_F\to kF\xrightarrow{\varepsilon}k\to0$ is a free resolution of $k$. We use it in {prf:ref}`thm-group-homology-resolutions`(2). It has only two terms, which gives (2). We have $kF\otimes_FM\cong M$ by $g\otimes m\mapsto g^{-1}m$, and $I_F\otimes_FM\cong\bigoplus_{x\in X}M$, where $(x-1)\otimes m$ corresponds to the element $m$ in the summand of $x$. The map between them sends this element to $x^{-1}m-m$. Similarly $\mathrm{Hom}_F(kF,M)\cong M$ and $\mathrm{Hom}_F(I_F,M)\cong\prod_{x\in X}M$, and the map between them is $\partial'$. The groups in degree $0$ are given by {prf:ref}`prop-group-homology-degree-zero`. If $M=k$, then $\partial=0$ and $\partial'=0$.
:::

:::{prf:example} Cyclic groups
:label: ex-homology-cyclic-groups

Let $G$ be a cyclic group with the generator $t$, and let $M$ be a $kG$-module.

1. If $G$ is infinite, it is free with the basis $\{t\}$. By {prf:ref}`prop-homology-free-groups` we have $H_0(G;M)=M_G\cong H^1(G;M)$ and $H^0(G;M)=M^G\cong H_1(G;M)$, and all other groups are zero.
1. Let $G$ have the finite order $m$, and let $N=1+t+\cdots+t^{m-1}\in kG$. An element $\sum_ia_it^i$ of $kG$ is annihilated by $t-1$ if and only if all $a_i$ are equal, that is, if and only if it is in $N\cdot kG$. It is annihilated by $N$ if and only if $\sum_ia_i=0$, that is, if and only if it is in $I_G=(t-1)kG$. So

   $$
   \cdots\xrightarrow{t-1}kG\xrightarrow{N}kG\xrightarrow{t-1}kG\xrightarrow{\varepsilon}k\to0
   $$

   is a free resolution of $k$. Hence $H^n(G;M)=M^G/NM$ for even $n\ge2$, and $H^n(G;M)=\{x\in M:Nx=0\}/(t-1)M$ for odd $n$. For homology the two cases are interchanged. In particular $H_n(G;\mathbb{Z})\cong\mathbb{Z}/m$ for odd $n$, and $H_n(G;\mathbb{Z})=0$ for even $n\ge2$.

:::

## Induced modules and finite groups

:::{prf:definition} Induced and coinduced modules
:label: def-induced-module

Let $H$ be a subgroup of $G$ and $M$ a $kH$-module. The *induced module* is the $kG$-module $\mathrm{Ind}_H^GM=kG\otimes_{kH}M$, on which $G$ acts by multiplication from the left on $kG$. The *coinduced module* is the $kG$-module $\mathrm{Coind}_H^GM$ of all functions $\varphi\colon G\to M$ with $\varphi(hx)=h\varphi(x)$ for $h\in H$ and $x\in G$, on which $G$ acts by $(g\varphi)(x)=\varphi(xg)$.
:::

If $H$ is the trivial group, $\mathrm{Coind}_H^GM$ is the module of all functions from $G$ to $M$. Choose a set $T$ with $G=\bigsqcup_{t\in T}Ht$. Restriction to $T$ is an isomorphism of $k$-modules from $\mathrm{Coind}_H^GM$ onto $\prod_{t\in T}M$, and the $k$-module $\mathrm{Ind}_H^GM$ is the direct sum of the submodules $t^{-1}\otimes M$ with $t\in T$.

:::{prf:theorem} Homology of induced modules
:label: thm-shapiro-lemma

Let $H$ be a subgroup of $G$ and $M$ a $kH$-module.

1. There are isomorphisms $H_n(G;\mathrm{Ind}_H^GM)\cong H_n(H;M)$ and $H^n(G;\mathrm{Coind}_H^GM)\cong H^n(H;M)$ for all $n$.
1. If $A$ is a $k$-module, then $H_n(G;kG\otimes_kA)=0$ for all $n\ge1$. If $\mathrm{Map}(G,A)$ is the module of all functions $G\to A$ with the action $(g\varphi)(x)=\varphi(xg)$, then $H^n(G;\mathrm{Map}(G,A))=0$ for all $n\ge1$.
1. If $H$ has finite index in $G$, the $kG$-modules $\mathrm{Ind}_H^GM$ and $\mathrm{Coind}_H^GM$ are isomorphic.

:::

:::{prf:proof}
(1) The group $H$ acts freely on $G$ by multiplication from the left, so $kG$ is a free $kH$-module. Hence $S(G)$ is also a free resolution of the $kH$-module $k$. We have an isomorphism

$$
S(G)\otimes_G(kG\otimes_{kH}M)\cong S(G)\otimes_HM,\qquad x\otimes(g\otimes m)\mapsto g^{-1}x\otimes m,
$$

of complexes, whose inverse is $x\otimes m\mapsto x\otimes(1\otimes m)$. Similarly

$$
\mathrm{Hom}_G(S(G),\mathrm{Coind}_H^GM)\cong\mathrm{Hom}_H(S(G),M),\qquad\Phi\mapsto\bigl(x\mapsto\Phi(x)(1)\bigr),
$$

is an isomorphism. Its inverse maps $\psi$ to the map $\Phi$ with $\Phi(x)(g)=\psi(gx)$. The assertion follows from {prf:ref}`thm-group-homology-resolutions`(2) for $G$ and for $H$.

(2) This is (1) for the trivial subgroup. The homology and the cohomology of the trivial group vanish in positive degrees, because $k$ with the identity map is a projective resolution of the $k$-module $k$.

(3) Let $T$ be as above. It is finite. The map

$$
\mathrm{Coind}_H^GM\to\mathrm{Ind}_H^GM,\qquad\varphi\mapsto\sum_{t\in T}t^{-1}\otimes\varphi(t),
$$

is bijective by the description of the two modules before the theorem. The element $t^{-1}\otimes\varphi(t)$ depends only on the coset $Ht$, since $(ht)^{-1}\otimes\varphi(ht)=t^{-1}h^{-1}\otimes h\varphi(t)=t^{-1}\otimes\varphi(t)$ for $h\in H$. For $g\in G$ the set $Tg$ also represents all cosets. So the image of $g\varphi$ is $\sum_tt^{-1}\otimes\varphi(tg)=g\sum_t(tg)^{-1}\otimes\varphi(tg)$, which is $g$ times the image of $\varphi$.
:::

:::{prf:theorem} Homology of finite groups
:label: thm-homology-finite-groups

Let $G$ be a finite group, $M$ a $kG$-module, and $n\ge1$.

1. The order $|G|$ annihilates $H_n(G;M)$ and $H^n(G;M)$.
1. If multiplication by $|G|$ is bijective on $M$, then $H_n(G;M)=0$ and $H^n(G;M)=0$. This applies in particular if $M$ is a vector space over $\mathbb{Q}$ or over $\mathbb{R}$.
1. If the abelian group $M$ is finitely generated, then $H_n(G;M)$ and $H^n(G;M)$ are finite.

:::

:::{prf:proof}
(1) Let $f\in C^n(G;M)$ be a cocycle, and let $h(g_1,\dots,g_{n-1})$ be the sum of the elements $f(g_1,\dots,g_{n-1},g)$ over all $g\in G$. We take the sum of the equation $(\delta^nf)(g_1,\dots,g_n,g)=0$ over all $g\in G$. As $g$ runs through $G$, so does $g_ng$, and therefore

$$
\begin{aligned}
g_1h(g_2,\dots,g_n)&+\sum_{i=1}^{n-1}(-1)^ih(g_1,\dots,g_ig_{i+1},\dots,g_n)\\
&+(-1)^nh(g_1,\dots,g_{n-1})+(-1)^{n+1}|G|\,f(g_1,\dots,g_n)=0.
\end{aligned}
$$

So $|G|f=(-1)^n\delta^{n-1}h$ is a coboundary. For homology consider the $k$-linear maps

$$
\begin{aligned}
u_n&\colon C_n(G;M)\to C_{n+1}(G;M),\\
u_n(m[g_1|\cdots|g_n])&=(-1)^{n+1}\sum_{g\in G}m[g_1|\cdots|g_n|g].
\end{aligned}
$$

The same change of variables shows that $d_{n+1}\circ u_n+u_{n-1}\circ d_n$ is the multiplication by $|G|$ for $n\ge1$. So $|G|z=d_{n+1}(u_n(z))$ for every cycle $z$ of degree $n$.

(2) If multiplication by $|G|$ is an isomorphism of the $kG$-module $M$, it induces isomorphisms of $H_n(G;M)$ and $H^n(G;M)$, which are zero by (1).

(3) The groups $C_n(G;M)$ and $C^n(G;M)$ are finite direct sums of copies of $M$. So $H_n(G;M)$ and $H^n(G;M)$ are finitely generated abelian groups, and by (1) they are annihilated by $|G|$. Such groups are finite.
:::

The proof of (1) uses a sum over the group. If one admits only bounded cochains, an invariant mean can take the place of this sum, and for this reason the bounded cohomology of an amenable group with real coefficients vanishes in positive degrees.

% history

The groups in low degrees were studied long before the general definition. Crossed homomorphisms occur in the theorem of Hilbert of 1897 on cyclic field extensions, and the group $H^2$ appears in the work of Schur of 1904 and of Schreier of 1926 on extensions of groups (see also [](#sec-group-extensions)); this is described in the survey of Weibel (Section 2.2 of {cite}`Weibel1999`). Hurewicz showed in 1936 that the homology of an aspherical space depends only on its fundamental group. Hopf computed the second homology group from a presentation of the fundamental group in a paper of 1942 (Introduction of {cite}`Brown1982`).

The homology and cohomology groups in all degrees were defined independently by several authors between 1943 and 1945. Eilenberg and Mac Lane announced their definition in 1943, and the full paper appeared in 1945 {cite:p}`EilenbergMacLane1945Relations`. It contains the standard complex. Freudenthal and Hopf used free resolutions, and Eckmann defined the cohomology ring (Section 2.2 of {cite}`Weibel1999`). The interpretation as $\mathrm{Tor}$ and $\mathrm{Ext}$ over the group ring is from the book of Cartan and Eilenberg of 1956 (Section 3.3 of {cite}`Weibel1999`). The theorem on the homology of induced modules is known as Shapiro's lemma. It is due to Arnold Shapiro and first appeared in print in 1952 (Section 2.2 of {cite}`Weibel1999`).

The page follows the books of Brown {cite:p}`Brown1982` and Weibel {cite:p}`Weibel1994`. Brown treats the homology of groups together with its topological interpretation. The proof given here that the augmentation ideal of a free group is free uses crossed homomorphisms, as in two exercises of Brown (Section IV.2, Exercises 2 and 3 of {cite}`Brown1982`), while Weibel gives a basis directly (Proposition 6.2.6 of {cite}`Weibel1994`).

% formalisation-note

The homology and cohomology of groups are defined in Mathlib by the standard complexes, in the files `RepresentationTheory/Homological/GroupHomology/Basic.lean` and `RepresentationTheory/Homological/GroupCohomology/Basic.lean` by Amelia Livingston. The standard resolution, the isomorphisms with $\mathrm{Tor}$ and $\mathrm{Ext}$, the groups of low degree, the long exact sequences, functoriality, and the homology of induced modules are in other files of the folder `RepresentationTheory/Homological`. Tau Ceti contains the theorems on finite groups and infinite cyclic groups, the vanishing of the homology of free groups with trivial coefficients in degrees greater than one, and the evaluation of cohomology on homology.
