---
description: "Jørgensen's inequality for Fuchsian groups, a Margulis lemma, short hyperbolic elements, elliptic points, and the compactness of the thick part."
---

(sec-jorgensen-inequality)=
# Jørgensen's inequality and the thick part

Jørgensen's inequality says that two elements of a Fuchsian group cannot both be close to the identity, unless one of them commutes with the other or conjugates it to its inverse. It leads to the Margulis lemma: the elements that move a given point only a little generate a very simple group. If the area of a fundamental domain is finite, the part of the quotient surface where every element moves
the points by a definite amount is compact.

For example, consider the elements $f(z)=z+1$ and $g(z)=-1/z$ of the modular group $\operatorname{PSL}_2(\mathbb{Z})$. They are represented by the matrices $A$ and $B$ with the rows $(1,1)$, $(0,1)$ and $(0,-1)$, $(1,0)$. Here $\operatorname{tr}^2A-4=0$, and the trace of $ABA^{-1}B^{-1}$ is $3$. So the sum in Jørgensen's inequality $|\operatorname{tr}^2A-4|+|\operatorname{tr}(ABA^{-1}B^{-1})-2|\ge1$ is exactly $1$.

This page contains:

- {prf:ref}`thm-jorgensen-inequality`: Jørgensen's inequality;
- {prf:ref}`prop-elliptic-point-distance`: the distance between the points of an orbit with a nontrivial stabiliser;
- {prf:ref}`lem-displacement-traces`: traces and the distance by which a point is moved;
- {prf:ref}`thm-margulis-lemma-fuchsian`: the Margulis lemma for Fuchsian groups;
- {prf:ref}`thm-short-hyperbolic-elements`: the hyperbolic elements of a group of finite coarea move every point by a definite amount;
- {prf:ref}`thm-finitely-many-elliptic-orbits`: a group of finite coarea has finitely many orbits of points with a nontrivial stabiliser;
- {prf:ref}`def-thick-part`: the thick part and the thin part;
- {prf:ref}`thm-thick-part-compact`: the thick part of a quotient of finite area is compact;
- {prf:ref}`ex-modular-group-thick-part`: the modular group.

Throughout, $\Gamma$ is a Fuchsian group, that is, a discrete subgroup of $\operatorname{PSL}_2(\mathbb{R})$ ({prf:ref}`def-fuchsian-group`). It acts on the hyperbolic plane $\mathbb{H}$ with the distance $d$, and on $\partial\mathbb{H}=\mathbb{R}\cup\{\infty\}$. The stabiliser of a point $z$ in $\Gamma$ is $\Gamma_z$. The trace of a matrix $A$ is $\operatorname{tr}A$, and $\operatorname{tr}^2A$ is its square. If $A,B\in\operatorname{SL}_2(\mathbb{R})$ represent $f,g\in\operatorname{PSL}_2(\mathbb{R})$, the numbers $\operatorname{tr}^2A$ and $\operatorname{tr}(ABA^{-1}B^{-1})$ depend only on $f$ and $g$. They do not change if $f$ and $g$ are conjugated by the same element. The coarea of $\Gamma$ is the area of a fundamental domain ({prf:ref}`prop-coarea`), and $D(p)$ is the Dirichlet domain with the centre $p\in\mathbb{H}$ ({prf:ref}`def-dirichlet-domain`).

## Jørgensen's inequality

:::{prf:theorem} Jørgensen's inequality
:label: thm-jorgensen-inequality

Let $f,g\in\Gamma$ be represented by $A,B\in\operatorname{SL}_2(\mathbb{R})$. If $gfg^{-1}\ne f$ and $gfg^{-1}\ne f^{-1}$, then
$$
|\operatorname{tr}^2A-4|+|\operatorname{tr}(ABA^{-1}B^{-1})-2|\ge1.
$$
:::

