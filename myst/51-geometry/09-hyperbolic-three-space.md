---
description: "Hyperbolic three-space as a set of quaternions: the action of SL(2,C) by isometries, the group of all isometries, discrete subgroups, and matrices with a fixed point."
---

(sec-hyperbolic-three-space)=
# Hyperbolic three-space and complex matrices

The complex $2\times2$ matrices of determinant $1$ act on hyperbolic space of dimension $3$, as the real ones act on the hyperbolic
plane. If the point $(z,t)$, with $z\in\mathbb{C}$ and $t>0$, is written as the quaternion $z+tj$, the action is given by the
formula $p\mapsto(ap+b)(cp+d)^{-1}$ ({prf:ref}`def-sl2c-action`).

For example, the matrix
$$
A_\lambda=\begin{pmatrix}\lambda&0\\0&\lambda^{-1}\end{pmatrix}\qquad(\lambda\in\mathbb{C},\ \lambda\ne0)
$$
maps $(z,t)$ to $(\lambda^2z,|\lambda|^2t)$. For $|\lambda|=1$ it is a rotation about the vertical half-line over $0$, and for real
$\lambda$ it is a dilation.

This page contains:

- {prf:ref}`def-sl2c-action`: the action of $\operatorname{SL}_2(\mathbb{C})$ on hyperbolic three-space;
- {prf:ref}`prop-sl2c-action`: the formula with quaternions, transitivity, and the kernel $\{1,-1\}$;
- {prf:ref}`prop-sl2c-stabiliser`: the stabiliser of $j$ is $\operatorname{SU}(2)$;
- {prf:ref}`thm-sl2c-isometries`: the action is by isometries;
- {prf:ref}`thm-isometries-hyperbolic-three-space`: all isometries of hyperbolic three-space;
- {prf:ref}`prop-sl2c-displacement`: the distance from $j$ to its image;
- {prf:ref}`thm-sl2c-proper-action`: the action is proper, and discrete subgroups act properly discontinuously;
- {prf:ref}`thm-sl2c-fixed-points`: matrices with a fixed point, and matrices of finite order;
- {prf:ref}`prop-hyperbolic-plane-in-three-space`: the hyperbolic plane in hyperbolic three-space.

Throughout, $\mathbb{R}^2$ is identified with $\mathbb{C}$, so hyperbolic three-space ({prf:ref}`def-hyperbolic-space`) is the set
$$
\mathbb{H}^3=\{(z,t):z\in\mathbb{C},\ t>0\}
$$
with the hyperbolic distance $d$. The real quaternions ({prf:ref}`ex-quaternions`) are the sums $z+wj$ with
$z,w\in\mathbb{C}$, where $j^2=-1$ and $jz=\bar zj$. The conjugate of $q=z+wj$ is $\bar q=\bar z-wj$, and
$|q|=\sqrt{q\bar q}=\sqrt{|z|^2+|w|^2}$ is a multiplicative norm. The point $(z,t)$ of $\mathbb{H}^3$ is identified with the quaternion $z+tj$, so $j$ is the
point $(0,1)$, and the Euclidean distance of two points $p$ and $q$ is $|p-q|$. The letter $\mathbb{H}$ denotes the upper half-plane. The group
$\operatorname{SL}_2(\mathbb{C})$ consists of the complex $2\times2$ matrices of determinant $1$, and $\operatorname{SU}(2)$ is the subgroup of the
unitary ones, that is, of the matrices
$$
A=\begin{pmatrix}a&b\\-\bar b&\bar a\end{pmatrix}\qquad\text{with }|a|^2+|b|^2=1 .
$$

## The action

:::{prf:definition} Action of complex matrices on hyperbolic three-space
:label: def-sl2c-action

Let
$$
A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\operatorname{SL}_2(\mathbb{C}).
$$
For $p=(z,t)\in\mathbb{H}^3$ let $N_A(p)=|cz+d|^2+|c|^2t^2$, and let
$$
Ap=\left(\frac{(az+b)\overline{(cz+d)}+a\bar ct^2}{N_A(p)},\ \frac t{N_A(p)}\right).
$$
Here $N_A(p)>0$, because $c$ and $d$ are not both $0$. So $Ap\in\mathbb{H}^3$.
:::

