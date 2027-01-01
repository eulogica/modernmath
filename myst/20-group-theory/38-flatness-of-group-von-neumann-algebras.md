(sec-flatness-of-group-von-neumann-algebras)=
# Flatness of group von Neumann algebras

The von Neumann algebra of a discrete group, regarded as a module over the group ring, is flat if and only if every finitely generated
subgroup of the group has a cyclic subgroup of finite index.

For example, the group ring of $\mathbb{Z}$ over $\mathbb{C}$ is the ring of Laurent polynomials in one variable. It is a principal ideal
domain, and the product of a nonzero Laurent polynomial and a nonzero element of the von Neumann algebra $L(\mathbb{Z})$ is never $0$. So
$L(\mathbb{Z})$ is flat. For a basis $s,t$ of $\mathbb{Z}^2$, on the other hand, the equation $(s-1)x+(t-1)y=0$ has solutions $x,y$ in
$L(\mathbb{Z}^2)$ that are not combinations of its solutions in the group ring. So $L(\mathbb{Z}^2)$ is not flat
({prf:ref}`ex-free-abelian-groups-and-flatness`).

This page contains, as its main results, the characterisation of the groups $G$ for which the group von Neumann algebra $L(G)$ is flat over
the group ring $kG$, where $k$ is any subring of $\mathbb{C}$ that contains $1$ ({prf:ref}`thm-flatness-of-group-von-neumann-algebras`); its
form for finitely generated groups ({prf:ref}`cor-flatness-for-finitely-generated-groups`); the theorem that $L(G)$ is flat if $G$ is
locally virtually cyclic ({prf:ref}`prop-flatness-for-locally-virtually-cyclic-groups`); the theorem that $G$ is amenable if $L(G)$ is flat
({prf:ref}`prop-flatness-and-amenability`); and the theorem that flatness of $L(G)$ makes the augmentation ideal projective if $G$ is
finitely generated and $k$ is a field ({prf:ref}`prop-flatness-and-cohomological-dimension`).

It also contains the comparison of left and right modules and of different coefficient rings
({prf:ref}`lem-flatness-and-coefficient-rings`); the passage to subgroups ({prf:ref}`prop-flatness-and-subgroups`); the product of a Laurent
polynomial and a square summable function ({prf:ref}`lem-laurent-polynomials-and-square-summable-functions`); modules over the group rings
of a group and of a subgroup of finite index ({prf:ref}`lem-flatness-and-subgroups-of-finite-index`); a description of amenability by the
right ideal of $L(G)$ that the elements $g-1$ generate ({prf:ref}`lem-trivial-module-and-amenability`); the behaviour of flatness under
quotients and under subgroups of finite index ({prf:ref}`cor-permanence-of-flatness-of-group-von-neumann-algebras`); and examples
({prf:ref}`ex-groups-with-flat-von-neumann-algebra`, {prf:ref}`ex-flatness-over-the-integers`,
{prf:ref}`ex-free-abelian-groups-and-flatness`, {prf:ref}`ex-free-groups-and-flatness`, and {prf:ref}`ex-lamplighter-group-and-flatness`).

The proof that flatness implies the condition on the subgroups rests on two deep theorems that are stated without proof on their pages. The
first says that the group ring of a group that is not amenable does not satisfy the strong rank condition
({prf:ref}`thm-strong-rank-condition-for-group-rings`). The second says that a group of cohomological dimension at most one acts on a tree
with finite stabilisers ({prf:ref}`thm-dunwoody-cohomological-dimension-one`).

**Conventions.** Groups are discrete. Throughout, $G$ is a group, $L(G)$ is its von Neumann algebra
({prf:ref}`def-group-von-neumann-algebra`), and $\lambda$ and $\rho$ are the left and the right regular representation of $G$ on
$\ell^2(G)$, so that $(\lambda_g\xi)(h)=\xi(g^{-1}h)$ and $(\rho_g\xi)(h)=\xi(hg)$. The functions $\delta_g$ with $g\in G$ are the standard
orthonormal basis of $\ell^2(G)$, and $e$ is the identity element of $G$. The letter $k$ denotes a subring of $\mathbb{C}$ that contains
$1$, and $K$ denotes a subfield of $\mathbb{C}$. The group ring $kG$ is regarded as a subring of $L(G)$, in which $g\in G$ is the unitary
operator $\lambda_g$ ({prf:ref}`prop-transpose-on-a-group-von-neumann-algebra`(2)). So $L(G)$ is a left and a right $kG$-module. By
{prf:ref}`lem-flatness-and-coefficient-rings`(1) it is flat as a left module if and only if it is flat as a right module, and then we say
that $L(G)$ is *flat over* $kG$.

An operator $x\in L(G)$ with $x\delta_e=0$ is $0$. In fact, $x$ commutes with $\rho_g$, and $\rho_g\delta_e=\delta_{g^{-1}}$, so that
$x\delta_{g^{-1}}=\rho_gx\delta_e=0$ for all $g\in G$.

The map $\varepsilon\colon kG\to k$ is the augmentation, with $\varepsilon(g)=1$ for $g\in G$, and $I_G=\ker\varepsilon$ is the augmentation
ideal. As a $k$-module it is spanned by the elements $g-1$ with $g\in G$ ({prf:ref}`lem-augmentation-ideal`). The *trivial* right
$kG$-module is $k$, on which $a\in kG$ acts as the multiplication by $\varepsilon(a)$. Results on flat and on projective modules that are
stated for modules on one side are used on the other side as well.

(sec-flatness-coefficient-rings-and-subgroups)=
## Coefficient rings and subgroups

:::{prf:lemma} Left and right modules and coefficient rings
:label: lem-flatness-and-coefficient-rings

Let $G$ be a group and let $k$ be a subring of $\mathbb{C}$ that contains $1$.

1. $L(G)$ is flat as a right $kG$-module if and only if it is flat as a left $kG$-module.
1. Let $K\subseteq\mathbb{C}$ be the field of fractions of $k$. Then $L(G)$ is flat over $kG$ if and only if it is flat over $KG$.
1. Let $k'$ be a subring of $\mathbb{C}$ with $k\subseteq k'$. If $L(G)$ is flat over $k'G$, then it is flat over $kG$.
:::