:::{prf:proof}
We have $f\ne1$. If $f$ is parabolic, we may assume that $f(z)=z+t$ with $t\ne0$. Let $c$ be the lower left entry of $B$. If $c=0$, then $g$ fixes $\infty$, so it commutes with $f$ by {prf:ref}`thm-cusp-stabiliser`, which is excluded. So $c\ne0$, and $|ct|\ge1$ by Shimizu's lemma ({prf:ref}`thm-shimizu-lemma`). A computation gives $\operatorname{tr}(ABA^{-1}B^{-1})-2=c^2t^2$, and this proves the inequality.

Let $f$ be elliptic or hyperbolic. By {prf:ref}`thm-classification-half-plane-isometries`, $A$ has two different eigenvalues $u$ and $v=1/u$ in $\mathbb{C}$. So there is $M\in\operatorname{SL}_2(\mathbb{C})$ such that $D=MAM^{-1}$ is the diagonal matrix with the entries $u,v$. Let $B_0=MBM^{-1}$ and $B_{n+1}=B_nDB_n^{-1}$ for $n\ge0$. The matrix $M^{-1}B_nM$ belongs to $\operatorname{SL}_2(\mathbb{R})$ and represents an element $g_n$ of $\Gamma$, where $g_0=g$ and $g_{n+1}=g_nfg_n^{-1}$. If $B_n=\begin{pmatrix}a_n&b_n\\c_n&d_n\end{pmatrix}$, then
$$
B_{n+1}=\begin{pmatrix}a_nd_nu-b_nc_nv&-a_nb_n(u-v)\\c_nd_n(u-v)&a_nd_nv-b_nc_nu\end{pmatrix}.
$$
Moreover, $\operatorname{tr}^2A-4=(u-v)^2$ and $\operatorname{tr}(ABA^{-1}B^{-1})-2=-b_0c_0(u-v)^2$. So the left side of the inequality is the number $\mu=|u-v|^2(1+|b_0c_0|)$. Suppose that $\mu<1$.

*Step 1: $g_{2n}=f$ for all large $n$.* Since $a_nd_n=1+b_nc_n$, we have
$$
b_{n+1}c_{n+1}=-b_nc_n(1+b_nc_n)(u-v)^2.
$$
By induction $|b_nc_n|\le\mu^n|b_0c_0|$. So $b_nc_n\to0$ and $a_nd_n\to1$, and the formula for $B_{n+1}$ shows that $a_n\to u$ and $d_n\to v$. Since $b_{n+1}u^{-(n+1)}=-b_nu^{-n}\cdot(a_n/u)(u-v)$ and $c_{n+1}u^{n+1}=c_nu^n\cdot d_nu(u-v)$, where $a_n/u\to1$, $d_nu\to1$, and $|u-v|<1$, we have $b_nu^{-n}\to0$ and $c_nu^n\to0$. Therefore
$$
D^{-n}B_{2n}D^n=\begin{pmatrix}a_{2n}&b_{2n}u^{-2n}\\c_{2n}u^{2n}&d_{2n}\end{pmatrix}\longrightarrow D.
$$
After conjugation by $M^{-1}$, this says that the elements $f^{-n}g_{2n}f^n$ of $\Gamma$ converge to $f$. Since $\Gamma$ is discrete, $f^{-n}g_{2n}f^n=f$ for all large $n$, and so $g_{2n}=f$.