:::{prf:proposition} The formula with quaternions
:label: prop-sl2c-action

Let $A$ and $B$ be in $\operatorname{SL}_2(\mathbb{C})$, let $a$, $b$, $c$, and $d$ be the entries of $A$ as in
{prf:ref}`def-sl2c-action`, and let $p\in\mathbb{H}^3$.

1. In the quaternions, $|cp+d|^2=N_A(p)$ and
   $$
   Ap=(ap+b)(cp+d)^{-1}.
   $$
1. We have $(AB)p=A(Bp)$, and the identity matrix fixes $p$. So $\operatorname{SL}_2(\mathbb{C})$ acts on $\mathbb{H}^3$.
1. For any two points $p$ and $q$ of $\mathbb{H}^3$ there is $C\in\operatorname{SL}_2(\mathbb{C})$ with $Cp=q$.
1. We have $Ap=p$ for all $p\in\mathbb{H}^3$ if and only if $A=1$ or $A=-1$. So the group
   $\operatorname{PSL}_2(\mathbb{C})=\operatorname{SL}_2(\mathbb{C})/\{1,-1\}$ acts faithfully on $\mathbb{H}^3$.
:::

:::{prf:proof}
(1) Let $p=z+tj$. Then $cp+d=(cz+d)+ctj$ has the norm $\sqrt{N_A(p)}$, and its conjugate is $\overline{(cz+d)}-ctj$. We use
$jw=\bar wj$ and $j^2=-1$ and obtain
$$
\begin{aligned}
(ap+b)\,\overline{(cp+d)}&=\bigl((az+b)+atj\bigr)\bigl(\overline{(cz+d)}-ctj\bigr)\\
&=(az+b)\overline{(cz+d)}+a\bar ct^2+\bigl(at(cz+d)-(az+b)ct\bigr)j .
\end{aligned}
$$
The coefficient of $j$ is $(ad-bc)t=t$. Division by $N_A(p)$ gives the claim.