:::{prf:proof}
(1) Let $x\mapsto x^{\mathrm t}$ be the transpose of $L(G)$. It is additive, it maps $kG$ onto $kG$, and it satisfies $(x^{\mathrm
t})^{\mathrm t}=x$, $(xa)^{\mathrm t}=a^{\mathrm t}x^{\mathrm t}$, and $(ax)^{\mathrm t}=x^{\mathrm t}a^{\mathrm t}$ for $x\in L(G)$ and
$a\in kG$ ({prf:ref}`prop-transpose-on-a-group-von-neumann-algebra`). For a left $kG$-module $N$ let $N^{\mathrm t}$ be the abelian group
$N$ with the right action $y\cdot a=a^{\mathrm t}y$. This is a right $kG$-module, because $(y\cdot a)\cdot b=b^{\mathrm t}a^{\mathrm
t}y=(ab)^{\mathrm t}y$. Every right $kG$-module has the form $N^{\mathrm t}$ for exactly one left module $N$, and a map $N\to N'$ is a
homomorphism of left modules if and only if it is a homomorphism $N^{\mathrm t}\to N'^{\mathrm t}$ of right modules. The map

$$
L(G)\otimes_{kG}N\to N^{\mathrm t}\otimes_{kG}L(G),\qquad x\otimes y\mapsto y\otimes x^{\mathrm t},
$$

is well defined by {prf:ref}`prop-tensor-product-over-an-associative-ring`(1), because $y\otimes(xa)^{\mathrm t}=y\otimes a^{\mathrm
t}x^{\mathrm t}=(y\cdot a^{\mathrm t})\otimes x^{\mathrm t}=ay\otimes x^{\mathrm t}$ for $a\in kG$. In the same way $y\otimes x\mapsto
x^{\mathrm t}\otimes y$ is well defined, and it is the inverse map. These isomorphisms are natural in $N$. So the functor
$L(G)\otimes_{kG}-$ on left modules preserves injective homomorphisms if and only if the functor $-\otimes_{kG}L(G)$ on right modules does.
This is the assertion.

(2) The set $D=k\setminus\{0\}$ consists of central elements of $kG$, contains $1$, and is closed under products. Every element of $KG$ has
the form $ad^{-1}$ with $a\in kG$ and $d\in D$, where $d$ is a common denominator of the coefficients. So $KG$ is the ring of fractions of
$kG$ with respect to $D$ ({prf:ref}`def-ring-of-fractions`). Every $d\in D$ acts on $L(G)$ as the multiplication by a nonzero complex
number, which is bijective. The structure of a right $KG$-module on $L(G)$ extends the structure of a right $kG$-module. So
{prf:ref}`prop-flatness-and-localisation`(3) gives the assertion.

(3) Let $K\subseteq K'$ be the fields of fractions of $k$ and $k'$. By (2), $L(G)$ is flat over $K'G$. If $(e_i)_{i\in I}$ is a basis of
$K'$ over $K$, then $K'G=\bigoplus_{i\in I}e_iKG$ is a free right $KG$-module, hence flat
({prf:ref}`prop-sums-and-summands-of-flat-modules`(2)). So $L(G)$ is flat over $KG$ by {prf:ref}`prop-flatness-under-change-of-rings`(1),
and over $kG$ by (2).
:::

:::{prf:proposition} Subgroups
:label: prop-flatness-and-subgroups

Let $H$ be a subgroup of a group $G$, and let $k$ be a subring of $\mathbb{C}$ that contains $1$. If $L(G)$ is flat over $kG$, then $L(H)$
is flat over $kH$.
:::

:::{prf:proof}
If $T\subseteq G$ contains exactly one element of each coset $gH$, then $kG=\bigoplus_{t\in T}t\,kH$ is a free right $kH$-module, hence
flat. By {prf:ref}`prop-flatness-under-change-of-rings`(1) the flat right $kG$-module $L(G)$ is flat over $kH$. By
{prf:ref}`prop-group-von-neumann-algebra-of-a-subgroup`(3), $L(H)$ is a direct summand of $L(G)$ as a right $kH$-module. So it is flat over
$kH$ by {prf:ref}`prop-sums-and-summands-of-flat-modules`(1).
:::

(sec-flatness-for-locally-virtually-cyclic-groups)=
## Locally virtually cyclic groups

:::{prf:lemma} Laurent polynomials and square summable functions
:label: lem-laurent-polynomials-and-square-summable-functions

Let $z$ be an element of infinite order of a group $G$, and let $f$ be a nonzero element of the group ring $\mathbb{C}\langle z\rangle$ of
the subgroup $\langle z\rangle$ that $z$ generates. If $\xi\in\ell^2(G)$ and $f\xi=0$, then $\xi=0$. If $x\in L(G)$ and $fx=0$, then $x=0$.
:::

:::{prf:proof}
The element $f$ is a Laurent polynomial in $z$ with complex coefficients. So there are $m\in\mathbb{Z}$, $r\geq0$, and
$c,a_1,\dots,a_r\in\mathbb{C}$ with $c\neq0$ and

$$
f=c\,z^m(z-a_1)\cdots(z-a_r).
$$

Since $c\,z^m$ acts on $\ell^2(G)$ as an invertible operator, it suffices to show that $z-a$ acts injectively for every $a\in\mathbb{C}$.
Let $z\xi=a\xi$ with $\xi\in\ell^2(G)$. If $a=0$, then $\xi=0$, since $z$ acts as a unitary operator. Let $a\neq0$, and let $h\in G$. Then
$z^n\xi=a^n\xi$, and hence $\xi(z^{-n}h)=a^n\xi(h)$, for all $n\in\mathbb{Z}$. The elements $z^{-n}h$ with $n\in\mathbb{Z}$ are pairwise
different. So

$$
\|\xi\|^2\geq\sum_{n\in\mathbb{Z}}|\xi(z^{-n}h)|^2=|\xi(h)|^2\sum_{n\in\mathbb{Z}}|a|^{2n}.
$$

The last sum is infinite, because $|a|^{2n}\geq1$ for all $n\geq0$ or for all $n\leq0$. So $\xi(h)=0$. This proves the first assertion. If
$x\in L(G)$ and $fx=0$, then $f(x\delta_e)=0$. So $x\delta_e=0$, and therefore $x=0$, as was shown in the conventions.
:::

:::{prf:lemma} Modules over the group ring of a subgroup of finite index
:label: lem-flatness-and-subgroups-of-finite-index

Let $C$ be a subgroup of finite index $m$ in a group $H$, let $R$ be a commutative ring in which $m$ is invertible, and let $M$ be a left
$RH$-module. If $M$ is flat over $RC$, then $M$ is flat over $RH$.
:::

:::{prf:proof}
The left $RH$-module $P=RH\otimes_{RC}M$ is flat by {prf:ref}`prop-flatness-under-change-of-rings`. Let $\mu\colon P\to M$ be the
homomorphism of $RH$-modules with $\mu(a\otimes x)=ax$ ({prf:ref}`prop-tensor-product-over-an-associative-ring`), and let