*Step 2: a contradiction.* We have $\operatorname{tr}A=u+v\ne0$, since otherwise $|\operatorname{tr}^2A-4|=4$. For $n\ge1$ the trace of $B_n$ is $u+v$ as well. Let $m\ge0$ be the smallest number for which $g_m$ is $f$ or $f^{-1}$. If $m=0$, then $g$ commutes with $f$, which is excluded. If $m=1$, then $gfg^{-1}$ is $f$ or $f^{-1}$, which is excluded. So $m\ge2$, and $g_{m-1}fg_{m-1}^{-1}$ is $f$ or $f^{-1}$. Hence $B_{m-1}DB_{m-1}^{-1}$ is one of the matrices $\pm D$ and $\pm D^{-1}$, and since its trace is $u+v\ne0$, it is $D$ or $D^{-1}$. In the second case $B_{m-1}$ exchanges the two eigenspaces of $D$, so its diagonal entries are $0$. But its trace is not $0$. In the first case $B_{m-1}$ is a diagonal matrix with the trace $u+v$ and the determinant $1$, so it is $D$ or $D^{-1}$. Then $g_{m-1}$ is $f$ or $f^{-1}$, which contradicts the choice of $m$.
:::

:::{prf:proposition} Distances in the orbit of an elliptic point
:label: prop-elliptic-point-distance

Let $z\in\mathbb{H}$, and let $f\ne1$ be an element of $\Gamma_z$ that is represented by $A\in\operatorname{SL}_2(\mathbb{R})$. Then
$$
(4-\operatorname{tr}^2A)\cosh^2\frac{d(gz,z)}2\ge1
$$
for every $g\in\Gamma$ with $gz\ne z$.
:::

:::{prf:proof}
By conjugation we may assume that $z=i$. Then $A=\cos\theta\,I+\sin\theta\,J$ with $\sin\theta\ne0$, where $I$ is the identity matrix and $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. Let $B$ represent $g$, and let $\|B\|^2$ be the sum of the squares of the entries of $B$. Since $J^2=-I$ and $B^{-1}=-JB^{\mathsf T}J$,
$$
\begin{aligned}
\operatorname{tr}(ABA^{-1}B^{-1})&=\operatorname{tr}\bigl((\cos\theta\,I+\sin\theta\,J)(\cos\theta\,I-\sin\theta\,BJB^{-1})\bigr)\\
&=2\cos^2\theta-\sin^2\theta\operatorname{tr}(JBJB^{-1})
\end{aligned}
$$
and $\operatorname{tr}(JBJB^{-1})=\operatorname{tr}(JBB^{\mathsf T}J)=-\|B\|^2$. The formula $\cosh d(z,w)=1+|z-w|^2/(2\operatorname{Im}z\operatorname{Im}w)$ gives $\|B\|^2=2\cosh d(gi,i)$. So with $\delta=d(gi,i)$
$$
\operatorname{tr}(ABA^{-1}B^{-1})-2=\sin^2\theta\,(\|B\|^2-2)=4\sin^2\theta\sinh^2\frac\delta2,\qquad4-\operatorname{tr}^2A=4\sin^2\theta.
$$
The only fixed point of $gfg^{-1}$ in $\mathbb{H}$ is $gz$, and the only one of $f$ and $f^{-1}$ is $z$. So {prf:ref}`thm-jorgensen-inequality` applies and gives $1\le4\sin^2\theta\,(1+\sinh^2(\delta/2))=4\sin^2\theta\cosh^2(\delta/2)$.
:::

If $\Gamma_z$ has the order $m\ge2$, it contains the rotation about $z$ by the angle $2\pi/m$ ({prf:ref}`prop-fuchsian-groups-action`). The trace of a matrix that represents this rotation is $\pm2\cos(\pi/m)$ by {prf:ref}`thm-classification-half-plane-isometries`. So {prf:ref}`prop-elliptic-point-distance` says that
$$
\cosh\frac{d(gz,z)}2\ge\frac1{2\sin(\pi/m)}\qquad\text{for }g\in\Gamma\text{ with }gz\ne z.
$$
The number on the right is greater than $1$ only for $m\ge7$. The bound shows that the points of the orbit of $z$ are far from each other if the order $m$ of the stabiliser is large.

## Elements that move a point a small distance

:::{prf:lemma} Traces and displacements
:label: lem-displacement-traces