(2) Let $\lambda=cp+d$, with the entries of $A$, and let $p'=Ap$, so that $ap+b=p'\lambda$ and $cp+d=\lambda$. Let $a'$, $b'$, $c'$, and $d'$ be the entries
of $B$. The entries of $BA$ are $a'a+b'c$, $a'b+b'd$, $c'a+d'c$, and $c'b+d'd$, and
$$
(a'a+b'c)p+(a'b+b'd)=a'(ap+b)+b'(cp+d)=(a'p'+b')\lambda .
$$
In the same way $(c'a+d'c)p+(c'b+d'd)=(c'p'+d')\lambda$. By (1), $(BA)p=(a'p'+b')\lambda\lambda^{-1}(c'p'+d')^{-1}=B(Ap)$. The identity matrix fixes $p$ by definition.

(3) For $q=(z,t)$ the matrix
$$
C_q=\begin{pmatrix}\sqrt t&z/\sqrt t\\0&1/\sqrt t\end{pmatrix}
$$
satisfies $C_qj=(\sqrt t\,j+z/\sqrt t)\sqrt t=z+tj=q$. So $C_qC_p^{-1}$ takes $p$ to $q$.

(4) Clearly $1$ and $-1$ fix every point. Let $A$ fix every point. For $s>0$ the equation $A(sj)=sj$ says
$$
asj+b=sj(csj+d)=-\bar cs^2+s\bar dj ,
$$
so $a=\bar d$ and $b=-s^2\bar c$. For $s=1$ and $s=2$ this gives $b=c=0$. From $A(1+j)=1+j$ we get
$a(1+j)=(1+j)\bar a=\bar a+aj$, so $a$ is real. As $ad=a\bar a=1$, we have $a=d=1$ or $a=d=-1$.
:::

:::{prf:proposition} The stabiliser of a point
:label: prop-sl2c-stabiliser

A matrix $A\in\operatorname{SL}_2(\mathbb{C})$ satisfies $Aj=j$ if and only if $A\in\operatorname{SU}(2)$. The stabiliser of any point of $\mathbb{H}^3$ is
conjugate to $\operatorname{SU}(2)$ in $\operatorname{SL}_2(\mathbb{C})$.
:::

:::{prf:proof}
By {prf:ref}`prop-sl2c-action`, $Aj=j$ means $aj+b=j(cj+d)=-\bar c+\bar dj$, that is, $d=\bar a$ and $c=-\bar b$. For a matrix of determinant $1$ this says that
$A\in\operatorname{SU}(2)$. If $p=Cj$, then $A$ fixes $p$ if and only if $C^{-1}AC$ fixes $j$; and every point has the form $Cj$.
:::

:::{prf:theorem} Complex matrices act by isometries
:label: thm-sl2c-isometries

Let $A\in\operatorname{SL}_2(\mathbb{C})$. Then $d(Ap,Aq)=d(p,q)$ for all $p,q\in\mathbb{H}^3$.
:::

:::{prf:proof}
Let $\lambda=cp+d$ and $\mu=cq+d$. We show
$$
|Ap-Aq|=\frac{|p-q|}{|\lambda||\mu|} .
$$
If $c=0$, then $\lambda=\mu=d=a^{-1}$ and $Ap-Aq=a(p-q)d^{-1}$, so the equation holds. If $c\ne0$, then $b=ac^{-1}d-c^{-1}$, since $ad-bc=1$. So
$ap+b=ac^{-1}\lambda-c^{-1}$ and $Ap=ac^{-1}-c^{-1}\lambda^{-1}$. Therefore
$$
Ap-Aq=c^{-1}(\mu^{-1}-\lambda^{-1})=c^{-1}\mu^{-1}(\lambda-\mu)\lambda^{-1}=c^{-1}\mu^{-1}c(p-q)\lambda^{-1},
$$
which gives the equation. Let $s$ and $t$ be the heights of $p$ and $q$. The heights of $Ap$ and $Aq$ are $s|\lambda|^{-2}$ and $t|\mu|^{-2}$
({prf:ref}`prop-sl2c-action`). So $|Ap-Aq|$ divided by the square root of the product of the heights of $Ap$ and $Aq$ is $|p-q|/\sqrt{st}$, and
the claim follows from the definition of $d$.
:::

:::{prf:theorem} Isometries of hyperbolic three-space
:label: thm-isometries-hyperbolic-three-space

Let $\kappa(z,t)=(\bar z,t)$ for $(z,t)\in\mathbb{H}^3$. For every map $\varphi\colon\mathbb{H}^3\to\mathbb{H}^3$ that preserves the hyperbolic distance there is a
matrix $A\in\operatorname{SL}_2(\mathbb{C})$, unique up to sign, such that exactly one of the following holds:
$$
\varphi(p)=Ap\ \text{ for all }p\in\mathbb{H}^3,\qquad\varphi(p)=A\kappa(p)\ \text{ for all }p\in\mathbb{H}^3 .
$$
Moreover $\kappa(Ap)=\bar A\kappa(p)$, where $\bar A$ is the matrix of the conjugates of the entries of $A$. So $\operatorname{PSL}_2(\mathbb{C})$ is a normal subgroup of index $2$ of the group
of isometries of $\mathbb{H}^3$, and this group is the semidirect product of $\operatorname{PSL}_2(\mathbb{C})$ and $\{1,\kappa\}$, where $\kappa$ acts by conjugation of
the entries.
:::

:::{prf:proof}
The formula $\kappa(Ap)=\bar A\kappa(p)$ follows from {prf:ref}`def-sl2c-action`. Let $G$ be the set of the maps $p\mapsto Ap$ and $p\mapsto A\kappa(p)$ with
$A\in\operatorname{SL}_2(\mathbb{C})$. By this formula and $\kappa\circ\kappa=1$ it is closed under composition. By {prf:ref}`thm-hyperbolic-space-isometries` every map $\varphi$ that preserves the
distance is a composition of similarities and inversions $\sigma_{a,1}$, and these are compositions of similarities and $\sigma_{0,1}$. So it suffices to show that $G$ contains the
similarities and $\sigma_{0,1}$.

An orthogonal map of $\mathbb{C}=\mathbb{R}^2$ has the form $z\mapsto v^2z$ or $z\mapsto v^2\bar z$ with $v\in\mathbb{C}$ and $|v|=1$. For $c>0$ and $b\in\mathbb{C}$ let
$\alpha=\sqrt cv$. The matrix
$$
M=\begin{pmatrix}\alpha&\alpha^{-1}b\\0&\alpha^{-1}\end{pmatrix}
$$
maps $(z,t)$ to $(\alpha^2z+b,|\alpha|^2t)=(cv^2z+b,ct)$. So every similarity, composed with $\kappa$ if necessary, is given by a matrix. The inversion is
$\sigma_{0,1}(z,t)=(z,t)/(|z|^2+t^2)$. The matrices
$$
S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad D=\begin{pmatrix}i&0\\0&-i\end{pmatrix}
$$
satisfy $S(z,t)=(-\bar z,t)/(|z|^2+t^2)$ and $D(z,t)=(-z,t)$, so $\sigma_{0,1}(p)=SD\kappa(p)$.

It remains to show uniqueness. If $A$ and $B$ give the same map in one of the two forms, then $B^{-1}A$ fixes every point, and $B=\pm A$ by
{prf:ref}`prop-sl2c-action`. If $A\kappa(p)=Bp$ for all $p$, then $C=B^{-1}A$ satisfies $C\kappa(p)=p$ for all $p$. In particular $C$ fixes $sj$ for all
$s>0$, so by the proof of {prf:ref}`prop-sl2c-action` it is a diagonal matrix with entries $a$ and $\bar a$, and $|a|=1$. Then $C\kappa(z,t)=(a^2\bar z,t)$, and
$a^2\bar z=z$ for all $z\in\mathbb{C}$, which is impossible, as $z=1$ and $z=i$ show. The last claims follow.
:::

## Proper action and fixed points

:::{prf:proposition} Displacement of $j$
:label: prop-sl2c-displacement

Let $A\in\operatorname{SL}_2(\mathbb{C})$ have the entries $a$, $b$, $c$, and $d$. The hyperbolic distance from $j$ to $Aj$ is given by
$$
\cosh d(j,Aj)=\tfrac12\bigl(|a|^2+|b|^2+|c|^2+|d|^2\bigr) .
$$
:::

:::{prf:proof}
Let $M=|a|^2+|b|^2$ and $N=|c|^2+|d|^2$. By {prf:ref}`prop-sl2c-action`, $Aj=(aj+b)(cj+d)^{-1}$ has height $1/N$ and $|Aj|^2=M/N$. For a point $p$ of height $t$,
{prf:ref}`prop-hyperbolic-space-formulas` gives $\cosh d(j,p)=(|p|^2+1)/(2t)$. For $p=Aj$ this is $\frac N2(\frac MN+1)=\frac12(M+N)$.
:::

:::{prf:theorem} Proper action
:label: thm-sl2c-proper-action

1. For all compact sets $K,L\subseteq\mathbb{H}^3$ the set $\{A\in\operatorname{SL}_2(\mathbb{C}):AK\cap L\ne\varnothing\}$ is compact. The action of
   $\operatorname{SL}_2(\mathbb{C})$ on $\mathbb{H}^3$ is proper.
1. A subgroup $\Gamma$ of $\operatorname{SL}_2(\mathbb{C})$ is discrete if and only if it acts properly discontinuously on $\mathbb{H}^3$.
:::

:::{prf:proof}
(1) By {prf:ref}`def-sl2c-action` the action $\operatorname{SL}_2(\mathbb{C})\times\mathbb{H}^3\to\mathbb{H}^3$ is continuous. Let $S$ be the set in (1), and let $r$
be such that $d(j,p)\le r$ for all $p\in K\cup L$. If $A\in S$, there is $p\in K$ with $Ap\in L$, and
$$
d(j,Aj)\le d(j,Ap)+d(Ap,Aj)=d(j,Ap)+d(p,j)\le2r .
$$
By {prf:ref}`prop-sl2c-displacement` the sum of the squares of the absolute values of the entries of $A$ is at most $2\cosh2r$. So $S$ is a bounded set of matrices. It is also
closed: let $A_m\in S$ converge to a matrix $A$. Then $A\in\operatorname{SL}_2(\mathbb{C})$, since the determinant is continuous. Let $p_m\in K$ with $A_mp_m\in L$. After passing to a subsequence, $p_m$
converges to a point $p\in K$, and $A_mp_m$ converges to $Ap$, which lies in $L$. So $A\in S$, and $S$ is compact.

Let $\theta\colon\operatorname{SL}_2(\mathbb{C})\times\mathbb{H}^3\to\mathbb{H}^3\times\mathbb{H}^3$ be the map $(A,p)\mapsto(p,Ap)$. The set
$\theta^{-1}(K\times L)$ is a closed subset of $S\times K$, so it is compact. Every compact subset of $\mathbb{H}^3\times\mathbb{H}^3$ is contained in a set
$K\times L$, so its inverse image is compact. A continuous map from a Hausdorff space to a locally compact space for which the inverse images of compact sets are compact is proper. So the action is
proper.

(2) Let $\Gamma$ be discrete. By (1) and {prf:ref}`prop-discrete-subgroup-translations` the intersection of $\Gamma$ with the compact set in (1) is finite, so $\Gamma$ acts properly
discontinuously. Conversely, let $\Gamma$ act properly discontinuously, and let $K$ be the closed ball with centre $j$ and radius $1$, which is compact
({prf:ref}`cor-hyperbolic-space-topology`). The matrices $A$ with $d(j,Aj)<1$ form a neighbourhood of $1$ in $\operatorname{SL}_2(\mathbb{C})$. Only finitely
many of them are in $\Gamma$, because they satisfy $AK\cap K\ne\varnothing$. So $1$ is an isolated point of $\Gamma$, and $\Gamma$ is discrete.
:::

:::{prf:theorem} Matrices with a fixed point
:label: thm-sl2c-fixed-points

Let $A\in\operatorname{SL}_2(\mathbb{C})$ with $A\ne1$ and $A\ne-1$.

1. There is a point $p\in\mathbb{H}^3$ with $Ap=p$ if and only if the trace of $A$ is a real number between $-2$ and $2$, with both bounds excluded. In this case the fixed points of $A$ form a
   line of $\mathbb{H}^3$.
1. If $A^m$ is $1$ or $-1$ for an integer $m\ge1$, then $A$ has a fixed point in $\mathbb{H}^3$.
:::

:::{prf:proof}
(1) Let $Ap=p$. By {prf:ref}`prop-sl2c-stabiliser` the matrix $A$ is conjugate to a matrix in $\operatorname{SU}(2)$, with diagonal entries $a$ and
$\bar a$ and $|a|\le1$. So its trace is $2\operatorname{Re}a\in[-2,2]$. If it is $2$ or $-2$, then $a=\pm1$, the other entries of the conjugate matrix are $0$, and $A=\pm1$, which is excluded.

Conversely, let the trace be $2\cos\theta$ with $0<\theta<\pi$. The eigenvalues of $A$ are the roots of $X^2-2\cos\theta X+1$, that is, $e^{i\theta}$ and $e^{-i\theta}$. They are distinct, so there is
$C\in\operatorname{SL}_2(\mathbb{C})$ such that $C^{-1}AC$ is the diagonal matrix with entries $e^{i\theta}$ and $e^{-i\theta}$. This matrix maps
$(z,t)$ to $(e^{2i\theta}z,t)$, and $e^{2i\theta}\ne1$. So its fixed points are the points $(0,t)$ with $t>0$, which form a line, and the fixed points of $A$ are the images of these points under
$C$. As $C$ preserves the distance ({prf:ref}`thm-sl2c-isometries`), they form a line too.

(2) The matrix $A$ satisfies $X^m-1=0$ or $X^m+1=0$, an equation with $m$ different roots in $\mathbb{C}$. So $A$ is diagonalisable, and its eigenvalues are roots of unity
$\lambda$ and $\lambda^{-1}=\bar\lambda$. If $\lambda=\pm1$, then $A=\pm1$, which is excluded. So the trace $2\operatorname{Re}\lambda$ is a real number between $-2$ and $2$, with both bounds excluded, and (1)
applies.
:::

:::{prf:proposition} The hyperbolic plane in three-space
:label: prop-hyperbolic-plane-in-three-space

The map $\iota\colon\mathbb{H}\to\mathbb{H}^3$ with $\iota(x+yi)=(x,y)$, that is, $\iota(x+yi)=x+yj$, preserves the hyperbolic distance, and
$\iota(Az)=A\iota(z)$ for all $z\in\mathbb{H}$ and $A\in\operatorname{SL}_2(\mathbb{R})$.
:::

:::{prf:proof}
The map $\iota$ is the map of {prf:ref}`prop-hyperbolic-space-vertical-planes` for $b=0$ and $e=1$, so it preserves the distance. Let $z=x+yi$, and let $a$, $b$, $c$, and $d$ be the entries of $A$. Then
$$
Az=\frac{(az+b)\overline{(cz+d)}}{|cz+d|^2}=\frac{(ax+b)(cx+d)+acy^2+yi}{(cx+d)^2+c^2y^2} ,
$$
and {prf:ref}`def-sl2c-action` gives the same expression for $A\iota(z)$, with $j$ in place of $i$.
:::

% history

Poincaré found the action of $\operatorname{SL}_2(\mathbb{C})$ on the half-space. In a note of 1881 he extends the linear fractional substitutions of a complex variable to the half-space above
the plane, and uses the geometry of the half-space, which is that of Lobachevsky, to study Kleinian groups, the discrete groups of
such substitutions {cite:p}`Poincare1881`. According to Milnor, Poincaré showed in 1883 that the isometries of the space that
preserve the orientation form the group $\operatorname{PSL}_2(\mathbb{C})$ (p. 12 of {cite}`Milnor1982`).
The extension of the action from the
plane to the half-space is called the Poincaré extension (Section 36.2 of {cite}`Voight2021`).

The page follows Voight's book, which writes the points of the half-space as quaternions. The formula for the action, its transitivity, and its kernel are there
(Section 36.2.1, Lemma 36.2.4, and Theorem 36.2.11 of {cite}`Voight2021`), and so are the stabiliser of $j$, the description of the group of isometries, and the classification of the matrices by their fixed points
(Sections 36.2.5 and 36.2.18 and Theorem 36.2.14 of {cite}`Voight2021`). The formula for the displacement of $j$ is there in the discussion of the symmetric space model, where it follows from the formula for the distance
(equation (36.3.15) of {cite}`Voight2021`). That a subgroup is
discrete if and only if it acts properly discontinuously is there for subgroups of $\operatorname{PSL}_2(\mathbb{C})$ (Theorem 36.4.1 of {cite}`Voight2021`). The characterisation of proper maps used in the proof of
{prf:ref}`thm-sl2c-proper-action` is in Bourbaki's book (Chapter I, §10, no. 3, Proposition 7 of {cite}`Bourbaki1989`).

% formalisation-note

The action of $\operatorname{SL}_2(\mathbb{C})$ on the half-space is formalised in Tau Ceti (the Tau Ceti contributors), in the folder
`TauCeti/Geometry/Manifold/Riemannian/Hyperbolic/UpperHalfSpace/Mobius`: the action, the kernel, and the stabiliser in `Basic.lean`, the distance and the
hyperbolic plane in `Distance.lean`, the proper action in `ProperAction.lean`, and the fixed points in `FixedPoint.lean`. That the matrices, together with the
complex conjugation, give all isometries is not among the declarations linked here.