$$
\sigma\colon M\to P,\qquad\sigma(x)=\frac1m\sum_{hC\in H/C}h\otimes h^{-1}x.
$$

The summand for a coset $hC$ does not depend on the choice of $h$, because $hc\otimes(hc)^{-1}x=h\otimes cc^{-1}h^{-1}x=h\otimes h^{-1}x$
for $c\in C$. The map $\sigma$ is $R$-linear. For $g\in H$ we have

$$
\sigma(gx)=\frac1m\sum_{hC\in H/C}h\otimes h^{-1}gx=g\cdot\frac1m\sum_{hC\in H/C}g^{-1}h\otimes(g^{-1}h)^{-1}x=g\,\sigma(x),
$$

because $hC\mapsto g^{-1}hC$ is a permutation of $H/C$. So $\sigma$ is a homomorphism of $RH$-modules. Since
$\mu(\sigma(x))=\frac1m\sum_{hC}hh^{-1}x=x$, the module $M$ is isomorphic to a direct summand of $P$. Hence $M$ is flat by
{prf:ref}`prop-sums-and-summands-of-flat-modules`(1).
:::

:::{prf:proposition} Locally virtually cyclic groups
:label: prop-flatness-for-locally-virtually-cyclic-groups

Let $G$ be a locally virtually cyclic group. Then $L(G)$ is flat over $kG$ for every subring $k$ of $\mathbb{C}$ that contains $1$.
:::

:::{prf:proof}
By {prf:ref}`lem-flatness-and-coefficient-rings`(3) it suffices to treat $k=\mathbb{C}$. We show that $L(G)$ is flat as a left
$\mathbb{C}G$-module. The ring $\mathbb{C}G$ is the union of its subrings $\mathbb{C}H$, where $H$ runs through the finitely generated
subgroups of $G$, and any two of these subrings are contained in a third one. By {prf:ref}`cor-flatness-and-directed-unions`(2) it suffices
to show that $L(G)$ is a flat left $\mathbb{C}H$-module for every finitely generated subgroup $H$ of $G$. By hypothesis $H$ is virtually
cyclic.

If $H$ is finite, then $\mathbb{C}H$ is semisimple by {prf:ref}`thm-maschke`, and all $\mathbb{C}H$-modules are flat by
{prf:ref}`prop-sums-and-summands-of-flat-modules`(3).

Let $H$ be infinite. Then $H$ has an infinite cyclic subgroup $C=\langle z\rangle$ of finite index. The ring $A=\mathbb{C}C$ is the ring
$\mathbb{C}[z,z^{-1}]$ of Laurent polynomials. It is a principal ideal domain. In fact, it is a subring of the field $\mathbb{C}(z)$. If $J$
is an ideal of $A$, then the ideal $J\cap\mathbb{C}[z]$ of the principal ideal domain $\mathbb{C}[z]$ is generated by one element $p$, and
$p$ generates $J$, since every $f\in J$ is $z^{-n}(z^nf)$ with $z^nf\in J\cap\mathbb{C}[z]$ for a sufficiently large $n$. By
{prf:ref}`lem-laurent-polynomials-and-square-summable-functions` the $A$-module $L(G)$ is torsion-free. So it is flat by
{prf:ref}`cor-torsion-free-and-projective-modules-over-pid`(5), where flatness is that of modules over commutative rings
({prf:ref}`def-flat-module`). This is flatness in the sense of the present page, because the tensor products agree
({prf:ref}`prop-tensor-product-over-an-associative-ring`(7)). {prf:ref}`lem-flatness-and-subgroups-of-finite-index`, with $R=\mathbb{C}$,
now shows that $L(G)$ is flat over $\mathbb{C}H$.
:::

(sec-flatness-and-amenability)=
## Amenability

:::{prf:proposition} Flatness implies amenability
:label: prop-flatness-and-amenability

Let $G$ be a group. If $L(G)$ is flat over $kG$ for a subring $k$ of $\mathbb{C}$ that contains $1$, then $G$ is amenable.
:::

:::{prf:proof}
Let $K\subseteq\mathbb{C}$ be the field of fractions of $k$, and let $S=L(G)$. By {prf:ref}`lem-flatness-and-coefficient-rings`, $S$ is a
flat left $KG$-module. Suppose that $G$ is not amenable. By {prf:ref}`thm-strong-rank-condition-for-group-rings` there are an integer
$n\geq2$ and an injective homomorphism $(KG)^n\to(KG)^{n-1}$ of right $KG$-modules. The functor $-\otimes_{KG}S$ maps it to an injective
homomorphism $S^n\to S^{n-1}$ of right $S$-modules, because $KG\otimes_{KG}S\cong S$
({prf:ref}`prop-tensor-product-over-an-associative-ring`(3) and (5)). But $S$ is a von Neumann algebra with a tracial state
({prf:ref}`def-group-von-neumann-algebra`), and so there is no such homomorphism
({prf:ref}`prop-strong-rank-condition-for-von-neumann-algebras`). This contradiction shows that $G$ is amenable.
:::

The converse fails, for example for $G=\mathbb{Z}^2$ (see also {prf:ref}`ex-free-abelian-groups-and-flatness`).

The next lemma concerns the right ideal of $L(G)$ that the elements $g-1$ with $g\in G$ generate. If $K$ is a subfield of $\mathbb{C}$ and
$I_G$ is the augmentation ideal of $KG$, this right ideal is the set $I_GL(G)$ of the finite sums $\sum_ia_ix_i$ with $a_i\in I_G$ and
$x_i\in L(G)$. It does not depend on $K$. Tensoring the exact sequence $I_G\to KG\to K\to0$ of right modules with the left module $L(G)$
gives an isomorphism $K\otimes_{KG}L(G)\cong L(G)/I_GL(G)$.

:::{prf:lemma} The trivial module and amenability
:label: lem-trivial-module-and-amenability

Let $G$ be a group, let $K$ be a subfield of $\mathbb{C}$, let $S=L(G)$, and let $J=I_GS$ be the right ideal of $S$ that the elements $g-1$
with $g\in G$ generate. The following conditions are equivalent.

- (a) $G$ is amenable.
- (b) There is a state $\varphi$ on the C*-algebra $S$ with $\varphi(g)=1$ for all $g\in G$.
- (c) $J\neq S$.
- (d) The right $KG$-module $S/J$ has a direct summand that is isomorphic to the trivial module $K$.

