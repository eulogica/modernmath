(sec-standard-subspaces)=
# Standard subspaces of a Hilbert space

A standard subspace of a complex Hilbert space is a closed real linear subspace that shares only
the vector zero with its multiple by the imaginary unit and that, together with this multiple,
spans a dense subspace.

For instance, $\mathbb{R}^n$ is a standard subspace of $\mathbb{C}^n$, and for a von Neumann algebra
$M$ on $H$ with a cyclic and separating vector $\Omega$ the closure of the set of the vectors
$a\Omega$ with $a\in M$ self-adjoint is a standard subspace of $H$.

This page contains the following. A complex Hilbert space is a real Hilbert space for the real part
of its inner product, and the imaginary part is a symplectic form on it
({prf:ref}`prop-underlying-real-hilbert-space`). The symplectic complement
({prf:ref}`def-symplectic-complement`) is studied in
{prf:ref}`prop-symplectic-complement`. Cyclic, separating, and standard subspaces are defined
in {prf:ref}`def-standard-subspace`; the symplectic complement exchanges the first two
properties and preserves the third ({prf:ref}`prop-standard-symplectic-complement`).
{prf:ref}`ex-standard-subspaces` has subspaces of $\mathbb{C}^n$, of $L^2(\mu)$, and of
$\mathbb{C}^2$. A standard subspace $K$ has a Tomita operator, the antilinear operator
$x+iy\mapsto x-iy$ ({prf:ref}`def-tomita-operator`), and in this way the standard subspaces
correspond to the closed, densely defined, antilinear involutions
({prf:ref}`thm-tomita-operator`); the symplectic complement corresponds to the adjoint
({prf:ref}`thm-tomita-adjoint`). {prf:ref}`thm-standard-subspace-von-neumann` treats the
subspaces given by a von Neumann algebra and a vector
({prf:ref}`def-cyclic-separating-vector`).

On this page $H$ is a Hilbert space over $\mathbb{C}$, with an inner product that is linear in the
first variable. A *real subspace* of $H$ is a linear subspace of $H$ regarded as a vector space
over $\mathbb{R}$, and $iX=\{ix:x\in X\}$ for $X\subseteq H$. A prime denotes the symplectic
complement of a set of vectors and the commutant of a set of operators.

:::{prf:proposition} The underlying real Hilbert space
:label: prop-underlying-real-hilbert-space

For $x,y\in H$ put $\langle x,y\rangle_{\mathbb{R}}=\operatorname{Re}\langle x,y\rangle$.

1. $\langle\cdot,\cdot\rangle_{\mathbb{R}}$ is an inner product on the real vector space $H$, with
   the same norm $\|\cdot\|$, and makes $H$ a real Hilbert space.
1. $\operatorname{Im}\langle x,y\rangle=\langle x,iy\rangle_{\mathbb{R}}
   =-\langle ix,y\rangle_{\mathbb{R}}$ for $x,y\in H$. The form
   $(x,y)\mapsto\operatorname{Im}\langle x,y\rangle$ is bilinear over $\mathbb{R}$ and antisymmetric,
   and if $\operatorname{Im}\langle x,y\rangle=0$ for every $y\in H$, then $x=0$.
1. For a set $X\subseteq H$ let
   $X^{\perp_{\mathbb{R}}}=\{x\in H:\langle x,y\rangle_{\mathbb{R}}=0\text{ for every }y\in X\}$, the
   orthogonal complement of $X$ in the real Hilbert space $H$. If $X$ is a complex linear subspace of
   $H$, then $X^{\perp_{\mathbb{R}}}=X^\perp$.
:::