Let $f,g\in\operatorname{PSL}_2(\mathbb{R})$ be represented by $A,B\in\operatorname{SL}_2(\mathbb{R})$. Let $z\in\mathbb{H}$, $\delta=d(fz,z)$, and $\varepsilon=d(gz,z)$. Then
$$
\operatorname{tr}^2A-4\le2(\cosh\delta-1)\qquad\text{and}\qquad|\operatorname{tr}(ABA^{-1}B^{-1})-2|\le4(\cosh\delta\cosh\varepsilon-1).
$$
:::

:::{prf:proof}
By conjugation we may assume that $z=i$. We write
$$
A=\begin{pmatrix}p+r&s+q\\s-q&p-r\end{pmatrix},\qquad B=\begin{pmatrix}p'+r'&s'+q'\\s'-q'&p'-r'\end{pmatrix}.
$$
Then $p^2+q^2-r^2-s^2=1$. The sum of the squares of the entries of $A$ is $2(p^2+q^2+r^2+s^2)$, and it is $2\cosh\delta$, as in the proof of {prf:ref}`prop-elliptic-point-distance`. So $p^2+q^2=\cosh^2(\delta/2)$ and $r^2+s^2=\sinh^2(\delta/2)$. In the same way, $p'^2+q'^2=\cosh^2(\varepsilon/2)$ and $r'^2+s'^2=\sinh^2(\varepsilon/2)$. Hence $\operatorname{tr}^2A-4=4p^2-4\le4\sinh^2(\delta/2)=2(\cosh\delta-1)$.

Let $C=ABA^{-1}B^{-1}$. Since $\det(C-I)=2-\operatorname{tr}C$ and $AB-BA=(C-I)BA$, we have $\operatorname{tr}C-2=-\det(AB-BA)$. Computing the matrix $AB-BA$, we obtain
$$
\operatorname{tr}C-2=4\bigl((q'r-qr')^2+(q's-qs')^2-(rs'-r's)^2\bigr).
$$
Let $x=(r,s)$ and $x'=(r',s')$ in $\mathbb{R}^2$. The sum of the first two squares is $|q'x-qx'|^2$, and
$$
|q'x-qx'|\le\cosh\frac\varepsilon2\sinh\frac\delta2+\cosh\frac\delta2\sinh\frac\varepsilon2=\sinh\frac{\delta+\varepsilon}2.
$$
The last square is at most $|x|^2|x'|^2=\sinh^2(\delta/2)\sinh^2(\varepsilon/2)\le\sinh^2((\delta+\varepsilon)/2)$. Therefore
$$
|\operatorname{tr}C-2|\le4\sinh^2\frac{\delta+\varepsilon}2=2(\cosh(\delta+\varepsilon)-1).
$$
This is at most $4(\cosh\delta\cosh\varepsilon-1)$, because $2\cosh\delta\cosh\varepsilon-\cosh(\delta+\varepsilon)=\cosh(\delta-\varepsilon)\ge1$.
:::

:::{prf:theorem} Margulis lemma for Fuchsian groups
:label: thm-margulis-lemma-fuchsian

Let $z\in\mathbb{H}$, and let $f,g\in\Gamma$ with $d(fz,z)\le\frac14$ and $d(gz,z)\le\frac14$. If $f$ has no fixed point in $\mathbb{H}$, then $gfg^{-1}=f$ or $gfg^{-1}=f^{-1}$.
:::

:::{prf:proof}
Let $A$ and $B$ represent $f$ and $g$. Since $f$ is parabolic or hyperbolic, $\operatorname{tr}^2A\ge4$. So {prf:ref}`lem-displacement-traces` gives
$$
|\operatorname{tr}^2A-4|+|\operatorname{tr}(ABA^{-1}B^{-1})-2|\le2\bigl(\cosh\tfrac14-1\bigr)+4\sinh^2\tfrac14<0.07+0.26<1.
$$
Now {prf:ref}`thm-jorgensen-inequality` shows that $gfg^{-1}$ is $f$ or $f^{-1}$.
:::