If $\varphi$ is a state as in (b), then $\varphi(ax)=\varepsilon(a)\varphi(x)=\varphi(xa)$ for all $a\in\mathbb{C}G$ and $x\in S$, and the
map $K\to S/J$, $c\mapsto c+J$, is an isomorphism onto a direct summand of the right $KG$-module $S/J$.
:::

:::{prf:proof}
(a)$\Rightarrow$(b) For a finite set $E\subseteq G$ and $\eta>0$ let $C(E,\eta)$ be the set of the states $\varphi$ on $S$ with
$|\varphi(g)-1|\leq\eta$ for all $g\in E$. The states on $S$ are the linear functionals $\varphi$ with $\varphi(1)=1$ and $\varphi(a)\geq0$
for all $a\geq0$, since such a functional has the norm $\varphi(1)$ ({prf:ref}`lem-positive-continuous`). So $C(E,\eta)$ is a weak* closed
subset of the unit ball of the dual space of $S$. It is not empty. In fact, by {prf:ref}`thm-amenable-folner` there is a finite nonempty set
$F\subseteq G$ with $|gF\mathbin{\triangle}F|\leq2\eta|F|$ for all $g\in E$. The function $\xi=|F|^{-1/2}1_F$ is a unit vector in
$\ell^2(G)$, and $\lambda_g\xi=|F|^{-1/2}1_{gF}$. Since $|gF|=|F|$, we have

$$
\langle\lambda_g\xi,\xi\rangle=\frac{|gF\cap F|}{|F|}=1-\frac{|gF\mathbin{\triangle}F|}{2|F|}\in[1-\eta,1]\qquad(g\in E).
$$

So the vector state $x\mapsto\langle x\xi,\xi\rangle$ is in $C(E,\eta)$. The intersection of finitely many sets $C(E_i,\eta_i)$ contains
$C(\bigcup_iE_i,\min_i\eta_i)$, so it is not empty. The unit ball is weak* compact ({prf:ref}`thm-banach-alaoglu`). Hence there is a state
$\varphi$ in the intersection of all the sets $C(E,\eta)$, and $\varphi(g)=1$ for all $g\in G$.

(b)$\Rightarrow$(d) Let $\varphi$ be a state as in (b), let $g\in G$, and let $b=g-1$. Since $g$ is unitary, $b^*b=bb^*=2-g-g^{-1}$, so that
$\varphi(b^*b)=\varphi(bb^*)=0$. The Cauchy–Schwarz inequality ({prf:ref}`def-state`) gives, for $x\in S$,

$$
|\varphi(bx)|^2\leq\varphi(x^*x)\,\varphi(bb^*)=0\qquad\text{and}\qquad|\varphi(xb)|^2\leq\varphi(b^*b)\,\varphi(xx^*)=0.
$$

So $\varphi(gx)=\varphi(x)=\varphi(xg)$. By linearity $\varphi(ax)=\varepsilon(a)\varphi(x)=\varphi(xa)$ for all $a\in\mathbb{C}G$. In
particular $\varphi$ is $0$ on $J$. Let $\pi\colon\mathbb{C}\to K$ be a $K$-linear map with $\pi(1)=1$. The map

$$
S/J\to K,\qquad x+J\mapsto\pi(\varphi(x)),
$$

is a homomorphism of right $KG$-modules, because $\pi(\varphi(xa))=\pi(\varphi(x)\varepsilon(a))=\pi(\varphi(x))\varepsilon(a)$ for $a\in
KG$. The map $K\to S/J$, $c\mapsto c+J$, is a homomorphism of right $KG$-modules as well, because $ca-c\varepsilon(a)=(a-\varepsilon(a))c\in
J$ for $a\in KG$. The composite $K\to S/J\to K$ maps $c$ to $\pi(\varphi(c))=\pi(c)=c$. So $K\to S/J$ is an isomorphism onto a direct
summand.

(d)$\Rightarrow$(c) If $J=S$, then $S/J=0$ has no direct summand that is isomorphic to $K$.

(c)$\Rightarrow$(a) Suppose that $G$ is not amenable. By {prf:ref}`thm-amenable-folner` there are a finite set $E\subseteq G$ and $\eta>0$
such that for every function $p\geq0$ on $G$ with finite support and $\|p\|_1=1$ there is $g\in E$ with $\|gp-p\|_1\geq\eta$, where
$(gp)(h)=p(g^{-1}h)$. Let $\xi\in\ell^2(G)$ be a unit vector with finite support. For $p=|\xi|^2$ we have $gp=|\lambda_g\xi|^2$, and by the
Cauchy–Schwarz inequality

$$
\|gp-p\|_1\leq\sum_{h\in G}|(\lambda_g\xi)(h)-\xi(h)|\bigl(|(\lambda_g\xi)(h)|+|\xi(h)|\bigr)\leq2\|\lambda_g\xi-\xi\|.
$$

So $\|\lambda_g\xi-\xi\|\geq\eta/2$ for some $g\in E$. Let

$$
a=\sum_{g\in E}(g-1)(g-1)^*\in S.
$$

Since $(g-1)(g-1)^*=(g-1)^*(g-1)$, we get $\langle a\xi,\xi\rangle=\sum_{g\in E}\|\lambda_g\xi-\xi\|^2\geq\eta^2/4$. The functions with
finite support are dense in $\ell^2(G)$, so $\langle a\xi,\xi\rangle\geq\frac{\eta^2}4\|\xi\|^2$ for all $\xi\in\ell^2(G)$. Hence the
spectrum of the self-adjoint operator $a$ is contained in $[\eta^2/4,\infty)$, and $a$ is an invertible operator. Its inverse commutes with
the commutant of $S$, because $a$ does, and so it is in $S$. Since the right ideal $J$ contains $a$, it contains $aa^{-1}=1$, and $J=S$.

The last assertion of the lemma was shown in the proof that (b) implies (d).
:::

(sec-characterisation-of-flatness)=
## The augmentation ideal and the characterisation

:::{prf:proposition} Flatness and cohomological dimension
:label: prop-flatness-and-cohomological-dimension

Let $K$ be a subfield of $\mathbb{C}$, and let $G$ be a finitely generated group such that $L(G)$ is flat over $KG$. Then the augmentation
ideal $I_G$ of $KG$ is a finitely generated projective module, as a right ideal and as a left ideal, and $\operatorname{cd}_K(G)\leq1$.
:::