:::{prf:proof}
(1) The real part of a sesquilinear form is bilinear over $\mathbb{R}$; it is symmetric because
$\langle y,x\rangle=\overline{\langle x,y\rangle}$; and
$\langle x,x\rangle_{\mathbb{R}}=\langle x,x\rangle=\|x\|^2$. So the norm is the same, and $H$ is complete.
(2) $\langle x,iy\rangle=-i\langle x,y\rangle$ and $\langle ix,y\rangle=i\langle x,y\rangle$ have the real
parts $\operatorname{Im}\langle x,y\rangle$ and $-\operatorname{Im}\langle x,y\rangle$. Moreover
$\operatorname{Im}\langle y,x\rangle=-\operatorname{Im}\langle x,y\rangle$, and
$\operatorname{Im}\langle x,-ix\rangle=\operatorname{Im}(i\|x\|^2)=\|x\|^2$. (3) Clearly
$X^\perp\subseteq X^{\perp_{\mathbb{R}}}$. If $X$ is a complex subspace,
$x\in X^{\perp_{\mathbb{R}}}$, and $y\in X$, then $\operatorname{Re}\langle x,y\rangle=0$ and
$\operatorname{Im}\langle x,y\rangle=\langle x,iy\rangle_{\mathbb{R}}=0$, since $iy\in X$.
:::

:::{prf:definition} Symplectic complement
:label: def-symplectic-complement

The *symplectic complement* of a set $X\subseteq H$ is
$$
X'=\{x\in H:\operatorname{Im}\langle x,y\rangle=0\text{ for every }y\in X\}.
$$
:::

:::{prf:proposition} Rules for the symplectic complement
:label: prop-symplectic-complement

Let $X,Y\subseteq H$, and let $K$ and $L$ be closed real subspaces of $H$.

1. $X'$ is a closed real subspace of $H$, $X'=(iX)^{\perp_{\mathbb{R}}}=i(X^{\perp_{\mathbb{R}}})$,
   and $(iX)'=i(X')=X^{\perp_{\mathbb{R}}}$.