Suppose that $\Gamma$ contains no elliptic elements. Then the theorem implies that, for every $z\in\mathbb{H}$, the elements $g\in\Gamma$ with $d(gz,z)\le\frac14$ generate a cyclic group. Indeed, let $f\ne1$ be one of these elements. If $f$ is parabolic with the fixed point $\xi$, then every such $g$ fixes $\xi$, because $g\xi$ is the fixed point of $gfg^{-1}$. So $g$ belongs to the group $\Gamma_\xi$, which is infinite cyclic by {prf:ref}`thm-cusp-stabiliser`. If $f$ is hyperbolic, then every such $g$ maps the set of the two fixed points of $f$ to itself. If $g$ exchanged them, it would preserve the line between them and reverse its direction, and so it would have a fixed point on this line. Hence $g$ fixes both points. If they are moved to $0$ and $\infty$, the elements of $\Gamma$ that fix both are maps $z\mapsto\lambda z$, and the numbers $\lambda$ form a discrete subgroup of the multiplicative group of the positive real numbers, which is cyclic.

## Groups of finite coarea

:::{prf:theorem} Hyperbolic elements move every point
:label: thm-short-hyperbolic-elements

Let $\Gamma$ have finite coarea. There is a number $\delta>0$ with $d(gz,z)\ge\delta$ for all hyperbolic elements $g$ of $\Gamma$ and all $z\in\mathbb{H}$. So an element of $\Gamma$ that moves some point by less than $\delta$ is parabolic or has a fixed point in $\mathbb{H}$.
:::

:::{prf:proof}
Let $P=D(p)$ for some $p\in\mathbb{H}$. By {prf:ref}`thm-siegel-polygon` $P$ is a convex polygon, and by {prf:ref}`thm-dirichlet-ideal-vertices` its ideal vertices are cusps of $\Gamma$. For every ideal vertex $v$ let $\tau_v$ be a scaling, $k_v$ the width, and $O_v$ the horodisc $U_{\tau_v}(3k_v)$, in the notation of {prf:ref}`def-cusp-width`.

Let $g\in\Gamma$, $z\in O_v$, and $d(gz,z)\le1$. By {prf:ref}`prop-hyperbolic-vertical-distance` we have $\operatorname{Im}(\tau_vgz)\ge e^{-1}\operatorname{Im}(\tau_vz)>3e^{-1}k_v>k_v$. So $z$ and $gz$ belong to $U_{\tau_v}(k_v)$, and $g\in\Gamma_v$ by {prf:ref}`thm-cusp-horodiscs-disjoint`(3). Hence $g$ is not hyperbolic.

The set $K=P\setminus\bigcup_vO_v$ is compact by {prf:ref}`prop-convex-polygon-truncation`. So the set $E$ of the hyperbolic elements $g\in\Gamma$ for which there is a point $w\in K$ with $d(gw,w)\le1$ is finite. If $g$ is hyperbolic, it is conjugate to $z\mapsto e^sz$ for some $s\ne0$, and $d(gz,z)\ge|s|$ for all $z\in\mathbb{H}$ by {prf:ref}`prop-hyperbolic-displacement`(1). So there is $\delta\in(0,1)$ such that $d(gz,z)\ge\delta$ for all $g\in E$ and $z\in\mathbb{H}$.

Let $g\in\Gamma$ be hyperbolic, and suppose that $d(gz,z)<\delta$ for some $z\in\mathbb{H}$. Since the images of $P$ cover $\mathbb{H}$, we may replace $z$ by $hz$ and $g$ by $hgh^{-1}$ with $h\in\Gamma$ and assume that $z\in P$. The point $z$ does not belong to any $O_v$. So $z\in K$ and $g\in E$, which contradicts the choice of $\delta$. The last statement follows from the classification of the elements of $\operatorname{PSL}_2(\mathbb{R})$.
:::