:::{prf:proof}
Let $R=KG$, $S=L(G)$, and $I=I_G$, regarded as a right ideal of $R$. By {prf:ref}`lem-augmentation-ideal-of-a-finitely-generated-group`(1)
there are $g_1,\dots,g_n\in G$ such that the elements $g_i-1$ generate the right ideal $I$ of $R$. They also generate the right ideal $IS$
of $S$. So $IS$ is a finitely generated submodule of the free right $S$-module $S$, and it is projective by
{prf:ref}`thm-von-neumann-algebras-are-semihereditary`(1).

First we show that $I$ is flat. The right $S$-modules $S$ and $IS$ are projective, hence flat
({prf:ref}`prop-sums-and-summands-of-flat-modules`(2)). Since $S$ is flat as a right $R$-module, both are flat right $R$-modules by
{prf:ref}`prop-flatness-under-change-of-rings`(1). The exact sequence

$$
0\to IS\to S\to S/IS\to0
$$

of right $R$-modules shows that $\operatorname{fd}_R(S/IS)\leq1$ ({prf:ref}`def-flat-dimension`). The group $G$ is amenable by
{prf:ref}`prop-flatness-and-amenability`. So the trivial right $R$-module $K$ is isomorphic to a direct summand of $S/IS$ by
{prf:ref}`lem-trivial-module-and-amenability`, and $\operatorname{fd}_R(K)\leq1$ by {prf:ref}`prop-properties-of-flat-dimension`(1). In the
exact sequence $0\to I\to R\to K\to0$ of right $R$-modules the module $R$ is flat. Hence $I$ is flat by
{prf:ref}`prop-flat-dimension-and-tor`(2).

Next we show that $I$ is projective. Since $S$ is flat as a left $R$-module, the inclusion $I\to R$ induces an injective homomorphism
$I\otimes_RS\to R\otimes_RS\cong S$ of right $S$-modules, $a\otimes x\mapsto ax$
({prf:ref}`prop-tensor-product-over-an-associative-ring`(3)). Its image is $IS$. So $I\otimes_RS\cong IS$ is a projective right $S$-module.
The right $R$-module $I$ is finitely generated and flat, and $R$ is a subring of $S$. So $I$ is projective by
{prf:ref}`thm-finitely-generated-flat-modules-and-extension-of-scalars`.

By {prf:ref}`prop-cohomological-dimension-at-most-one` it follows that $\operatorname{cd}_K(G)\leq1$, and that $I_G$ is a finitely generated
projective module as a left ideal, too.
:::

The converse of the proposition fails, since a free group of rank $2$ has cohomological dimension $1$ over $K$
({prf:ref}`prop-cohomological-dimension-of-free-groups`), but is not amenable. The field $K$ cannot be replaced by an arbitrary subring of
$\mathbb{C}$, and the hypothesis that $G$ is finitely generated cannot be omitted (see also {prf:ref}`ex-flatness-over-the-integers` and
{prf:ref}`ex-groups-with-flat-von-neumann-algebra`(2)).

:::{prf:theorem} Groups whose von Neumann algebra is flat over the group ring
:label: thm-flatness-of-group-von-neumann-algebras

Let $G$ be a discrete group, and let $k$ be a subring of $\mathbb{C}$ that contains $1$. The following conditions are equivalent.

1. The group von Neumann algebra $L(G)$ is a flat right module over the group ring $kG$.
1. The group von Neumann algebra $L(G)$ is a flat left module over the group ring $kG$.
1. $G$ is locally virtually cyclic, that is, every finitely generated subgroup of $G$ has a cyclic subgroup of finite index.

In particular, the flatness of $L(G)$ over $kG$ does not depend on $k$: the algebra $L(G)$ is flat over $\mathbb{Z}G$ if and only if it is
flat over $\mathbb{C}G$.
:::

:::{prf:proof}
The conditions (1) and (2) are equivalent by {prf:ref}`lem-flatness-and-coefficient-rings`(1), and (3) implies them by
{prf:ref}`prop-flatness-for-locally-virtually-cyclic-groups`.

Let $L(G)$ be flat over $kG$, and let $H$ be a finitely generated subgroup of $G$. By {prf:ref}`prop-flatness-and-subgroups`, $L(H)$ is flat
over $kH$. Let $K\subseteq\mathbb{C}$ be the field of fractions of $k$. By {prf:ref}`lem-flatness-and-coefficient-rings`(2), $L(H)$ is flat
over $KH$. So $\operatorname{cd}_K(H)\leq1$ by {prf:ref}`prop-flatness-and-cohomological-dimension`, and $H$ is amenable by
{prf:ref}`prop-flatness-and-amenability`. A finitely generated amenable group whose cohomological dimension over a nonzero commutative ring
is at most one is virtually cyclic ({prf:ref}`cor-amenable-groups-of-cohomological-dimension-one`(1)). Hence $H$ is virtually cyclic, and
(3) holds.
:::

By {prf:ref}`prop-flatness-and-tor` the conditions of the theorem hold if and only if the groups $\mathrm{Tor}^{kG}_n(L(G),V)$ are $0$ for
all left $kG$-modules $V$ and all $n\geq1$. So for every group that is not locally virtually cyclic there is a left $kG$-module $V$ with
$\mathrm{Tor}^{kG}_1(L(G),V)\neq0$.

:::{prf:corollary} Finitely generated groups
:label: cor-flatness-for-finitely-generated-groups

Let $G$ be a finitely generated group, let $k$ be a subring of $\mathbb{C}$ that contains $1$, and let $K$ be a subfield of $\mathbb{C}$.
The following conditions are equivalent.

1. $L(G)$ is flat over $kG$.
1. $G$ is virtually cyclic.
1. $G$ is amenable, and $\operatorname{cd}_K(G)\leq1$.
1. $G$ is amenable, and $G$ has a free subgroup of finite index.
:::

:::{prf:proof}
A finitely generated group is locally virtually cyclic if and only if it is virtually cyclic ({prf:ref}`prop-virtually-cyclic-groups`(2)).
So (1) and (2) are equivalent by {prf:ref}`thm-flatness-of-group-von-neumann-algebras`. The condition (2) implies (3) by
{prf:ref}`prop-virtually-cyclic-groups`(3) and {prf:ref}`cor-amenable-groups-of-cohomological-dimension-one`(2), and (3) implies (2) by part
(1) of the same corollary. The conditions (3) and (4) are equivalent by {prf:ref}`cor-virtually-free-groups-and-cohomological-dimension`,
because every positive integer is invertible in $K$.
:::

:::{prf:corollary} Permanence properties
:label: cor-permanence-of-flatness-of-group-von-neumann-algebras

Let $G$ be a group and let $k$ be a subring of $\mathbb{C}$ that contains $1$.