1. If $X\subseteq Y$, then $Y'\subseteq X'$.
1. $X''$ is the closure of the real linear span of $X$. In particular $K''=K$.
1. $(K+L)'=K'\cap L'$ and $(K\cap L)'=\overline{K'+L'}$.
1. $iK$ is a closed real subspace, $i(iK)=K$, $i(K\cap L)=iK\cap iL$, and
   $i\,\overline{K+L}=\overline{iK+iL}$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-underlying-real-hilbert-space`(2),
$\operatorname{Im}\langle x,y\rangle=\langle x,iy\rangle_{\mathbb{R}}
=\langle-ix,y\rangle_{\mathbb{R}}$. The first form gives $X'=(iX)^{\perp_{\mathbb{R}}}$, a closed real
subspace ({prf:ref}`prop-orthogonality`); the second says that $x\in X'$ if and only if
$-ix\in X^{\perp_{\mathbb{R}}}$, that is, $x\in i(X^{\perp_{\mathbb{R}}})$. Hence
$(iX)'=(-X)^{\perp_{\mathbb{R}}}=X^{\perp_{\mathbb{R}}}$, and
$i(X')=-X^{\perp_{\mathbb{R}}}=X^{\perp_{\mathbb{R}}}$. (2) is clear. (3) By (1), applied to
$X^{\perp_{\mathbb{R}}}$ and to $X$,
$X''=(i(X^{\perp_{\mathbb{R}}}))'=(X^{\perp_{\mathbb{R}}})^{\perp_{\mathbb{R}}}$, which is the closure of
the real linear span of $X$ ({prf:ref}`prop-orthogonal-complement`(4), in the real Hilbert space
$H$). (4) As $0\in K\cap L$, a vector is in $(K+L)'$ if and only if it is in $K'$ and in $L'$. Applying
this to $K'$ and $L'$ one gets $(K'+L')'=K''\cap L''=K\cap L$ by (3), and
$(K\cap L)'=(K'+L')''=\overline{K'+L'}$ by (3). (5) Multiplication by $i$ is a real linear isometry of
$H$ onto itself, so it is a homeomorphism that respects sums and intersections of real subspaces, and
$i(iK)=-K=K$.
:::

:::{prf:definition} Cyclic, separating, and standard subspaces
:label: def-standard-subspace

A closed real subspace $K$ of $H$ is

1. *cyclic* if $K+iK$ is dense in $H$;
1. *separating* if $K\cap iK=\{0\}$;
1. a *standard subspace* of $H$ if it is cyclic and separating.
:::

:::{prf:proposition} Symplectic complements of standard subspaces
:label: prop-standard-symplectic-complement

Let $K$ be a closed real subspace of $H$.

1. $(K+iK)^\perp=K'\cap iK'$ and $(K'+iK')^\perp=K\cap iK$.
1. $K$ is cyclic if and only if $K'$ is separating, and $K$ is separating if and only if $K'$ is
   cyclic. So $K$ is standard if and only if $K'$ is standard. Moreover $K$ is cyclic, or separating, if
   and only if $iK$ is so.
1. $K\subseteq K'$ if and only if $\langle x,y\rangle\in\mathbb{R}$ for all $x,y\in K$. In this case
   $K$ is separating, and $K=K'$ if and only if $K$ is cyclic; then $K+iK=H$.
:::

:::{prf:proof}
(1) $K+iK$ is a complex subspace, so by {prf:ref}`prop-underlying-real-hilbert-space`(3)
and {prf:ref}`prop-symplectic-complement`(1) its orthogonal complement is
$K^{\perp_{\mathbb{R}}}\cap(iK)^{\perp_{\mathbb{R}}}=iK'\cap K'$. The second formula is the first one for
$K'$, as $K''=K$. (2) A subspace of $H$ is dense if and only if its orthogonal complement is $\{0\}$
({prf:ref}`prop-orthogonal-complement`(4)), so (1) gives the first two equivalences, and with
them the third. The last statement follows from $i(iK)=K$.

(3) The first statement is the definition of $K'$. Let $K\subseteq K'$. If $x,y\in K$ and $x=iy$, then
$\langle x,y\rangle=i\|y\|^2$ is real, so $y=0$; thus $K$ is separating. If $K=K'$, then
$(K+iK)^\perp=K\cap iK=\{0\}$ by (1), and $K$ is cyclic. Conversely let $K$ be cyclic. For $x,y\in K$,
$\langle x,iy\rangle_{\mathbb{R}}=\operatorname{Im}\langle x,y\rangle=0$, so
$\|x+iy\|^2=\|x\|^2+\|y\|^2$. So if a sequence $(x_n+iy_n)$ with $x_n,y_n\in K$ converges, then $(x_n)$
and $(y_n)$ are Cauchy sequences, whose limits lie in $K$; hence $K+iK$ is closed, and $K+iK=H$. Let
$z\in K'$ and write $z=x+iy$ with $x,y\in K$. Then $iy=z-x\in K'=(iK)^{\perp_{\mathbb{R}}}$, so
$\|iy\|^2=\langle iy,iy\rangle_{\mathbb{R}}=0$ and $z=x\in K$.
:::

:::{prf:example} Standard subspaces
:label: ex-standard-subspaces

1. $\mathbb{R}^n$ is a standard subspace of $\mathbb{C}^n$ and $(\mathbb{R}^n)'=\mathbb{R}^n$. More
   generally, for a measure $\mu$ the set $K$ of the classes of real-valued functions in the complex
   Hilbert space $L^2(\mu)$ is a standard subspace with $K'=K$ and $K+iK=L^2(\mu)$.
1. For $\lambda>0$ let $K_\lambda=\{(z,\lambda\bar z):z\in\mathbb{C}\}\subseteq\mathbb{C}^2$. Then
   $K_\lambda$ is a standard subspace of $\mathbb{C}^2$, and $(K_\lambda)'=K_{1/\lambda}$. So
   $(K_\lambda)'=K_\lambda$ only for $\lambda=1$.
1. A complex subspace $K\neq\{0\}$ of $H$ is not separating, and it is cyclic if and only if it is
   dense.
:::

:::{prf:proof}
(1) $K$ is a closed real subspace, because a limit in $L^2(\mu)$ of real-valued functions is real-valued
almost everywhere. The inner product of two real-valued functions is real, and every $f\in L^2(\mu)$ is
$\operatorname{Re}f+i\operatorname{Im}f$. So $K$ is cyclic and
{prf:ref}`prop-standard-symplectic-complement`(3) applies. For the counting measure on
$\{1,\dots,n\}$ this is $\mathbb{R}^n\subseteq\mathbb{C}^n$. (2) $K_\lambda$ is a real subspace of
dimension $2$, and $iK_\lambda=\{(w,-\lambda\bar w):w\in\mathbb{C}\}$ (put $w=iz$). So
$K_\lambda\cap iK_\lambda=\{0\}$, and $K_\lambda+iK_\lambda$ has real dimension $4$ and is $\mathbb{C}^2$.
A vector $(a,b)$ is in $(K_\lambda)'$ if and only if for every $z\in\mathbb{C}$ the number
$a\bar z+b\lambda z$ is real; as $\operatorname{Im}(a\bar z)=-\operatorname{Im}(\bar az)$, this means
$\operatorname{Im}((\lambda b-\bar a)z)=0$ for every $z$, that is, $b=\lambda^{-1}\bar a$. (3) Here
$iK=K$.
:::

:::{prf:definition} Tomita operator
:label: def-tomita-operator

An *antilinear operator* on $H$ is a partially defined operator $S$ on the real vector space $H$
whose domain $D(S)$ is a complex subspace of $H$ and that satisfies $S(cx)=\bar cSx$ for all
$x\in D(S)$ and $c\in\mathbb{C}$. It is an *involution* if $Sx\in D(S)$ and $S(Sx)=x$ for every
$x\in D(S)$. The *Tomita operator* of a standard subspace $K$ of $H$ is the antilinear operator
$S_K$ on $H$ with domain $D(S_K)=K+iK$ and
$$
S_K(x+iy)=x-iy\quad\text{for }x,y\in K.
$$
It is well defined, since $x+iy=\tilde x+i\tilde y$ with $x,y,\tilde x,\tilde y\in K$ implies that
$x-\tilde x=i(\tilde y-y)$ lies in $K\cap iK=\{0\}$.
:::

:::{prf:theorem} Standard subspaces and antilinear involutions
:label: thm-tomita-operator

1. For a standard subspace $K$ of $H$ the operator $S_K$ is a closed, densely defined, antilinear
   involution, and $K=\{x\in D(S_K):S_Kx=x\}$.
1. If $S$ is a closed, densely defined, antilinear involution on $H$, then
   $\{x\in D(S):Sx=x\}$ is a standard subspace of $H$, and $S$ is its Tomita operator. So $K\mapsto S_K$
   is a bijection of the set of standard subspaces of $H$ onto the set of closed, densely defined,
   antilinear involutions on $H$.
1. For standard subspaces $K$ and $L$ of $H$, $K\subseteq L$ if and only if $S_K\subseteq S_L$.
:::

:::{prf:proof}
(1) $D(S_K)=K+iK$ is a dense complex subspace. The operator $S_K$ is additive, commutes with real
scalars, and satisfies $S_K(i(x+iy))=S_K(-y+ix)=-y-ix=-iS_K(x+iy)$ for $x,y\in K$; so it is antilinear,
and it is an involution. As $K\cap iK=\{0\}$, $S_K(x+iy)=x+iy$ only for $y=0$. To see that $S_K$ is
closed, let $u_n\in D(S_K)$ with $u_n\to u$ and $S_Ku_n\to v$. Write $u_n=x_n+iy_n$ with $x_n,y_n\in K$.
Then
$$
x_n=\tfrac12(u_n+S_Ku_n)\to x=\tfrac12(u+v),\qquad y_n=\tfrac1{2i}(u_n-S_Ku_n)\to y=\tfrac1{2i}(u-v),
$$
and $x,y\in K$ because $K$ is closed. So $u=x+iy\in D(S_K)$ and $S_Ku=x-iy=v$.

(2) Let $K=\{x\in D(S):Sx=x\}$, a real subspace. If $x_n\in K$ and $x_n\to x$, then $Sx_n=x_n\to x$, so
$x\in D(S)$ and $Sx=x$, because $S$ is closed; thus $K$ is closed. If $x\in K$ and $x=iy$ with $y\in K$,
then $x=Sx=S(iy)=-iy=-x$, so $x=0$, and $K$ is separating. For $u\in D(S)$ the vectors
$x=\frac12(u+Su)$ and $y=\frac1{2i}(u-Su)$ lie in $D(S)$, and $Sx=x$ and
$Sy=-\frac1{2i}(Su-u)=y$. Hence $u=x+iy\in K+iK$ and $Su=x-iy$. So $D(S)=K+iK$, which is dense, $K$ is
standard, and $S=S_K$. With (1) this shows that $K\mapsto S_K$ is a bijection. (3) If $K\subseteq L$,
then $S_K\subseteq S_L$ by the definition; the converse follows from (1).
:::

:::{prf:theorem} The adjoint of a Tomita operator
:label: thm-tomita-adjoint

Let $K$ be a standard subspace of $H$, and let $y,z\in H$. Then
$$
\langle S_Kx,y\rangle=\langle z,x\rangle\quad\text{for every }x\in D(S_K)
$$
if and only if $y\in D(S_{K'})$ and $z=S_{K'}y$. In particular $S_{K'}$ is the adjoint of $S_K$ as a
densely defined operator on the real Hilbert space $H$.
:::

:::{prf:proof}
The displayed condition implies that $\langle S_Kx,y\rangle_{\mathbb{R}}=\langle x,z\rangle_{\mathbb{R}}$
for every $x\in D(S_K)$. Conversely this implies the displayed condition: replacing $x$ by $ix$, one
gets $\operatorname{Re}(-i\langle S_Kx,y\rangle)=\operatorname{Re}(i\langle x,z\rangle)$, that is,
$\operatorname{Im}\langle S_Kx,y\rangle=-\operatorname{Im}\langle x,z\rangle
=\operatorname{Im}\langle z,x\rangle$. So the pairs $(y,z)$ with the displayed condition form the
graph of the adjoint of $S_K$ in the real Hilbert space $H$. As $S_Kx=x$ and $S_K(ix)=-ix$ for
$x\in K$, and $D(S_K)=K+iK$, the condition on $(y,z)$ is that
$$
\langle x,y-z\rangle_{\mathbb{R}}=0\quad\text{and}\quad\langle ix,y+z\rangle_{\mathbb{R}}=0
\quad\text{for every }x\in K,
$$
that is, $y-z\in K^{\perp_{\mathbb{R}}}=iK'$ and $y+z\in(iK)^{\perp_{\mathbb{R}}}=K'$
({prf:ref}`prop-symplectic-complement`(1)). Put $u=\frac12(y+z)$ and $v=\frac1{2i}(y-z)$, so that
$y=u+iv$ and $z=u-iv$. The condition says that $u,v\in K'$, and hence, $K'$ being standard
({prf:ref}`prop-standard-symplectic-complement`(2)), that $y\in D(S_{K'})$ and $z=S_{K'}y$.
:::

:::{prf:example} Tomita operators on $\mathbb{C}^n$
:label: ex-tomita-operators

The Tomita operator of the standard subspace $\mathbb{R}^n$ of $\mathbb{C}^n$ is the complex
conjugation $(z_1,\dots,z_n)\mapsto(\bar z_1,\dots,\bar z_n)$. For $\lambda>0$, the Tomita operator of
the subspace $K_\lambda=\{(z,\lambda\bar z):z\in\mathbb{C}\}$ of $\mathbb{C}^2$ is
$S(a,b)=(\lambda^{-1}\bar b,\lambda\bar a)$. Its adjoint, the Tomita operator of
$(K_\lambda)'=K_{1/\lambda}$, is $(a,b)\mapsto(\lambda\bar b,\lambda^{-1}\bar a)$.
:::

:::{prf:proof}
The map $S(a,b)=(\lambda^{-1}\bar b,\lambda\bar a)$ is antilinear, is defined on
$\mathbb{C}^2=K_\lambda+iK_\lambda$, and fixes the vectors $(z,\lambda\bar z)$, so it agrees with the
Tomita operator. The same argument applies to complex conjugation, and the rest is
{prf:ref}`thm-tomita-adjoint`.
:::

:::{prf:definition} Cyclic and separating vectors
:label: def-cyclic-separating-vector

Let $M\subseteq B(H)$ be a von Neumann algebra. A vector $\Omega\in H$ is *cyclic* for $M$ if
$M\Omega=\{a\Omega:a\in M\}$ is dense in $H$, and *separating* for $M$ if $a\in M$ and
$a\Omega=0$ imply $a=0$.
:::

:::{prf:theorem} Standard subspaces given by von Neumann algebras
:label: thm-standard-subspace-von-neumann

Let $M\subseteq B(H)$ be a von Neumann algebra with commutant $M'$, $M_{\mathrm{sa}}$ the set of its
self-adjoint elements, and $\Omega\in H$. Let $K_M$ be the closure of the real subspace
$\{a\Omega:a\in M_{\mathrm{sa}}\}$ of $H$, and define $K_{M'}$ in the same way.

1. $K_M$ is cyclic if and only if $\Omega$ is cyclic for $M$.
1. $K_{M'}\subseteq(K_M)'$.
1. $\Omega$ is separating for $M$ if and only if it is cyclic for $M'$, and then $K_M$ is
   separating.
1. If $\Omega$ is cyclic and separating for $M$, then $K_M$ is a standard subspace of $H$. Its Tomita
   operator is the closure of the operator with domain $M\Omega$ that maps $a\Omega$ to $a^*\Omega$ for
   $a\in M$.
:::

:::{prf:proof}
(1) Every $a\in M$ is $a=b+ic$ with $b=\frac12(a+a^*)$ and $c=\frac1{2i}(a-a^*)$ in $M_{\mathrm{sa}}$. So
$M\Omega\subseteq K_M+iK_M\subseteq\overline{M\Omega}$. (2) For $a\in M_{\mathrm{sa}}$ and
$b\in M'_{\mathrm{sa}}$,
$\langle b\Omega,a\Omega\rangle=\langle ab\Omega,\Omega\rangle=\langle ba\Omega,\Omega\rangle
=\langle a\Omega,b\Omega\rangle$ is its own complex conjugate, so it is real. By continuity
$\operatorname{Im}\langle x,y\rangle=0$ for $x\in K_{M'}$ and $y\in K_M$.

(3) Let $\Omega$ be cyclic for $M'$ and $a\in M$ with $a\Omega=0$. Then $ab\Omega=ba\Omega=0$ for every
$b\in M'$, so $a=0$. Conversely let $\Omega$ be separating for $M$, and let $P$ be the orthogonal
projection onto $\overline{M'\Omega}$. This subspace is invariant under every $b\in M'$ and under $b^*$,
so its orthogonal complement is so as well ({prf:ref}`prop-invariant-subspaces`), and $P$ commutes
with $b$. Thus $P\in M''=M$ ({prf:ref}`thm-double-commutant`). As $I\in M'$, $\Omega=P\Omega$, so
$(I-P)\Omega=0$ and $P=I$; that is, $M'\Omega$ is dense. In this case $K_{M'}$ is cyclic by (1), applied to
$M'$, so $(K_M)'\supseteq K_{M'}$ is cyclic, and $K_M$ is separating
({prf:ref}`prop-standard-symplectic-complement`(2)).

(4) By (1) and (3), $K_M$ is standard. The operator $S_0(a\Omega)=a^*\Omega$, for $a\in M$, is well defined,
since $a\Omega=\tilde a\Omega$ implies $a=\tilde a$. With $a=b+ic$ as in (1),
$S_0(a\Omega)=b\Omega-ic\Omega=S_{K_M}(a\Omega)$. So $S_0\subseteq S_{K_M}$, and as $S_{K_M}$ is closed
({prf:ref}`thm-tomita-operator`(1)), $S_0$ is closable and $\overline{S_0}\subseteq S_{K_M}$
({prf:ref}`prop-operator-closure`). Let $x,y\in K_M$. There are $b_n,c_n\in M_{\mathrm{sa}}$ with
$b_n\Omega\to x$ and $c_n\Omega\to y$. Then $a_n=b_n+ic_n\in M$, $a_n\Omega\to x+iy$, and
$S_0(a_n\Omega)=b_n\Omega-ic_n\Omega\to x-iy$. So $x+iy$ is in the domain of $\overline{S_0}$, and
$\overline{S_0}=S_{K_M}$.
:::

% history

For a von Neumann algebra $M$ with a cyclic and separating vector $\Omega$, the closure of the operator
$a\Omega\mapsto a^*\Omega$ of {prf:ref}`thm-standard-subspace-von-neumann` is the operator from which
modular theory starts (III.4.1.2 of {cite}`Blackadar2006`). This theory of Tomita is the subject of the lecture
notes of Takesaki of 1970 {cite:p}`Takesaki1970`. In 1977 Rieffel and van Daele gave a proof of the main theorem of that theory with
bounded operators only, which starts from the real subspace of the vectors $a\Omega$ with $a$
self-adjoint {cite:p}`RieffelvanDaele1977`. They associate the modular operators with an arbitrary closed
real subspace $K$ of a complex Hilbert space such that $K\cap iK=\{0\}$ and $K+iK$ is dense
(Section 3 of {cite}`RieffelvanDaele1977`), whether or not it comes from a von Neumann algebra, and they relate
the subject to the work of Dixmier and of Halmos on pairs of subspaces of a Hilbert space.

The text follows the lecture notes of Longo on conformal nets (Chapter 2 of {cite}`Longo2008`), where these
subspaces are called standard. Longo proves that the adjoint of the Tomita operator is that of the
symplectic complement by means of the correspondence of {prf:ref}`thm-tomita-operator`; the proof of
{prf:ref}`thm-tomita-adjoint` computes the adjoint directly. For a cyclic and separating vector the
inclusion $K_{M'}\subseteq(K_M)'$ is an equality, by the modular theory
(Section 2.5 of {cite}`Longo2008`), which is not treated on this page.

% formalisation-note

The symplectic complement, the definition of a standard subspace, and the equality $K''=K$ are formalised
in Mathlib, in the file `Mathlib/Analysis/InnerProductSpace/StandardSubspace.lean` (by Yoh Tanimoto).
There a standard subspace is a structure, a closed real subspace with proofs that it is cyclic and
separating, and the space is an inner product space that need not be complete, except for the statements
on the double complement. Cyclic and separating vectors, and the first assertion of
{prf:ref}`thm-standard-subspace-von-neumann`(3), are formalised in Tau Ceti by the Tau Ceti contributors,
in `TauCeti/Analysis/VonNeumannAlgebra/Cyclic.lean`. The Tomita operator of a standard subspace was not
found in Mathlib or in Tau Ceti.