:::{prf:theorem} Points with a nontrivial stabiliser
:label: thm-finitely-many-elliptic-orbits

Let $\Gamma$ have finite coarea.

1. The points of $\mathbb{H}$ with a nontrivial stabiliser in $\Gamma$ form finitely many orbits of $\Gamma$.
1. There is a number $c>0$ with $d(gw,w)\ge c$ for all points $w\in\mathbb{H}$ with a nontrivial stabiliser and all $g\in\Gamma$ with $gw\ne w$.
:::

:::{prf:proof}
(1) Let $P=D(p)$ for some $p\in\mathbb{H}$. As in the previous proof, $P$ is a convex polygon whose ideal vertices $v$ are cusps. Let $O_v=U_{\tau_v}(k_v)$, where $\tau_v$ is a scaling of $v$ and $k_v$ is the width. By {prf:ref}`thm-cusp-horodiscs-disjoint`(3) the points of $O_v$ have trivial stabilisers. So every orbit of points with a nontrivial stabiliser meets the compact set $K=P\setminus\bigcup_vO_v$. There are only finitely many $g\ne1$ in $\Gamma$ that have a fixed point in $K$, and each of them has only one fixed point in $\mathbb{H}$. Hence only finitely many points of $K$ have a nontrivial stabiliser.

(2) Let $w_1,\dots,w_r$ represent the orbits in (1). For every $j$ there are only finitely many $g\in\Gamma$ with $d(gw_j,w_j)\le1$. So there is $c_j>0$ with $d(gw_j,w_j)\ge c_j$ for all $g\in\Gamma$ with $gw_j\ne w_j$. If $w=hw_j$ with $h\in\Gamma$ and $gw\ne w$, then $d(gw,w)=d(h^{-1}ghw_j,w_j)\ge c_j$. So the smallest of the numbers $c_1,\dots,c_r$ has the required property.
:::

:::{prf:definition} Thick part and thin part
:label: def-thick-part

Let $\varepsilon>0$. The *$\varepsilon$-thick part* of $\mathbb{H}$ for the group $\Gamma$ is the set
$$
\{z\in\mathbb{H}:d(gz,z)\ge\varepsilon\text{ for all }g\in\Gamma\text{ with }g\ne1\}.
$$
Its complement is the *$\varepsilon$-thin part*. Both sets are invariant under $\Gamma$, since $d(gfz,fz)=d(f^{-1}gfz,z)$ for $f,g\in\Gamma$. The images of these sets in $\Gamma\backslash\mathbb{H}$ are the $\varepsilon$-thick part and the $\varepsilon$-thin part of the quotient.
:::

The $\varepsilon$-thick part is a closed set. The points with a nontrivial stabiliser belong to the thin part. If $\xi$ is a cusp with the scaling $\sigma$ and the width $h$, the horodisc $U_\sigma(h/(2\sinh(\varepsilon/2)))$ is contained in the $\varepsilon$-thin part by {prf:ref}`prop-cusp-horodiscs`(3).

:::{prf:theorem} The thick part is compact
:label: thm-thick-part-compact

Let $\Gamma$ have finite coarea, and let $\varepsilon>0$ and $p\in\mathbb{H}$. The intersection of the Dirichlet domain $D(p)$ with the $\varepsilon$-thick part of $\mathbb{H}$ is compact. The $\varepsilon$-thick part of the quotient $\Gamma\backslash\mathbb{H}$ is compact.
:::