1. $L(G)$ is flat over $kG$ if and only if $L(H)$ is flat over $kH$ for every finitely generated subgroup $H$ of $G$.
1. If $L(G)$ is flat over $kG$, and $N$ is a normal subgroup of $G$, then $L(G/N)$ is flat over $k(G/N)$.
1. If $H$ is a subgroup of finite index in $G$, and $L(H)$ is flat over $kH$, then $L(G)$ is flat over $kG$.
:::

:::{prf:proof}
(1) By {prf:ref}`cor-flatness-for-finitely-generated-groups`, the condition on the subgroups $H$ says that every finitely generated subgroup
of $G$ is virtually cyclic. So {prf:ref}`thm-flatness-of-group-von-neumann-algebras` gives the assertion.

(2) Quotient groups of locally virtually cyclic groups are locally virtually cyclic ({prf:ref}`prop-virtually-cyclic-groups`(1)). So the
assertion follows from {prf:ref}`thm-flatness-of-group-von-neumann-algebras`.

(3) By {prf:ref}`thm-flatness-of-group-von-neumann-algebras`, $H$ is locally virtually cyclic, and it suffices to show that $G$ is locally
virtually cyclic. Let $G'$ be a finitely generated subgroup of $G$. The index of $H'=G'\cap H$ in $G'$ is at most the index of $H$ in $G$.
So $H'$ is finitely generated by {prf:ref}`cor-finite-index-generators`, and it has a cyclic subgroup $C$ of finite index. Then $C$ has
finite index in $G'$. So $G'$ is virtually cyclic.
:::

(sec-examples-of-flatness-of-group-von-neumann-algebras)=
## Examples

:::{prf:example} Groups with a flat von Neumann algebra
:label: ex-groups-with-flat-von-neumann-algebra

Let $k$ be a subring of $\mathbb{C}$ that contains $1$.

1. By {prf:ref}`prop-flatness-for-locally-virtually-cyclic-groups` and {prf:ref}`ex-virtually-cyclic-groups` the algebra $L(G)$ is flat over
   $kG$ if $G$ is finite, infinite cyclic, or the infinite dihedral group, if $G=\mathbb{Q}$, and if every finitely generated subgroup of
   $G$ is finite. The last condition holds for $\mathbb{Q}/\mathbb{Z}$ and for the group of the permutations of an infinite set that move
   only finitely many elements. The algebra $L(G)$ is also flat if $G=\mathbb{Z}\times F$ and every finitely generated subgroup of $F$ is
   finite. In fact, every finitely generated subgroup of $G$ is then contained in $\mathbb{Z}\times F_0$ for a finite subgroup $F_0$ of $F$.
   This group has a cyclic subgroup of index $|F_0|$, and subgroups of virtually cyclic groups are virtually cyclic
   ({prf:ref}`prop-virtually-cyclic-groups`(1)).
1. In {prf:ref}`prop-flatness-and-cohomological-dimension` and in {prf:ref}`cor-flatness-for-finitely-generated-groups` the group must be
   finitely generated. The algebra $L(\mathbb{Q})$ is flat over $K\mathbb{Q}$ for every subfield $K$ of $\mathbb{C}$, but $\mathbb{Q}$ is
   not virtually cyclic, and $\operatorname{cd}_K(\mathbb{Q})\geq2$ ({prf:ref}`ex-virtually-cyclic-groups`(2)).
1. Even if $L(G)$ is flat, extension of scalars to $L(G)$ can map nonzero modules to $0$. Let $z\in G$ have infinite order. The operator
   $z-2=-2(1-\frac12z)$ is invertible in $L(G)$, because the norm of $\frac12z$ is $\frac12$, and its inverse is
   $y=-\sum_{n\geq0}2^{-n-1}z^n$. The function $y\delta_e$ has the value $-2^{-n-1}$ at $z^n$ for $n\geq0$. So its support is infinite, and
   $y$ is not in $kG$. Hence $z-2$ has no left inverse in $kG$, and the left module $V=kG/kG(z-2)$ is not $0$. But $L(G)\otimes_{kG}V\cong
   L(G)/L(G)(z-2)=0$ ({prf:ref}`prop-tensor-product-over-an-associative-ring`(6)).
:::

:::{prf:example} Integer coefficients and finite groups
:label: ex-flatness-over-the-integers

In {prf:ref}`prop-flatness-and-cohomological-dimension` the field $K$ cannot be replaced by the ring $\mathbb{Z}$. Let $G$ be a finite group
with more than one element. If $x\in L(G)$ and $x\delta_e=\sum_ga_g\delta_g$, then $x-\sum_ga_gg$ maps $\delta_e$ to $0$, and so
$x=\sum_ga_gg$. Hence $L(G)=\mathbb{C}G$. By {prf:ref}`prop-flatness-for-locally-virtually-cyclic-groups` it is flat over $\mathbb{Z}G$. But
$\operatorname{cd}_{\mathbb{Z}}(G)=\infty$ by {prf:ref}`prop-cohomological-dimension-of-finite-groups`(3). So the augmentation ideal $I$ of
$\mathbb{Z}G$ is not projective ({prf:ref}`prop-cohomological-dimension-at-most-one`).

The ideal $I$ is not even flat. It is finitely generated, because it is spanned by the finitely many elements $g-1$ with $g\in G$. Let
$S=L(G)$. As in the proof of {prf:ref}`prop-flatness-and-cohomological-dimension` we have $I\otimes_{\mathbb{Z}G}S\cong IS$, because $S$ is
flat over $\mathbb{Z}G$, and the finitely generated right ideal $IS$ of the von Neumann algebra $S$ is projective
({prf:ref}`thm-von-neumann-algebras-are-semihereditary`(1)). If $I$ were flat, it would be projective by
{prf:ref}`thm-finitely-generated-flat-modules-and-extension-of-scalars`.

The step that fails for $\mathbb{Z}$ is the splitting of the trivial module in {prf:ref}`lem-trivial-module-and-amenability`. The
augmentation $\mathbb{C}G\to\mathbb{C}$ induces an isomorphism from $S/IS$ onto $\mathbb{C}$. In the abelian group $\mathbb{C}$, and hence
in each of its quotient groups, every element is the double of an element. This is not so in $\mathbb{Z}$. Since a direct summand is
isomorphic to a quotient, $\mathbb{Z}$ is not isomorphic to a direct summand of $S/IS$.
:::

:::{prf:example} Groups that contain a free abelian group of rank two
:label: ex-free-abelian-groups-and-flatness

