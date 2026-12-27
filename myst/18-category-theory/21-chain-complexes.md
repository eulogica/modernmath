(sec-chain-complexes)=
# Chain complexes and their homology

A chain complex is a sequence of modules and homomorphisms in which the composite of any two consecutive homomorphisms is zero. Its homology measures how far the sequence is from being exact. For example, the complex $0\to\mathbb{Z}\to\mathbb{Z}\to0$ whose map is multiplication by an integer $m\ne0$ has one non-zero homology group, the group $\mathbb{Z}/m$.

This page contains

- the definitions of chain complexes, chain maps, and homology, and the long exact homology sequence ({prf:ref}`thm-long-exact-homology-sequence`);
- chain homotopies, which do not change the maps on homology ({prf:ref}`prop-chain-homotopy`);
- mapping cones, and the theorem that quasi-isomorphisms of non-negative complexes of projective modules are chain homotopy equivalences ({prf:ref}`thm-quasi-isomorphism-projective`);
- projective resolutions, their uniqueness up to homotopy ({prf:ref}`thm-comparison-of-resolutions`), and the functors $\mathrm{Tor}$ and $\mathrm{Ext}$;
- the relation between the homology of a complex and the cohomology of its dual ({prf:ref}`thm-universal-coefficients`).

The homology of groups ([](#sec-homology-of-groups)) and the singular homology of spaces ([](#sec-singular-homology)) are defined by chain complexes.

Throughout, $R$ is a ring with identity, and modules are left $R$-modules unless they are called right modules. All definitions and results have an analogue for right modules. An abelian group is a module over $\mathbb{Z}$, and a vector space is a module over a field. We write chain complexes for modules because their elements make the arguments short. The definitions make sense in every abelian category ({prf:ref}`def-abelian-category`).

## Complexes and homology

:::{prf:definition} Chain complexes and homology
:label: def-chain-complex

A *chain complex* $C$ of $R$-modules is a family $(C_n)_{n\in\mathbb{Z}}$ of $R$-modules with homomorphisms $d_n\colon C_n\to C_{n-1}$, called the *differentials* or *boundary maps*, such that $d_n\circ d_{n+1}=0$ for all $n$. The elements of $C_n$ are the *chains* of degree $n$. The elements of the submodule $Z_n(C)=\ker d_n$ are the *cycles*, and those of the submodule $B_n(C)=\operatorname{im}d_{n+1}$ are the *boundaries* of degree $n$. Since $B_n(C)\subseteq Z_n(C)$, there is a quotient module

$$
H_n(C)=Z_n(C)/B_n(C),
$$

the *homology* of $C$ in degree $n$. The class of a cycle $z$ in $H_n(C)$ is written $[z]$. The complex $C$ is *acyclic* if $H_n(C)=0$ for all $n$, that is, if the sequence of the maps $d_n$ is exact.

A *cochain complex* is a family $(C^n)_{n\in\mathbb{Z}}$ of $R$-modules with homomorphisms $d^n\colon C^n\to C^{n+1}$ such that $d^{n+1}\circ d^n=0$ for all $n$. Its *cocycles*, *coboundaries*, and *cohomology* are $Z^n(C)=\ker d^n$, $B^n(C)=\operatorname{im}d^{n-1}$, and $H^n(C)=Z^n(C)/B^n(C)$.
:::

A cochain complex becomes a chain complex if one puts $C_n=C^{-n}$. So every statement about chain complexes is also a statement about cochain complexes. If the modules of a complex are given only for $n\ge0$, the others are zero. We often write $d$ for $d_n$.

:::{prf:definition} Chain maps
:label: def-chain-map

Let $C$ and $D$ be chain complexes of $R$-modules. A *chain map* $f\colon C\to D$ is a family of homomorphisms $f_n\colon C_n\to D_n$ with $d_n\circ f_n=f_{n-1}\circ d_n$ for all $n$. A chain map $f$ is a *quasi-isomorphism* if the homomorphism

$$
H_n(f)\colon H_n(C)\to H_n(D),\qquad[z]\mapsto[f_n(z)],
$$

is an isomorphism for every $n$. Chain maps of cochain complexes, also called cochain maps, are defined in the same way.
:::

The map $H_n(f)$, which is often written $f_*$, is well defined. If $d(z)=0$, then $d(f_n(z))=f_{n-1}(d(z))=0$, and if $z=d(c)$, then $f_n(z)=d(f_{n+1}(c))$.

:::{prf:proposition} Homology is a functor
:label: prop-homology-functor

Let $f,f'\colon C\to D$ and $g\colon D\to E$ be chain maps of complexes of $R$-modules, and let $n$ be an integer.

1. We have $H_n(g\circ f)=H_n(g)\circ H_n(f)$ and $H_n(\mathrm{id}_C)=\mathrm{id}$.
1. The family $f+f'$ of the homomorphisms $f_n+f'_n$ is a chain map, and $H_n(f+f')=H_n(f)+H_n(f')$.
1. Let $(C^{(i)})_{i\in I}$ be a family of chain complexes, and let $\bigoplus_iC^{(i)}$ be the complex of the direct sums of the modules $C^{(i)}_n$. The inclusions of the summands induce an isomorphism from $\bigoplus_iH_n(C^{(i)})$ onto $H_n\bigl(\bigoplus_iC^{(i)}\bigr)$.

:::

:::{prf:proof}
(1) and (2) follow from the formula $H_n(f)[z]=[f_n(z)]$.

(3) A family of chains is a cycle if and only if each of its members is a cycle. If each member $z_i$ is a boundary $d(c_i)$, one can take $c_i=0$ when $z_i=0$, and so the family is a boundary. Hence $Z_n$ and $B_n$ of the direct sum are the direct sums of the modules $Z_n(C^{(i)})$ and $B_n(C^{(i)})$.
:::

:::{prf:proposition} The category of chain complexes
:label: prop-category-of-complexes

The chain complexes of $R$-modules and the chain maps form an abelian category, in which kernels and cokernels are formed in each degree. A sequence $0\to C'\to C\to C''\to0$ of chain maps is exact if and only if the sequence $0\to C'_n\to C_n\to C''_n\to0$ is exact for every $n$.
:::

:::{prf:proof}
The zero complex is a zero object. The direct sum of two complexes is their product and their coproduct, and the composition of chain maps is bilinear. Let $f\colon C\to D$ be a chain map. Since $d\circ f_n=f_{n-1}\circ d$, the differential of $C$ maps $\ker f_n$ to $\ker f_{n-1}$, and the differential of $D$ induces maps between the cokernels of $f_n$ and $f_{n-1}$. The universal properties hold in each degree, and the homomorphisms that they provide commute with the differentials because they are unique. So these complexes are a kernel and a cokernel of $f$. In particular $f$ is a monomorphism if and only if every $f_n$ is injective, and an epimorphism if and only if every $f_n$ is surjective. In each degree an injective homomorphism is a kernel of its cokernel and a surjective one is a cokernel of its kernel, so the same is true for chain maps. The last assertion follows, since kernels and images are formed in each degree.
:::

:::{prf:theorem} Long exact homology sequence
:label: thm-long-exact-homology-sequence

Let $0\to C'\xrightarrow{i}C\xrightarrow{p}C''\to0$ be an exact sequence of chain complexes of $R$-modules.

1. For every $n$ there is a homomorphism $\partial_n\colon H_n(C'')\to H_{n-1}(C')$ with the following property. If $z''\in C''_n$ is a cycle and $c\in C_n$ is a chain with $p(c)=z''$, there is exactly one $z'\in C'_{n-1}$ with $i(z')=d(c)$. It is a cycle, and $\partial_n[z'']=[z']$.
1. The sequence

   $$
   \begin{aligned}
\cdots&\to H_n(C')\xrightarrow{i_*}H_n(C)\xrightarrow{p_*}H_n(C'')\\
&\xrightarrow{\partial_n}H_{n-1}(C')\xrightarrow{i_*}H_{n-1}(C)\to\cdots
\end{aligned}
   $$

   is exact.
1. Let $0\to D'\to D\to D''\to0$ be another exact sequence of chain complexes, and let $f'\colon C'\to D'$, $f\colon C\to D$, and $f''\colon C''\to D''$ be chain maps that commute with the maps of the two sequences. Then $\partial_n\circ f''_*=f'_*\circ\partial_n$ for every $n$.

:::

:::{prf:proof}
(1) Let $z''\in C''_n$ be a cycle. Since $p$ is surjective, there is $c\in C_n$ with $p(c)=z''$. Then $p(d(c))=d(z'')=0$, so by exactness there is $z'\in C'_{n-1}$ with $i(z')=d(c)$, and there is only one because $i$ is injective. We have $i(d(z'))=d(d(c))=0$, so $z'$ is a cycle. Let $z''_1$ be a cycle with $z''_1-z''=d(b'')$ for some $b''\in C''_{n+1}$, and let $c_1\in C_n$ and $z'_1\in C'_{n-1}$ be elements with $p(c_1)=z''_1$ and $i(z'_1)=d(c_1)$. We choose $b\in C_{n+1}$ with $p(b)=b''$. Then $p(c_1-c-d(b))=0$, so $c_1-c-d(b)=i(a)$ for some $a\in C'_n$. It follows that $i(z'_1-z')=d(c_1)-d(c)=i(d(a))$, and hence $z'_1-z'=d(a)$. So the class of $z'$ depends only on the class of $z''$, and we can define $\partial_n[z'']=[z']$. This map is a homomorphism, because linear combinations of the elements $z''$, $c$, and $z'$ have the same property.

(2) We use the rule in (1), and we write $c$ and $z'$ for elements as in (1).

Exactness at $H_n(C)$: we have $p\circ i=0$. Let $z\in C_n$ be a cycle with $p(z)=d(b'')$ for some $b''\in C''_{n+1}$, and choose $b\in C_{n+1}$ with $p(b)=b''$. Then $p(z-d(b))=0$, so $z-d(b)=i(y)$ for some $y\in C'_n$. Since $i(d(y))=d(z)=0$, the element $y$ is a cycle, and $[z]=i_*[y]$.

Exactness at $H_n(C'')$: if $z''=p(z)$ for a cycle $z\in C_n$, we can take $c=z$, and then $z'=0$. Conversely let $\partial_n[z'']=0$, that is, $z'=d(a)$ for some $a\in C'_n$. Then $d(c-i(a))=i(z')-i(d(a))=0$, so $c-i(a)$ is a cycle, and $p(c-i(a))=z''$.

Exactness at $H_{n-1}(C')$: we have $i_*(\partial_n[z''])=[d(c)]=0$. Conversely let $y\in C'_{n-1}$ be a cycle with $i(y)=d(c)$ for some $c\in C_n$. Then $d(p(c))=p(i(y))=0$, so $p(c)$ is a cycle, and $\partial_n[p(c)]=[y]$.

(3) Let $z''$, $c$, and $z'$ be as in (1). The chain $f(c)$ is mapped to $f''(z'')$, and its boundary $f(d(c))$ is the image of $f'(z')$. So $\partial_n[f''(z'')]=[f'(z')]$ by (1).
:::

:::{prf:corollary} Quasi-isomorphisms of short exact sequences
:label: cor-quasi-isomorphism-two-of-three

In the situation of {prf:ref}`thm-long-exact-homology-sequence`(3), if two of the chain maps $f'$, $f$, and $f''$ are quasi-isomorphisms, then so is the third.
:::

:::{prf:proof}
The three maps induce a homomorphism from the long exact sequence of $C',C,C''$ to that of $D',D,D''$. All squares commute, by {prf:ref}`thm-long-exact-homology-sequence`(3) and {prf:ref}`prop-homology-functor`(1). So the assertion follows from the five lemma.
:::

## Chain homotopies

:::{prf:definition} Chain homotopy
:label: def-chain-homotopy

Let $f,g\colon C\to D$ be chain maps of complexes of $R$-modules. A *chain homotopy* from $f$ to $g$ is a family of homomorphisms $s_n\colon C_n\to D_{n+1}$ with

$$
f_n-g_n=d_{n+1}\circ s_n+s_{n-1}\circ d_n
$$

for all $n$. If there is one, $f$ and $g$ are *chain homotopic*, written $f\simeq g$. The chain map $f$ is a *chain homotopy equivalence* if there is a chain map $h\colon D\to C$ with $h\circ f\simeq\mathrm{id}_C$ and $f\circ h\simeq\mathrm{id}_D$. The complex $C$ is *contractible* if $\mathrm{id}_C\simeq0$, and a chain homotopy from $\mathrm{id}_C$ to $0$ is a *contraction* of $C$.
:::

For cochain complexes a homotopy consists of homomorphisms $s^n\colon C^n\to D^{n-1}$ with $f^n-g^n=d^{n-1}\circ s^n+s^{n+1}\circ d^n$.

:::{prf:proposition} Properties of chain homotopies
:label: prop-chain-homotopy

Let $f,g\colon C\to D$ be chain maps of complexes of $R$-modules with $f\simeq g$.

1. Being chain homotopic is an equivalence relation on the set of all chain maps from $C$ to $D$. If $u\colon B\to C$ and $v\colon D\to E$ are chain maps, then $v\circ f\circ u\simeq v\circ g\circ u$.
1. We have $H_n(f)=H_n(g)$ for all $n$. In particular every chain homotopy equivalence is a quasi-isomorphism, and every contractible complex is acyclic.
1. Let $F$ be an additive functor from the category of $R$-modules to the category of $S$-modules for a ring $S$. Then the chain maps $F(f),F(g)\colon F(C)\to F(D)$ are chain homotopic. The same is true for a contravariant additive functor, which turns chain complexes into cochain complexes.

:::

:::{prf:proof}
(1) If $s$ is a chain homotopy from $f$ to $g$, then $-s$ is one from $g$ to $f$. If $t$ is a chain homotopy from $g$ to $h$, then $s+t$ is one from $f$ to $h$, and $0$ is one from $f$ to $f$. The homomorphisms $v_{n+1}\circ s_n\circ u_n$ form a chain homotopy from $v\circ f\circ u$ to $v\circ g\circ u$.

(2) If $z\in Z_n(C)$, then $f(z)-g(z)=d(s(z))$, so $[f(z)]=[g(z)]$. The rest follows from {prf:ref}`prop-homology-functor`(1).

(3) An additive functor preserves sums, composites, and zero maps. So it maps complexes to complexes, and the homomorphisms $F(s_n)$ form a chain homotopy from $F(f)$ to $F(g)$. For a contravariant functor the homomorphisms $F(s_n)\colon F(D_{n+1})\to F(C_n)$ form a homotopy of cochain complexes.
:::

By (3) chain homotopy equivalences are preserved by functors such as $M\otimes_R-$ and $\mathrm{Hom}_R(-,M)$. This is not true for quasi-isomorphisms, as the following examples show.

:::{prf:example} Small complexes
:label: ex-chain-complexes

1. An $R$-module $M$ gives a complex $M[0]$ with $M$ in degree $0$ and zero in all other degrees. We have $H_0(M[0])=M$.
1. Let $m\ge2$, and let $C$ be the complex of abelian groups with $C_1=C_0=\mathbb{Z}$, all other groups zero, and $d_1(x)=mx$. Then $H_0(C)=\mathbb{Z}/m$ and $H_n(C)=0$ for $n\ne0$. The projection $C_0\to\mathbb{Z}/m$ gives a quasi-isomorphism $C\to(\mathbb{Z}/m)[0]$. It is not a chain homotopy equivalence, because every homomorphism $\mathbb{Z}/m\to\mathbb{Z}$ is zero.
1. Let $C$ be the complex of modules over $\mathbb{Z}/4$ with $C_n=\mathbb{Z}/4$ and $d_n(x)=2x$ for all $n$. It is acyclic, since the kernel and the image of multiplication by $2$ are both $2\mathbb{Z}/4$. It is not contractible. A homomorphism $s_n\colon\mathbb{Z}/4\to\mathbb{Z}/4$ is multiplication by an element $a_n$, and $2a_n+2a_{n-1}$ is never $1$ in $\mathbb{Z}/4$. Taking the tensor product with $\mathbb{Z}/2$ gives a complex with zero differentials, whose homology is $\mathbb{Z}/2$ in every degree. So the tensor product does not preserve acyclic complexes.

:::

## Mapping cones

:::{prf:definition} Mapping cone
:label: def-mapping-cone

Let $f\colon C\to D$ be a chain map of complexes of $R$-modules. The *mapping cone* of $f$ is the chain complex $\operatorname{cone}(f)$ with the modules $\operatorname{cone}(f)_n=C_{n-1}\oplus D_n$ and the differentials

$$
d_n(c,y)=(-d_{n-1}(c),\,f_{n-1}(c)+d_n(y)).
$$
:::

This is a complex, since $d(d(c,y))=\bigl(d(d(c)),\,-f(d(c))+d(f(c))+d(d(y))\bigr)=0$.

:::{prf:proposition} Mapping cones and equivalences
:label: prop-mapping-cone

Let $f\colon C\to D$ be a chain map of complexes of $R$-modules.

1. The chain map $f$ is a quasi-isomorphism if and only if $\operatorname{cone}(f)$ is acyclic.
1. If $\operatorname{cone}(f)$ is contractible, then $f$ is a chain homotopy equivalence.

:::

:::{prf:proof}
(1) Let $C[-1]$ be the complex with the modules $C_{n-1}$ in degree $n$ and the differentials $-d_{n-1}$. The maps $y\mapsto(0,y)$ and $(c,y)\mapsto c$ form an exact sequence $0\to D\to\operatorname{cone}(f)\to C[-1]\to0$ of complexes. We have $H_n(C[-1])=H_{n-1}(C)$. A cycle $c$ of $C_{n-1}$ is the image of $(c,0)$, whose boundary is $(0,f(c))$. So the connecting homomorphism $H_{n-1}(C)\to H_{n-1}(D)$ of {prf:ref}`thm-long-exact-homology-sequence` is $H_{n-1}(f)$. The long exact sequence shows that all these homomorphisms are isomorphisms if and only if the homology of $\operatorname{cone}(f)$ is zero.

(2) Let $S$ be a contraction of $\operatorname{cone}(f)$. There are homomorphisms $a\colon C_{n-1}\to C_n$, $b\colon D_n\to C_n$, $e\colon C_{n-1}\to D_{n+1}$, and $s\colon D_n\to D_{n+1}$ for all $n$ with $S(c,y)=(a(c)+b(y),\,e(c)+s(y))$. The equation $d\circ S+S\circ d=\mathrm{id}$ on elements $(0,y)$ means that

$$
b\circ d=d\circ b\qquad\text{and}\qquad f\circ b+d\circ s+s\circ d=\mathrm{id}_D.
$$

So $b$ is a chain map $D\to C$, and $f\circ b\simeq\mathrm{id}_D$. The first components of the equation on elements $(c,0)$ give $b\circ f-d\circ a-a\circ d=\mathrm{id}_C$, and hence $b\circ f\simeq\mathrm{id}_C$.
:::

## Projective resolutions

:::{prf:definition} Projective resolutions
:label: def-projective-resolution

Let $M$ be an $R$-module. A *resolution* of $M$ is a chain complex $P$ of $R$-modules with $P_n=0$ for $n<0$ and a homomorphism $\varepsilon\colon P_0\to M$, the *augmentation*, such that the sequence

$$
\cdots\to P_2\xrightarrow{d_2}P_1\xrightarrow{d_1}P_0\xrightarrow{\varepsilon}M\to0
$$

is exact. This means that $\varepsilon$ gives a quasi-isomorphism $P\to M[0]$. The resolution is *projective* if all modules $P_n$ are projective, and *free* if they are free.
:::

Recall that an $R$-module $P$ is projective if, for every surjective homomorphism $g\colon M\to N$, every homomorphism $P\to N$ is of the form $g\circ f$ with a homomorphism $f\colon P\to M$. Free modules are projective, since $f$ can be defined on a basis. A module is projective if and only if it is a direct summand of a free module.

:::{prf:proposition} Existence of resolutions
:label: prop-free-resolutions

Every $R$-module has a free resolution.
:::

:::{prf:proof}
Every module is the image of a free module. Choose a free module $P_0$ and a surjective homomorphism $\varepsilon\colon P_0\to M$. If $P_n$ has been constructed, choose a free module $P_{n+1}$ and a homomorphism from $P_{n+1}$ onto the kernel of $d_n$, or of $\varepsilon$ if $n=0$. Its composite with the inclusion of the kernel is $d_{n+1}$.
:::

:::{prf:theorem} Comparison of resolutions
:label: thm-comparison-of-resolutions

Let $\varphi\colon M\to N$ be a homomorphism of $R$-modules. Let $P$ be a chain complex of projective $R$-modules with $P_n=0$ for $n<0$, let $\varepsilon\colon P_0\to M$ be a homomorphism with $\varepsilon\circ d_1=0$, and let $Q$ be a resolution of $N$ with the augmentation $\eta$.

1. There is a chain map $f\colon P\to Q$ with $\eta\circ f_0=\varphi\circ\varepsilon$, and every two such chain maps are chain homotopic.
1. If $P$ and $Q$ are projective resolutions of the same module $M$, then every chain map $f\colon P\to Q$ with $\eta\circ f_0=\varepsilon$ is a chain homotopy equivalence.

:::

:::{prf:proof}
(1) We construct $f_n$ by induction on $n$. Since $\eta$ is surjective and $P_0$ is projective, there is an $f_0$ with $\eta\circ f_0=\varphi\circ\varepsilon$. Suppose that $f_0,\dots,f_n$ have been constructed and commute with the differentials. The composite $f_n\circ d_{n+1}$ maps $P_{n+1}$ into the kernel of $d_n$, or of $\eta$ if $n=0$, because $d_n\circ f_n\circ d_{n+1}=f_{n-1}\circ d_n\circ d_{n+1}=0$, and $\eta\circ f_0\circ d_1=\varphi\circ\varepsilon\circ d_1=0$. This kernel is the image of $d_{n+1}\colon Q_{n+1}\to Q_n$. Since $P_{n+1}$ is projective, there is an $f_{n+1}$ with $d_{n+1}\circ f_{n+1}=f_n\circ d_{n+1}$.

Let $f$ and $g$ be two such chain maps, and let $h=f-g$. Then $\eta\circ h_0=0$. We construct homomorphisms $s_n\colon P_n\to Q_{n+1}$ with $h_n=d_{n+1}\circ s_n+s_{n-1}\circ d_n$, starting with $s_{-1}=0$. Suppose that $s_{n-1}$ has been constructed. The homomorphism $h_n-s_{n-1}\circ d_n$ has values in the kernel of $d_n$, or of $\eta$ if $n=0$. For $n\ge1$ this is true because

$$
\begin{aligned}
d_n\circ h_n-d_n\circ s_{n-1}\circ d_n&=\bigl(h_{n-1}-d_n\circ s_{n-1}\bigr)\circ d_n\\
&=s_{n-2}\circ d_{n-1}\circ d_n=0.
\end{aligned}
$$

As before, since $P_n$ is projective, there is an $s_n$ with $d_{n+1}\circ s_n=h_n-s_{n-1}\circ d_n$.

(2) By (1) there is a chain map $g\colon Q\to P$ with $\varepsilon\circ g_0=\eta$. The chain maps $g\circ f$ and $\mathrm{id}_P$ are both compatible with $\varepsilon$, so they are chain homotopic by (1). In the same way $f\circ g\simeq\mathrm{id}_Q$.
:::

:::{prf:corollary} Acyclic complexes of projective modules
:label: cor-acyclic-projective-contractible

Let $P$ be an acyclic chain complex of projective $R$-modules with $P_n=0$ for $n<0$. Then $P$ is contractible.
:::

:::{prf:proof}
The complex $P$ and the zero complex are projective resolutions of the zero module. So the chain map from $P$ to the zero complex is a chain homotopy equivalence by {prf:ref}`thm-comparison-of-resolutions`(2). This means that $\mathrm{id}_P\simeq0$.
:::

The complex in {prf:ref}`ex-chain-complexes`(3) consists of free modules over $\mathbb{Z}/4$, but it is not bounded from below.

:::{prf:theorem} Quasi-isomorphisms of projective complexes
:label: thm-quasi-isomorphism-projective

Let $f\colon P\to P'$ be a quasi-isomorphism of chain complexes of projective $R$-modules with $P_n=P'_n=0$ for $n<0$. Then $f$ is a chain homotopy equivalence.
:::

:::{prf:proof}
The mapping cone of $f$ is acyclic by {prf:ref}`prop-mapping-cone`(1). It consists of the projective modules $P_{n-1}\oplus P'_n$, which are zero for $n<0$. So it is contractible by {prf:ref}`cor-acyclic-projective-contractible`, and the assertion follows from {prf:ref}`prop-mapping-cone`(2).
:::

:::{prf:definition} Tor and Ext
:label: def-tor-ext

Let $n\ge0$ be an integer.

1. Let $M$ be a right $R$-module and $N$ a left $R$-module, and let $P$ be a projective resolution of $M$ by right $R$-modules. The abelian group $\mathrm{Tor}_n^R(M,N)$ is the homology $H_n(P\otimes_RN)$ of the complex with the modules $P_n\otimes_RN$ and the differentials $d_n\otimes\mathrm{id}_N$.
1. Let $M$ and $N$ be left $R$-modules, and let $P$ be a projective resolution of $M$. The abelian group $\mathrm{Ext}^n_R(M,N)$ is the cohomology $H^n(\mathrm{Hom}_R(P,N))$ of the cochain complex with the groups $\mathrm{Hom}_R(P_n,N)$ and the differentials $\varphi\mapsto\varphi\circ d_{n+1}$.

:::

These groups do not depend on the choice of the resolution. If $P$ and $Q$ are projective resolutions of $M$, {prf:ref}`thm-comparison-of-resolutions` gives a chain homotopy equivalence from $P$ to $Q$ that is unique up to homotopy. By {prf:ref}`prop-chain-homotopy` it induces isomorphisms of the groups for $P$ and for $Q$, and these isomorphisms do not depend on any choice. In the same way, homomorphisms $M\to M'$ and $N\to N'$ induce homomorphisms of the groups $\mathrm{Tor}$ and $\mathrm{Ext}$.

:::{prf:proposition} Properties of Tor and Ext
:label: prop-tor-ext

Let $M$ and $N$ be as in {prf:ref}`def-tor-ext`(1) for $\mathrm{Tor}$, and as in {prf:ref}`def-tor-ext`(2) for $\mathrm{Ext}$.

1. There are natural isomorphisms $\mathrm{Tor}_0^R(M,N)\cong M\otimes_RN$ and $\mathrm{Ext}^0_R(M,N)\cong\mathrm{Hom}_R(M,N)$.
1. If $M$ is projective, then $\mathrm{Tor}_n^R(M,N)=0$ and $\mathrm{Ext}^n_R(M,N)=0$ for $n\ge1$.
1. Let $0\to N'\to N\to N''\to0$ be an exact sequence of left $R$-modules. There are long exact sequences

   $$
   \begin{aligned}
\cdots\to\mathrm{Tor}_n^R(M,N')&\to\mathrm{Tor}_n^R(M,N)\to\mathrm{Tor}_n^R(M,N'')\\
&\to\mathrm{Tor}_{n-1}^R(M,N')\to\cdots
\end{aligned}
   $$

   and

   $$
   \begin{aligned}
   \cdots\to\mathrm{Ext}^n_R(M,N')&\to\mathrm{Ext}^n_R(M,N)\to\mathrm{Ext}^n_R(M,N'')\\
   &\to\mathrm{Ext}^{n+1}_R(M,N')\to\cdots.
   \end{aligned}
   $$

:::

:::{prf:proof}
(1) The functor $-\otimes_RN$ is right exact. So the sequence $P_1\otimes_RN\to P_0\otimes_RN\to M\otimes_RN\to0$ is exact, and $H_0(P\otimes_RN)$ is $M\otimes_RN$. The functor $\mathrm{Hom}_R(-,N)$ turns the exact sequence $P_1\to P_0\to M\to0$ into an exact sequence $0\to\mathrm{Hom}_R(M,N)\to\mathrm{Hom}_R(P_0,N)\to\mathrm{Hom}_R(P_1,N)$.

(2) The complex $M[0]$ with the identity map is a projective resolution of $M$.

(3) Let $P$ be a projective resolution of $M$. The functor $\mathrm{Hom}_R(P_n,-)$ is exact because $P_n$ is projective. The functor $P_n\otimes_R-$ is exact if $P_n$ is free, and hence also if $P_n$ is a direct summand of a free module. So the sequences $0\to P\otimes_RN'\to P\otimes_RN\to P\otimes_RN''\to0$ and $0\to\mathrm{Hom}_R(P,N')\to\mathrm{Hom}_R(P,N)\to\mathrm{Hom}_R(P,N'')\to0$ are exact sequences of complexes. The assertion follows from {prf:ref}`thm-long-exact-homology-sequence`.
:::

## Homology and cohomology

Let $C$ be a chain complex of $R$-modules and $M$ an $R$-module. We write $\mathrm{Hom}_R(C,M)$ for the cochain complex of abelian groups with the groups $\mathrm{Hom}_R(C_n,M)$ and the differentials $\varphi\mapsto\varphi\circ d_{n+1}$.

:::{prf:proposition} Evaluation of cohomology on homology
:label: prop-evaluation-pairing

Let $C$ be a chain complex of $R$-modules, $M$ an $R$-module, and $n$ an integer. There is a homomorphism

$$
\kappa\colon H^n(\mathrm{Hom}_R(C,M))\to\mathrm{Hom}_R(H_n(C),M),\qquad\kappa([\varphi])([z])=\varphi(z).
$$

For a chain map $f\colon D\to C$, cohomology classes $\xi$ of $\mathrm{Hom}_R(C,M)$, and homology classes $\zeta$ of $D$ we have $\kappa(f^*\xi)(\zeta)=\kappa(\xi)(f_*\zeta)$, where $f^*$ is induced by $\varphi\mapsto\varphi\circ f$.
:::

:::{prf:proof}
A homomorphism $\varphi\colon C_n\to M$ is a cocycle if and only if it vanishes on $B_n(C)$. So the element $\varphi(z)$ depends only on the class of the cycle $z$. If $\varphi=\psi\circ d_n$ is a coboundary, then $\varphi(z)=\psi(d_n(z))=0$ for every cycle $z$. The last formula is clear, since both sides are $\varphi(f(z))$ for $\xi=[\varphi]$ and $\zeta=[z]$.
:::

:::{prf:theorem} Universal coefficient theorem for cohomology
:label: thm-universal-coefficients

Let $R$ be a principal ideal domain, $C$ a chain complex of free $R$-modules, $M$ an $R$-module, and $n$ an integer.

1. There is an exact sequence

   $$
   \begin{aligned}
0\to\mathrm{Ext}^1_R(H_{n-1}(C),M)&\to H^n(\mathrm{Hom}_R(C,M))\\
&\xrightarrow{\kappa}\mathrm{Hom}_R(H_n(C),M)\to0.
\end{aligned}
   $$
1. If $R$ is a field, $\kappa$ is an isomorphism.

:::

:::{prf:proof}
(1) Submodules of free modules over a principal ideal domain are free, by {prf:ref}`thm-submodules-of-free-modules-over-pid`. So $Z_k(C)$ and $B_k(C)$ are free for all $k$. The differential induces an isomorphism from $C_k/Z_k(C)$ onto the free module $B_{k-1}(C)$. Hence $Z_k(C)$ is a direct summand of $C_k$, and every homomorphism from $Z_k(C)$ to $M$ extends to $C_k$.

A homomorphism $H_n(C)\to M$ is the same as a homomorphism $Z_n(C)\to M$ that vanishes on $B_n(C)$. It extends to a homomorphism $\varphi\colon C_n\to M$, which is a cocycle. So $\kappa$ is surjective.

A cocycle $\varphi$ satisfies $\kappa([\varphi])=0$ if and only if it vanishes on $Z_n(C)$, that is, if and only if $\varphi=\psi\circ d_n$ for a homomorphism $\psi\colon B_{n-1}(C)\to M$. This $\psi$ is unique. The cocycle $\varphi$ is a coboundary if and only if $\psi$ extends to $C_{n-1}$, or equivalently to $Z_{n-1}(C)$. So the kernel of $\kappa$ is isomorphic to the cokernel of the restriction map $\mathrm{Hom}_R(Z_{n-1}(C),M)\to\mathrm{Hom}_R(B_{n-1}(C),M)$. The exact sequence $0\to B_{n-1}(C)\to Z_{n-1}(C)\to H_{n-1}(C)\to0$ is a free resolution of $H_{n-1}(C)$, and therefore this cokernel is $\mathrm{Ext}^1_R(H_{n-1}(C),M)$.

(2) Every module over a field is free, so $\mathrm{Ext}^1_R$ vanishes ({prf:ref}`prop-tor-ext`(2)).
:::

So over a field the cohomology of the dual complex is the dual of the homology. For complexes of normed spaces and bounded functionals this fails in general, because the image of a bounded operator need not be closed.

% history

Boundary matrices of polyhedra, with the relation that the product of two consecutive ones is zero, appear in a paper of Poincaré of 1899. Noether pointed out in 1925 that homology is a group and not only a list of numbers, and Mayer defined chain complexes, their cycles, and their homology groups in 1929. This is reported in the survey of Weibel (Sections 1.2–1.4 of {cite}`Weibel1999`), which is also the source of most of the next paragraph.

Exact sequences first appear in an abstract of Hurewicz of 1941. Kelley and Pitcher introduced the term in 1947 and proved the exactness of the long homology sequence (Section 3.1 of {cite}`Weibel1999`). The groups $\mathrm{Hom}$ and $\mathrm{Ext}$ received their names in the paper of Eilenberg and Mac Lane of 1942 on the relation between homology and cohomology {cite:p}`EilenbergMacLane1942Extensions`. Free resolutions go back to work of Hilbert of 1890 on syzygies. Cartan proved the comparison theorem for resolutions of the trivial module of a group in his seminar of 1950–51 (Section 2.2 of {cite}`Weibel1999`). Projective modules, projective resolutions, and the general definitions of $\mathrm{Tor}$ and $\mathrm{Ext}$ appeared in the book of Cartan and Eilenberg of 1956 (Section 3.3 of {cite}`Weibel1999`).

The page follows the book of Weibel {cite:p}`Weibel1994`, where the results are stated for modules or for abelian categories. The comparison theorem is stated here for a complex of projective modules that need not be exact, as in the book of Brown (Lemma I.7.4 of {cite}`Brown1982`) and in that of Weibel (Porism 2.2.7 of {cite}`Weibel1994`). The results on mapping cones and on acyclic complexes of projective modules are stated in the book of Brown (Sections I.0, I.7, and I.8 of {cite}`Brown1982`), and the proof of the universal coefficient theorem is close to that of Hatcher (Section 3.1 of {cite}`Hatcher2002`).

% formalisation-note

Homological complexes in a category with zero morphisms, with chain and cochain complexes as special cases, are defined in Mathlib in the file `Algebra/Homology/HomologicalComplex.lean` by Johan Commelin and Kim Morrison. The other files of the folder `Algebra/Homology` contain the homology functors, quasi-isomorphisms, homotopies, and the long exact homology sequence, with the snake lemma, in abelian categories. Projective resolutions and the comparison theorem are in the folders `CategoryTheory/Preadditive/Projective` and `CategoryTheory/Abelian/Projective`. The universal coefficient theorem is formalised in Tau Ceti.