:::{prf:proof}
By {prf:ref}`thm-siegel-polygon` and {prf:ref}`thm-dirichlet-ideal-vertices` $D(p)$ is a convex polygon, and its ideal vertices $v$ are cusps. Let $\tau_v$ be a scaling of $v$, let $k_v$ be the width, and let $O_v=U_{\tau_v}(k_v/(2\sinh(\varepsilon/2)))$. By {prf:ref}`prop-cusp-horodiscs`(3) the horodisc $O_v$ is contained in the $\varepsilon$-thin part. So the intersection of $D(p)$ with the $\varepsilon$-thick part $Y$ is a closed subset of $D(p)\setminus\bigcup_vO_v$, which is compact by {prf:ref}`prop-convex-polygon-truncation`. Hence $D(p)\cap Y$ is compact. The images of $D(p)$ under $\Gamma$ cover $\mathbb{H}$, and $Y$ is invariant under $\Gamma$. So the image of $Y$ in $\Gamma\backslash\mathbb{H}$ is the image of $D(p)\cap Y$, and it is compact, because the projection is continuous.
:::

:::{prf:example} The modular group
:label: ex-modular-group-thick-part

Let $\Gamma=\operatorname{PSL}_2(\mathbb{Z})$. The introduction of this page shows that Jørgensen's inequality cannot be improved for this group.

The trace of a matrix in $\operatorname{SL}_2(\mathbb{Z})$ is an integer. If the matrix represents a hyperbolic element, the absolute value of its trace is at least $3$. The element is conjugate to $z\mapsto e^sz$ with $2\cosh(s/2)\ge3$, so it moves every point by at least $2\operatorname{arcosh}(3/2)=1.92\ldots$ This is the best possible number $\delta$ in {prf:ref}`thm-short-hyperbolic-elements`, because the matrix with the rows $(2,1)$, $(1,1)$ has the trace $3$.

There are two orbits of points with a nontrivial stabiliser. They are represented by $i$ and $e^{i\pi/3}$, whose stabilisers have the orders $2$ and $3$ ({prf:ref}`ex-modular-group-presentation`).

The width of the cusp $\infty$ is $1$. So a point $z$ is moved by less than $\varepsilon$ by one of the translations $z\mapsto z+n$ with $n\ne0$ if and only if $\operatorname{Im}z>1/(2\sinh(\varepsilon/2))$. For $\varepsilon=2\operatorname{arsinh}(1/2)=0.96\ldots$ this is the horodisc $\{\operatorname{Im}z>1\}$.
:::

% history

The inequality of {prf:ref}`thm-jorgensen-inequality` is named after Jørgensen, and Martin's survey of the geometry of Kleinian groups cites a paper of Jørgensen of 1976 for it. In the survey, Kleinian groups are the discrete groups of orientation-preserving isometries of three-dimensional hyperbolic space that are not virtually abelian. The survey states the inequality for complex matrices, and says that it is nowadays the first important universal constraint that one meets in the geometry of discrete groups. It presents it as a generalisation of the Shimizu–Leutbecher inequality, in which one of
the two generators is parabolic (Section 6.5.1 of {cite}`Martin2013`). The proof given here for real matrices follows the one in the survey, which is described there as the usual proof.

The survey also mentions the Margulis constant as a quantitative form of the fact that the identity is isolated in a discrete group (Section 6.4 of {cite}`Martin2013`). That a group of finite coarea has a fundamental polygon with finitely many sides is Siegel's theorem ({prf:ref}`thm-siegel-polygon`). Katok's lecture notes describe the elliptic elements by the vertices of a Dirichlet domain (Theorem 11.5 of {cite}`Katok2010`).

% formalisation-note

The results of this page are formalised in Tau Ceti (the Tau Ceti contributors), in the folder `TauCeti/Analysis/Complex/Fuchsian`. Jørgensen's inequality is in the file `Jorgensen.lean`, the Margulis lemma in `Margulis.lean`, the bound for hyperbolic elements in `Systole.lean`, and the thick part in `DirichletDomain/Thick.lean`. The points with a nontrivial stabiliser are treated in the
folder `Elliptic`, and the bounds for the traces are in the file `Displacement.lean` of `TauCeti/Analysis/Complex/UpperHalfPlane`.