Let $k$ be a subring of $\mathbb{C}$ that contains $1$. If $G$ has a subgroup that is isomorphic to $\mathbb{Z}^2$, then $L(G)$ is not flat
over $kG$. This follows from {prf:ref}`thm-flatness-of-group-von-neumann-algebras`, since $\mathbb{Z}^2$ is not virtually cyclic
({prf:ref}`ex-virtually-cyclic-groups`(4)). It can also be seen directly, as follows. By {prf:ref}`prop-flatness-and-subgroups` it suffices
to treat the group $G=\mathbb{Z}^2$, which we write multiplicatively with a basis $s,t$. So $kG$ is the ring $k[s,s^{-1},t,t^{-1}]$ of
Laurent polynomials in two variables, which is a domain.

Let $\mathbb{T}$ be the circle group of the complex numbers of absolute value $1$, and let $\mathbb{T}^2$ carry its normalised Haar measure.
We write $(s,t)$ for the points of $\mathbb{T}^2$, so that every $g=s^mt^n\in G$ is also a function on $\mathbb{T}^2$. These functions form
an orthonormal basis of $L^2(\mathbb{T}^2)$. So there is a unitary operator $U\colon\ell^2(G)\to L^2(\mathbb{T}^2)$ that maps $\delta_g$ to
the function $g$, and $U\lambda_gU^*$ is the multiplication by the function $g$. Let $M_f$ be the multiplication by a bounded measurable
function $f$ on $\mathbb{T}^2$. It commutes with the operators $U\lambda_gU^*$. Since $G$ is abelian, $\rho_g=\lambda_{g^{-1}}$. So
$U^*M_fU$ commutes with $\rho_g$ for all $g\in G$, and it is an element of $L(G)$.

Let $u=|s-1|+|t-1|$. This function on $\mathbb{T}^2$ is $0$ only at the point $(1,1)$, and the functions $-(t-1)/u$ and $(s-1)/u$ are
bounded by $1$ outside this point. Let $x$ and $y$ be the elements of $L(G)$ that belong to these two functions. Then

$$
(s-1)x+(t-1)y=0.
$$

Suppose that $L(G)$ is a flat left $kG$-module. By {prf:ref}`thm-equational-criterion-over-associative-rings` there are finitely many
elements $z_j\in L(G)$ and $b_j,b_j'\in kG$ with $x=\sum_jb_jz_j$, $y=\sum_jb_j'z_j$, and $(s-1)b_j+(t-1)b_j'=0$ for all $j$. The
homomorphism of rings $kG\to k[s,s^{-1}]$ with $s\mapsto s$ and $t\mapsto1$ has the kernel $(t-1)kG$. It maps $(s-1)b_j$ to $0$, and since
$k[s,s^{-1}]$ is a domain, it maps $b_j$ to $0$. So $b_j=-(t-1)c_j$ for some $c_j\in kG$. Hence

$$
x=-(t-1)w\qquad\text{with}\qquad w=\sum_jc_jz_j\in L(G).
$$

Let $W=U(w\delta_e)$, a function in $L^2(\mathbb{T}^2)$. Since $U\delta_e$ is the constant function $1$, the function $U(x\delta_e)$ is
$-(t-1)/u$, and it is also $-(t-1)W$. So $W=1/u$ almost everywhere. But $1/u$ is not square integrable. In fact, for $s=e^{\mathrm i\alpha}$
and $t=e^{\mathrm i\beta}$ with $\alpha,\beta\in(-\pi,\pi]$ we have $u\leq|\alpha|+|\beta|\leq\sqrt{2(\alpha^2+\beta^2)}$, and

$$
\int_{\alpha^2+\beta^2\leq1}\frac{d\alpha\,d\beta}{2(\alpha^2+\beta^2)}=\int_0^1\frac{\pi}{r}\,dr=\infty.
$$

This contradiction shows that $L(G)$ is not flat over $kG$. In particular, the class of the groups $G$ for which $L(G)$ is flat over $kG$ is
not closed under direct products.
:::

:::{prf:example} Groups that contain a free group of rank two
:label: ex-free-groups-and-flatness

Let $G$ be a group with a free subgroup that has a basis of two elements $a$ and $b$, and let $k$ be a subring of $\mathbb{C}$ that contains
$1$. Then $L(G)$ is not flat over $kG$ by {prf:ref}`prop-flatness-and-amenability`, because $G$ is not amenable
({prf:ref}`cor-amenable-solvable-free`(2)). For these groups the proof does not need the general theorem on groups that are not amenable
(see also {prf:ref}`thm-strong-rank-condition-for-group-rings`), as the following argument shows. The map

$$
(kG)^2\to kG,\qquad(x,y)\mapsto x(a-1)+y(b-1),
$$

is an injective homomorphism of left $kG$-modules ({prf:ref}`ex-group-rings-with-free-subgroups`). The functor $L(G)\otimes_{kG}-$ maps it
to the homomorphism $L(G)^2\to L(G)$ that is given by the same formula. This homomorphism of left $L(G)$-modules is not injective by
{prf:ref}`prop-strong-rank-condition-for-von-neumann-algebras`. So the functor does not preserve injective homomorphisms, and $L(G)$ is not
a flat right $kG$-module. In other words, there are operators $x,y\in L(G)$, not both $0$, with $x(a-1)+y(b-1)=0$, but the group ring
contains no such elements.
:::

:::{prf:example} The lamplighter group
:label: ex-lamplighter-group-and-flatness

The following group is amenable, and it has no subgroup that is isomorphic to $\mathbb{Z}^2$ or to a free group of rank two. Let $B$ be the
direct sum of copies of $\mathbb{Z}/2$ indexed by $\mathbb{Z}$, and let $G=B\rtimes\langle t\rangle$, where $t$ has infinite order and
conjugation by $t$ maps the summand with the index $n$ to the summand with the index $n+1$. If $a$ is the generator of the summand with the
index $0$, then $t^nat^{-n}$ generates the summand with the index $n$. So $G$ is generated by $a$ and $t$. It is solvable, hence amenable,
and it has no free subgroup of rank $2$ ({prf:ref}`cor-amenable-solvable-free`). A torsion-free subgroup of $G$ has only the identity
element in common with $B$. So it is isomorphic to a subgroup of $G/B\cong\mathbb{Z}$, and it is cyclic. In particular, $G$ has no subgroup
that is isomorphic to $\mathbb{Z}^2$.

The subgroup $B$ is not finitely generated, because finitely many elements of $B$ generate a finite group and $B$ is infinite. But subgroups
of virtually cyclic groups are finitely generated ({prf:ref}`prop-virtually-cyclic-groups`(1) and (2)). So the finitely generated group $G$
is not virtually cyclic, and it is not locally virtually cyclic. By {prf:ref}`thm-flatness-of-group-von-neumann-algebras`, $L(G)$ is not
flat over $kG$ for any subring $k$ of $\mathbb{C}$ that contains $1$.
:::

% history

Lück proved in a preprint of 1997 that for an amenable group $G$ the groups $\mathrm{Tor}_n^{\mathbb{C}G}(L(G),V)$ with $n\geq1$ have the
von Neumann dimension $0$ for every $\mathbb{C}G$-module $V$ (Theorem 5.1 of {cite}`Lueck1997Dimension`). In view of this theorem he asked
when $L(G)$ is flat over $\mathbb{C}G$, that is, when these groups are $0$. He observed that flatness passes to subgroups and can be tested
on the finitely generated ones, that it holds for $G$ if it holds for a subgroup of finite index, that it holds for virtually cyclic groups,
and that it fails for groups that contain $\mathbb{Z}*\mathbb{Z}$ or $\mathbb{Z}\times\mathbb{Z}$. He added that he knew no finitely
presented groups except the virtually cyclic ones for which $L(G)$ is flat (Remark 5.15, pp. 25–26 of {cite}`Lueck1997Dimension`). The
question and these remarks were published in 1998 {cite:p}`Lueck1998`, as Lupini records (Section 1 of {cite}`LupiniFlatness2026`). In an
article of 2001 he wrote that the virtually cyclic groups are conjecturally the only groups for which $L(G)$ is flat (text after Theorem 11
of {cite}`Lueck2001`). His book of 2002 states the conjecture that $L(G)$ is flat over $\mathbb{C}G$ if and only if $G$ is virtually cyclic
(Conjecture 6.49, p. 263 of {cite}`Lueck2002`), and he repeated it in a survey (Conjecture 5.5 of {cite}`Lueck2009`). The book also proves
that $L(G)\otimes_{\mathbb{C}G}\mathbb{C}$ is nonzero if and only if $G$ is amenable (Lemma 6.36, p. 258 of {cite}`Lueck2002`). The proof
there uses the spectral radius of a convolution operator, where the proof of {prf:ref}`lem-trivial-module-and-amenability` uses almost
invariant vectors.

Linnell, Lück, and Schick showed in 2003 that the algebra of the unbounded operators that are affiliated to $L(G)$ is not flat over
$\mathbb{C}G$ if $G$ contains the wreath product of a nontrivial finite group with $\mathbb{Z}$, for example the lamplighter group (Theorem
2, p. 316 of {cite}`LinnellLueckSchick2003`). Since this algebra is flat over $L(G)$ (Theorem 8.22(2), p. 327 of {cite}`Lueck2002`), $L(G)$
is not flat over $\mathbb{C}G$ either. Their proof studies the kernel of a surjection from a free module onto the augmentation ideal by
extension of scalars to this algebra (Lemmas 4 and 5, p. 317 of {cite}`LinnellLueckSchick2003`).

For groups that are not finitely generated the condition in the conjecture has to be a local one. The complex group ring of a locally finite
group is von Neumann regular (Example 8.21, p. 327 of {cite}`Lueck2002`), so that all its modules are flat. In his dissertation of 2012
Mattox stated the conjecture with locally virtually cyclic groups, and proved that the von Neumann algebras of these groups are flat over
the complex group ring (Conjecture 1.1.1, p. 2, and Theorem 3.3.5, p. 46 of {cite}`Mattox2012`). He proved the converse for elementary
amenable groups without infinite locally finite normal subgroups (Theorem 5.5.1, p. 66 of {cite}`Mattox2012`), and for some extensions of
infinite locally finite groups, among them the lamplighter group (Theorem 6.2.10, p. 71 of {cite}`Mattox2012`). His paper of 2016 contains
the proof for torsion-free elementary amenable groups, and says that the converse is open in general (Section 1, p. 77, and Theorem 6.4, p.
89 of {cite}`Mattox2016`). Degrijse recalled the conjecture in its local form for countable groups in 2017, next to a characterisation of
the countable locally virtually cyclic groups by their Bredon cohomology (p. 937 of {cite}`Degrijse2017`).

Kropholler and Lorensen proved in 2019 that a group $G$ is amenable if and only if the groups $\mathrm{Tor}_n^{\mathbb{C}G}(L(G),V)$ with
$n\geq1$ have the von Neumann dimension $0$ for every $\mathbb{C}G$-module $V$ (Corollary A, p. 2 of {cite}`KrophollerLorensen2019`), as
Lück had conjectured (Conjecture 6.48, p. 262 of {cite}`Lueck2002`). In particular, $G$ is amenable if $L(G)$ is flat over $\mathbb{C}G$.

Lupini proved in a preprint of 2026 that the local form of the conjecture is true for all discrete groups, and that $\mathbb{C}$ can be
replaced by any of its subrings that contain $1$ (Theorem 1.1 of {cite}`LupiniFlatness2026`).
{prf:ref}`thm-flatness-of-group-von-neumann-algebras` is this result, and {prf:ref}`cor-flatness-for-finitely-generated-groups` contains the
conjecture of 2002 for finitely generated groups. Also {prf:ref}`lem-flatness-and-coefficient-rings`,
{prf:ref}`prop-flatness-and-amenability` and {prf:ref}`prop-flatness-and-cohomological-dimension`, the construction of a direct summand in
{prf:ref}`lem-trivial-module-and-amenability`, and {prf:ref}`ex-flatness-over-the-integers` come from the preprint, which has not been
refereed. The proof uses a theorem of Bartholdi on group rings of groups that are not amenable (Theorem 1.1, p. 1419 of
{cite}`Bartholdi2017`), a theorem of Jøndrup on finitely generated flat modules (Theorem 3.1, p. 107 of {cite}`Jondrup1970`), and a theorem
of Dunwoody on groups of cohomological dimension one (Theorem 1.1, p. 193, and Corollary 1.2, p. 194 of {cite}`Dunwoody1979`). Their
histories are on [](#sec-invariant-basis-number), [](#sec-flat-modules-over-associative-rings), and
[](#sec-cohomological-dimension-of-groups).

% formalisation-note

Tau Ceti defines the von Neumann algebra of a discrete group in `TauCeti/Analysis/VonNeumannAlgebra/Group/Basic.lean`, with its trace and
with the injective homomorphism from the complex group ring, and the folder `TauCeti/RingTheory/Flat/Balanced` contains flat modules over
arbitrary rings. Mathlib defines virtually cyclic groups in `Mathlib/GroupTheory/SpecificGroups/VirtuallyCyclic.lean`. No declarations were
found for the results of this page.
