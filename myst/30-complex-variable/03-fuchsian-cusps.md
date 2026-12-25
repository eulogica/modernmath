---
description: "Cusps of Fuchsian groups: stabilisers, widths, and horodiscs, Shimizu's lemma, the number of cusps and the area, and the cusps of congruence subgroups."
---

(sec-fuchsian-cusps)=
# Cusps of Fuchsian groups

A cusp of a Fuchsian group is a point at infinity of the hyperbolic plane that is fixed by a parabolic element of the group. Near a cusp the group acts like a group of translations, and the other elements of the group do not disturb this action in a horodisc of a definite size
({prf:ref}`thm-cusp-horodiscs-disjoint`). Therefore the number of cusps is at most the area of a fundamental domain ({prf:ref}`thm-number-of-cusps`).

For example, the cusps of the modular group $\operatorname{PSL}_2(\mathbb{Z})$ are the rational numbers and $\infty$, and they form one orbit. The stabiliser of $\infty$ consists of the translations $z\mapsto z+n$ with $n\in\mathbb{Z}$. The other elements of the group take the horodisc
$\{\operatorname{Im}z>1\}$ to discs that touch the real axis at the rational numbers. These discs are disjoint from the horodisc and, if they are different, from each other ({prf:ref}`ex-modular-group-cusps`).

This page contains:

- {prf:ref}`def-fuchsian-cusp`: cusps, and equivalent cusps;
- {prf:ref}`thm-cusp-stabiliser`: the stabiliser of a cusp is an infinite cyclic group;
- {prf:ref}`def-cusp-width`: scalings, the width of a cusp, and horodiscs of a given height;
- {prf:ref}`prop-cusp-horodiscs`: the action of the stabiliser on a horodisc;
- {prf:ref}`thm-shimizu-lemma`: Shimizu's lemma;
- {prf:ref}`thm-cusp-horodiscs-disjoint`: horodiscs that the group moves off each other;
- {prf:ref}`thm-number-of-cusps`: the number of cusps is at most the coarea;
- {prf:ref}`prop-cusps-finite-index`: the cusps of a subgroup of finite index;
- {prf:ref}`prop-cusp-coordinate`: a holomorphic coordinate at a cusp;
- {prf:ref}`thm-cusps-ideal-vertices`: the cusps are the ideal vertices of a fundamental polygon;
- {prf:ref}`ex-modular-group-cusps`: the cusp of the modular group;
- {prf:ref}`ex-congruence-subgroup-cusps`: the cusps of congruence subgroups.

Throughout, $\Gamma$ is a Fuchsian group, that is, a discrete subgroup of $\operatorname{PSL}_2(\mathbb{R})$ ({prf:ref}`def-fuchsian-group`). Its elements act on the hyperbolic plane $\mathbb{H}$ with the distance $d$, and on $\overline{\mathbb{H}}=\mathbb{H}\cup\partial\mathbb{H}$ with $\partial\mathbb{H}=\mathbb{R}\cup\{\infty\}$ ({prf:ref}`prop-hyperbolic-ideal-points`). The stabiliser of $\xi\in\overline{\mathbb{H}}$ in $\Gamma$ is $\Gamma_\xi$. The hyperbolic area is $\mu$, and the coarea of $\Gamma$ is the area of a fundamental domain
({prf:ref}`prop-coarea`). For $t\in\mathbb{R}$ let $T_t$ be the translation $z\mapsto z+t$. The elements of $\operatorname{PSL}_2(\mathbb{R})$ that fix $\infty$ are the maps $z\mapsto\lambda z+t$ with $\lambda>0$ and $t\in\mathbb{R}$. Such a map is given by a matrix with the trace $\pm(\lambda^{1/2}+\lambda^{-1/2})$. So it is parabolic if and only if it is a translation $T_t$ with $t\ne0$, and it is not elliptic. It follows that a parabolic element of $\operatorname{PSL}_2(\mathbb{R})$ has exactly one fixed point in $\partial\mathbb{H}$: it has at least one by {prf:ref}`thm-classification-half-plane-isometries`(2), and if this point is moved to $\infty$, a translation $T_t$ with $t\ne0$ has no other one.

## Cusps and their widths

:::{prf:definition} Cusps
:label: def-fuchsian-cusp

A *cusp* of $\Gamma$ is a point $\xi\in\partial\mathbb{H}$ that is fixed by a parabolic element of $\Gamma$. If $g\in\Gamma$ is parabolic and fixes $\xi$, and $\gamma\in\Gamma$, then $\gamma g\gamma^{-1}$ is parabolic and fixes $\gamma\xi$. So $\Gamma$ permutes its cusps. Two cusps are *equivalent* if they belong to the same orbit of $\Gamma$. The *number of cusps* of $\Gamma$ is the number of the classes of equivalent cusps.
:::

:::{prf:theorem} The stabiliser of a cusp
:label: thm-cusp-stabiliser

Let $\xi$ be a cusp of $\Gamma$, and let $\sigma\in\operatorname{PSL}_2(\mathbb{R})$ with $\sigma\xi=\infty$. There is exactly one real number $h>0$ with
$$
\sigma\Gamma_\xi\sigma^{-1}=\{T_{nh}:n\in\mathbb{Z}\}.
$$
So $\Gamma_\xi$ is an infinite cyclic group, and all its elements except $1$ are parabolic. In particular, if $g\in\Gamma$ is parabolic, every element of $\Gamma$ that fixes the fixed point of $g$ commutes with $g$.
:::

:::{prf:proof}
We replace $\Gamma$ by $\sigma\Gamma\sigma^{-1}$ and assume that $\xi=\infty$ and $\sigma=1$. There is $t\ne0$ with $T_t\in\Gamma$. Since $\Gamma$ is discrete, $T_s\in\Gamma$ holds for only finitely many $s$ in every bounded interval. Let $h$ be the smallest number $s>0$ with $T_s\in\Gamma$. If $T_s\in\Gamma$, we write $s=nh+r$ with $n\in\mathbb{Z}$ and $0\le r<h$. Then $T_r\in\Gamma$, so $r=0$. Hence the translations in $\Gamma$ are the maps $T_{nh}$ with $n\in\mathbb{Z}$.

Suppose that $\Gamma_\infty$ contains a map $g(z)=\lambda z+t$ with $\lambda\ne1$. If necessary we replace $g$ by $g^{-1}$, so that $\lambda<1$. The element $g^nT_hg^{-n}$ of $\Gamma$ is the translation $T_{\lambda^nh}$. For large $n$ we have $0<\lambda^nh<h$, which contradicts the choice of $h$. So $\Gamma_\infty$ consists of translations. The number $h$ is unique, since it is the smallest positive number $s$ with $T_s\in\sigma\Gamma_\xi\sigma^{-1}$. The last statement holds because $g$ and the element that fixes its fixed point $\xi$ belong to the commutative group $\Gamma_\xi$.
:::

:::{prf:definition} Width of a cusp
:label: def-cusp-width

Let $\xi$ be a cusp of $\Gamma$. A *scaling* of $\xi$ is an element $\sigma$ of $\operatorname{PSL}_2(\mathbb{R})$ with $\sigma\xi=\infty$. The number $h$ of {prf:ref}`thm-cusp-stabiliser` is the *width* of $\xi$ with respect to $\sigma$. For $A>0$ the set
$$
U_\sigma(A)=\{z\in\mathbb{H}:\operatorname{Im}(\sigma z)>A\}
$$
is the horodisc at $\xi$ of the *height* $A$ with respect to $\sigma$.
:::

Every horodisc at $\xi$ has the form $U_\sigma(A)$ by {prf:ref}`prop-hyperbolic-ideal-points`(2). The other scalings of $\xi$ are the products $\alpha\sigma$ with $\alpha(z)=\lambda z+t$, $\lambda>0$, and $t\in\mathbb{R}$. Since $\alpha T_h\alpha^{-1}=T_{\lambda h}$, the width of $\xi$ with respect to $\alpha\sigma$ is $\lambda h$, and $U_\sigma(A)=U_{\alpha\sigma}(\lambda A)$. So the quotient $A/h$ depends on the horodisc and not on the scaling, and there is always a scaling for which the width is $1$. If $\gamma\in\Gamma$, then
$\sigma\gamma^{-1}$ is a scaling of the cusp $\gamma\xi$ with the same width, and $\gamma U_\sigma(A)=U_{\sigma\gamma^{-1}}(A)$.

:::{prf:proposition} Horodiscs at a cusp
:label: prop-cusp-horodiscs

Let $\xi$ be a cusp of $\Gamma$ with the scaling $\sigma$ and the width $h$, and let $A>0$.

1. We have $gU_\sigma(A)=U_\sigma(A)$ for every $g\in\Gamma_\xi$. The images of the strip
   $$
   S_\sigma(A)=\{z\in\mathbb{H}:0\le\operatorname{Re}(\sigma z)<h,\ \operatorname{Im}(\sigma z)>A\}
   $$
   under the elements of $\Gamma_\xi$ cover $U_\sigma(A)$, and $\mu(S_\sigma(A))=h/A$.
1. Let $g$ be the element of $\Gamma_\xi$ with $\sigma g\sigma^{-1}=T_{nh}$, where $n\in\mathbb{Z}$. Then for every $z\in\mathbb{H}$
   $$
   \sinh\frac{d(gz,z)}2=\frac{|n|h}{2\operatorname{Im}(\sigma z)}.
   $$
1. Let $\varepsilon>0$ and $A=h/(2\sinh(\varepsilon/2))$. A point $z\in\mathbb{H}$ belongs to $U_\sigma(A)$ if and only if there is an element $g\ne1$ of $\Gamma_\xi$ with $d(gz,z)<\varepsilon$.
:::

:::{prf:proof}
Since $\sigma$ preserves $d$ and $\mu$, we may assume that $\xi=\infty$ and $\sigma=1$. Then $\Gamma_\xi=\{T_{nh}:n\in\mathbb{Z}\}$. The first two statements in (1) are clear, and
$$
\mu(S_\sigma(A))=\int_A^\infty\int_0^h\frac{dx\,dy}{y^2}=\frac hA.
$$
(2) is the formula $\sinh(d(z,w)/2)=|z-w|/(2\sqrt{\operatorname{Im}z\operatorname{Im}w})$ for $w=z+nh$. By (2), there is $g\ne1$ in $\Gamma_\xi$ with $d(gz,z)<\varepsilon$ if and only if this holds for $g=T_h$, that is, if and only if $h/(2\operatorname{Im}z)<\sinh(\varepsilon/2)$. This is (3).
:::

## Shimizu's lemma

If a Fuchsian group contains a translation, then its other elements cannot be close to translations.

:::{prf:theorem} Shimizu's lemma
:label: thm-shimizu-lemma

Let $w\ne0$ be a real number with $T_w\in\Gamma$.

1. If the matrix $\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\operatorname{SL}_2(\mathbb{R})$ represents an element of $\Gamma$ and $c\ne0$, then
   $$
   |c|\ge\frac1{|w|}.
   $$
1. Let $w'\ne0$ be a real number, and let $f\in\operatorname{PSL}_2(\mathbb{R})$ with $fT_{w'}f^{-1}\in\Gamma$ and $f\infty\ne\infty$. Then
   $$
   \operatorname{Im}(fz)\operatorname{Im}z\le|ww'|\qquad(z\in\mathbb{H}).
   $$
   In particular $\operatorname{Im}(gz)\operatorname{Im}z\le w^2$ for all $z\in\mathbb{H}$ and all $g\in\Gamma$ with $g\infty\ne\infty$.
:::

:::{prf:proof}
(1) Let $T=\begin{pmatrix}1&w\\0&1\end{pmatrix}$, let $B_0$ be the given matrix, and let $B_{n+1}=B_nTB_n^{-1}$ for $n\ge0$. All these matrices represent elements of $\Gamma$. If $B_n=\begin{pmatrix}a_n&b_n\\c_n&d_n\end{pmatrix}$, then
$$
B_{n+1}=\begin{pmatrix}1-a_nc_nw&a_n^2w\\-c_n^2w&1+a_nc_nw\end{pmatrix}.
$$
Suppose that $\varepsilon=|cw|<1$. Since $|c_{n+1}w|=|c_nw|^2$, we have $|c_nw|=\varepsilon^{2^n}$. So the numbers $c_n$ are different from $0$, their absolute values are pairwise different, and $c_n\to0$. Moreover $|a_{n+1}|\le1+\varepsilon^{2^n}|a_n|\le1+\varepsilon|a_n|$, so the sequence $(a_n)$ is bounded. Hence $a_nc_nw\to0$, and therefore $a_n\to1$, $d_n\to1$, and $b_n\to w$. So the pairwise different elements of $\Gamma$ that the matrices $B_n$ represent converge to $T_w$. This is impossible, because $\Gamma$ is discrete. Hence $|cw|\ge1$.

(2) Let $f$ be given by $\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\operatorname{SL}_2(\mathbb{R})$. Then $c\ne0$. As in (1), the element $fT_{w'}f^{-1}$ of $\Gamma$ is represented by a matrix with the lower left entry $-c^2w'$. So $c^2|w'|\ge1/|w|$ by (1). Since $|cz+d|\ge|\operatorname{Im}(cz+d)|=|c|\operatorname{Im}z$,
$$
\operatorname{Im}(fz)\operatorname{Im}z=\frac{(\operatorname{Im}z)^2}{|cz+d|^2}\le\frac1{c^2}\le|ww'|.
$$
The last statement is the case $w'=w$ and $f=g$.
:::

:::{prf:theorem} Disjoint horodiscs
:label: thm-cusp-horodiscs-disjoint

Let $\xi$ and $\eta$ be cusps of $\Gamma$ with the scalings $\sigma$ and $\tau$ and the widths $h$ and $k$.

1. If $g\in\Gamma$ and $g\eta\ne\xi$, then
   $$
   \operatorname{Im}(\sigma gz)\operatorname{Im}(\tau z)\le hk\qquad(z\in\mathbb{H}).
   $$
1. Let $A,B>0$ with $AB\ge hk$, for example $A=h$ and $B=k$. If $g\in\Gamma$ and $g\eta\ne\xi$, then the horodiscs $gU_\tau(B)$ and $U_\sigma(A)$ are disjoint.
1. Let $A\ge h$. If $g\in\Gamma$ and the horodiscs $gU_\sigma(A)$ and $U_\sigma(A)$ are not disjoint, then $g\in\Gamma_\xi$. Every point of $U_\sigma(A)$ has a trivial stabiliser in $\Gamma$. The images $gS_\sigma(A)$ of the strip of {prf:ref}`prop-cusp-horodiscs` with $g\in\Gamma$ are pairwise disjoint.
:::

:::{prf:proof}
(1) The group $\sigma\Gamma\sigma^{-1}$ is a Fuchsian group and contains $T_h$. Let $f=\sigma g\tau^{-1}$. Then $f\infty=\sigma g\eta\ne\infty$, and $fT_kf^{-1}=\sigma g(\tau^{-1}T_k\tau)g^{-1}\sigma^{-1}$ belongs to $\sigma\Gamma\sigma^{-1}$, since $\tau^{-1}T_k\tau\in\Gamma$. So {prf:ref}`thm-shimizu-lemma`(2) for this group and the point $\tau z$ gives the inequality.

(2) Suppose that $z\in U_\tau(B)$ and $gz\in U_\sigma(A)$. Then $\operatorname{Im}(\sigma gz)\operatorname{Im}(\tau z)>AB\ge hk$, which contradicts (1).

(3) The first statement is (2) for $\eta=\xi$, $\tau=\sigma$, and $B=A$. If $z\in U_\sigma(A)$ and $gz=z$, then $g\in\Gamma_\xi$. The elements of $\Gamma_\xi$ except $1$ are parabolic and have no fixed point in $\mathbb{H}$, so $g=1$. If $gS_\sigma(A)$ and $g'S_\sigma(A)$ have a common point, then $g^{-1}g'\in\Gamma_\xi$. So $\sigma g^{-1}g'\sigma^{-1}=T_{nh}$ with $n\in\mathbb{Z}$, and this map takes a point with the real part in $[0,h)$ to another one. Hence $n=0$ and $g=g'$.
:::

:::{prf:theorem} The number of cusps
:label: thm-number-of-cusps

The number of cusps of $\Gamma$ is at most the coarea of $\Gamma$. In particular, a Fuchsian group of finite coarea has only finitely many classes of equivalent cusps.
:::

:::{prf:proof}
Let $\xi_1,\dots,\xi_n$ be cusps no two of which are equivalent, with the scalings $\sigma_j$ and the widths $h_j$. Let $S_j=S_{\sigma_j}(h_j)$. By {prf:ref}`prop-cusp-horodiscs`(1) the area of $S_j$ is $1$. By {prf:ref}`thm-cusp-horodiscs-disjoint`(2) and (3), the images $gS_j$ with $g\in\Gamma$ and $1\le j\le n$ are pairwise disjoint. So the images $gS$ of the union $S=S_1\cup\dots\cup S_n$ are pairwise disjoint as well, and $\mu(S)=n$.

Let $F$ be a fundamental domain of $\Gamma$. It exists by {prf:ref}`thm-dirichlet-fundamental-domain`. Since the images of $F$ cover $\mathbb{H}$ and the sets $g^{-1}S$ are pairwise disjoint,
$$
n=\mu(S)\le\sum_{g\in\Gamma}\mu(S\cap gF)=\sum_{g\in\Gamma}\mu(g^{-1}S\cap F)\le\mu(F).
$$
:::

## Subgroups of finite index

:::{prf:proposition} Cusps of a subgroup
:label: prop-cusps-finite-index

Let $\Delta$ be a subgroup of $\Gamma$ of finite index $n$.

1. The groups $\Delta$ and $\Gamma$ have the same cusps.
1. Let $\xi$ be a cusp with the scaling $\sigma$, and let $h$ be its width for $\Gamma$. Its width for $\Delta$ is $[\Gamma_\xi:\Delta_\xi]\,h$.
1. Let $\xi$ be a cusp of $\Gamma$. The orbit $\Gamma\xi$ is the union of finitely many orbits of $\Delta$. If $\xi_1,\dots,\xi_s$ are points of $\Gamma\xi$, one from each of them, then
   $$
   \sum_{j=1}^s[\Gamma_{\xi_j}:\Delta_{\xi_j}]=n.
   $$
:::

:::{prf:proof}
(1) Every cusp of $\Delta$ is a cusp of $\Gamma$. Let $g\in\Gamma$ be parabolic with the fixed point $\xi$. Two of the cosets $\Delta g^k$ with $0\le k\le n$ are equal. So $g^k\in\Delta$ for some $k\ge1$, and $g^k$ is parabolic with the fixed point $\xi$ by {prf:ref}`thm-cusp-stabiliser`.

(2) Let $m=[\Gamma_\xi:\Delta_\xi]$. It is finite, since $\Delta_\xi=\Gamma_\xi\cap\Delta$. The subgroup of index $m$ of the group $\{T_{jh}:j\in\mathbb{Z}\}$ is $\{T_{jmh}:j\in\mathbb{Z}\}$.

(3) The group $\Gamma_\xi$ acts on the set of the $n$ cosets $\Delta\gamma$ with $\gamma\in\Gamma$ by multiplication from the right. The stabiliser of $\Delta\gamma$ is $\Gamma_\xi\cap\gamma^{-1}\Delta\gamma=\gamma^{-1}\Delta_{\gamma\xi}\gamma$. So the orbit of $\Delta\gamma$ has $[\Gamma_\xi:\gamma^{-1}\Delta_{\gamma\xi}\gamma]=[\Gamma_{\gamma\xi}:\Delta_{\gamma\xi}]$ elements. Two cosets $\Delta\gamma$ and $\Delta\gamma'$ belong to the same orbit if and only if $\gamma'\in\Delta\gamma\Gamma_\xi$, that is, if and only if $\gamma'\xi\in\Delta\gamma\xi$. So the orbits of $\Gamma_\xi$ on the set of cosets correspond to the orbits of $\Delta$ on $\Gamma\xi$, and the sum of their sizes is $n$.
:::

## The coordinate at a cusp

:::{prf:proposition} Coordinate at a cusp
:label: prop-cusp-coordinate

Let $\xi$ be a cusp of $\Gamma$ with the scaling $\sigma$ and the width $h$. For $z\in\mathbb{H}$ let
$$
q(z)=\exp\Bigl(\frac{2\pi i\,\sigma z}h\Bigr).
$$

1. The function $q$ is a holomorphic map of $\mathbb{H}$ onto the punctured disc $\{q\in\mathbb{C}:0<|q|<1\}$, and its derivative has no zeros. For $z,z'\in\mathbb{H}$ we have $q(z)=q(z')$ if and only if $z'=gz$ for some $g\in\Gamma_\xi$.
1. For $A>0$ the horodisc $U_\sigma(A)$ is the set of the points $z\in\mathbb{H}$ with $|q(z)|<e^{-2\pi A/h}$.
1. Let $A\ge h$. Two points $z,z'\in U_\sigma(A)$ belong to the same orbit of $\Gamma$ if and only if $q(z)=q(z')$.
1. Let $\Delta$ be a subgroup of $\Gamma$ of finite index, let $m=[\Gamma_\xi:\Delta_\xi]$, and let $q_\Delta$ be the function that is defined like $q$ for the group $\Delta$ and the same scaling. Then $q_\Delta^m=q$.
:::

:::{prf:proof}
We may assume that $\xi=\infty$ and $\sigma=1$. So $q(z)=e^{2\pi iz/h}$, and $|q(z)|=e^{-2\pi\operatorname{Im}z/h}$. This gives (2). The function $q$ takes every value $re^{i\varphi}$ with $0<r<1$, namely at $z=h(\varphi-i\log r)/(2\pi)$. Its derivative is $(2\pi i/h)q$. The equation $q(z)=q(z')$ holds if and only if $z'-z\in h\mathbb{Z}$, that is, if and only if $z'=T_{nh}z$ with $n\in\mathbb{Z}$. By {prf:ref}`thm-cusp-stabiliser` this proves (1). (3) follows from (1) and {prf:ref}`thm-cusp-horodiscs-disjoint`(3), and (4) from {prf:ref}`prop-cusps-finite-index`(2).
:::

## Cusps and fundamental polygons

:::{prf:theorem} Cusps and ideal vertices
:label: thm-cusps-ideal-vertices

Let $P$ be a convex polygon that is a locally finite fundamental domain of $\Gamma$ and has a side pairing whose isometries belong to $\Gamma$.

1. Every ideal vertex of $P$ is a cusp of $\Gamma$, and every cusp of $\Gamma$ is equivalent to an ideal vertex of $P$.
1. Two ideal vertices of $P$ are equivalent if and only if they belong to the same cycle.

So the number of cusps of $\Gamma$ is the number of the cycles of ideal vertices of $P$.
:::

If the coarea of $\Gamma$ is finite, the theorem applies to the Dirichlet domain $D(p)$ for every $p\in\mathbb{H}$ with a trivial stabiliser ({prf:ref}`thm-dirichlet-side-pairing`).

:::{prf:proof}
(1) Every ideal vertex of $P$ is fixed by a parabolic element of $\Gamma$ by {prf:ref}`prop-fundamental-polygon-cycles`(2). Let $\xi$ be a cusp of $\Gamma$ with the scaling $\sigma$ and the width $h$, and suppose that $\xi$ is not equivalent to an ideal vertex of $P$. For every ideal vertex $v$ of $P$ we choose a scaling $\tau_v$. Let $k_v$ be the width of $v$ and $O_v=U_{\tau_v}(k_v)$. By {prf:ref}`thm-cusp-horodiscs-disjoint`(2), $gU_\sigma(h)\cap O_v=\varnothing$ for all $g\in\Gamma$. The set $K=P\setminus\bigcup_vO_v$ is compact by {prf:ref}`prop-convex-polygon-truncation`.

The set of all $w\in\mathbb{H}$ whose distance from $K$ is at most $1$ is compact as well. So there are only finitely many elements $f\in\Gamma$ for which there is a point $w\in K$ with $d(fw,w)\le1$. If $f$ is parabolic, the continuous function $w\mapsto d(fw,w)$ has no zeros. Hence there is a number $\varepsilon\in(0,1)$ such that $d(fw,w)\ge\varepsilon$ for all $w\in K$ and all parabolic $f\in\Gamma$. By {prf:ref}`prop-cusp-horodiscs`(3) there are a point $z\in U_\sigma(h)$ and an element $f\ne1$ of $\Gamma_\xi$ with $d(fz,z)<\varepsilon$. We choose $g\in\Gamma$ with $gz\in P$. Then $gz\in K$, because $gz$ does not belong to any of the sets $O_v$. But $gfg^{-1}$ is parabolic, and $d(gfg^{-1}gz,gz)=d(fz,z)<\varepsilon$. This is a contradiction.

(2) The vertices of a cycle are equivalent, since $v_{\tau(j)}=g_jv_j$ with $g_j\in\Gamma$ in the notation of {prf:ref}`def-vertex-cycles`. Let $v_i$ and $v_j$ be ideal vertices, and let $g\in\Gamma$ with $gv_i=v_j$. We may assume that $v_j=\infty$. We use the notation of the proof of {prf:ref}`prop-fundamental-polygon-cycles`(2): $h_k=g_{\tau^{k-1}(j)}\cdots g_{\tau(j)}g_j$ and $T_k=h_k^{-1}P$ for $0\le k<\ell$, where $\ell$ is the length of the cycle of $v_j$. It is shown there that for some $t>0$ the images of $T_0\cup\dots\cup T_{\ell-1}$ under the powers of the cycle transformation $c_j$ cover $\{\operatorname{Im}z\ge t\}$. Since $\infty$ is an ideal vertex of $gP$, the interior of $gP$ contains points with arbitrarily large imaginary part. So it meets the interior of $c_j^NT_k$ for some $N\in\mathbb{Z}$ and some $k$ with $0\le k<\ell$, and therefore $g=c_j^Nh_k^{-1}$. Hence $v_i=g^{-1}v_j=h_kc_j^{-N}v_j=h_kv_j=v_{\tau^k(j)}$ belongs to the cycle of $v_j$.
:::

## Examples

:::{prf:example} The cusp of the modular group
:label: ex-modular-group-cusps

Let $\Gamma=\operatorname{PSL}_2(\mathbb{Z})$. The translation $T_1$ belongs to $\Gamma$, so $\infty$ is a cusp. If $a$ and $c$ are coprime integers, there is a matrix in $\operatorname{SL}_2(\mathbb{Z})$ with the first column $(a,c)$, and it takes $\infty$ to $a/c$. So all rational numbers are cusps, and they are equivalent to $\infty$. Conversely, let $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ represent a parabolic element of $\Gamma$ with the fixed point $x\in\mathbb{R}$. Then $cx^2+(d-a)x-b=0$, and $c\ne0$, since a parabolic element that fixes $\infty$ has no other fixed point. The discriminant of this equation is $(a+d)^2-4=0$. So $x=(a-d)/(2c)$ is rational. Hence the cusps of $\Gamma$ are the elements of $\mathbb{Q}\cup\{\infty\}$, and the number of cusps is $1$.

The width of $\infty$ with respect to $\sigma=1$ is $1$. By {prf:ref}`thm-cusp-horodiscs-disjoint` the images of the horodisc $\{\operatorname{Im}z>1\}$ are pairwise disjoint or equal. If $g\in\Gamma$ is given by a matrix with the first column $(a,c)$ and $c\ne0$, then $g\{\operatorname{Im}z>1\}$ is the open disc in $\mathbb{H}$ with the diameter $1/c^2$ that touches the real axis at $a/c$, since $\operatorname{Im}(gz)=\operatorname{Im}z/|cz+d|^2$ is at most $1/(c^2\operatorname{Im}z)$, with equality for $\operatorname{Re}z=-d/c$. For $c=1$ this disc touches the horodisc $\{\operatorname{Im}z>1\}$. So the constants in {prf:ref}`thm-shimizu-lemma` and {prf:ref}`thm-cusp-horodiscs-disjoint` cannot be improved. The coarea of $\Gamma$ is $\pi/3=1.047\ldots$ ({prf:ref}`ex-modular-group-presentation`), which is only a little more than the lower bound $1$ of {prf:ref}`thm-number-of-cusps`.
:::

:::{prf:example} Congruence subgroups
:label: ex-congruence-subgroup-cusps

Let $N\ge2$ be an integer. Let $\Gamma(N)$ be the group of the elements of $\operatorname{PSL}_2(\mathbb{Z})$ that are represented by a matrix congruent to the identity matrix modulo $N$, and let $\Gamma_0(N)$ be the group of those that are represented by a matrix whose lower left entry is divisible by $N$. Both have finite index in $\operatorname{PSL}_2(\mathbb{Z})$. So their cusps are the elements of $\mathbb{Q}\cup\{\infty\}$. We take scalings in $\operatorname{PSL}_2(\mathbb{Z})$. By {prf:ref}`prop-cusps-finite-index` the widths are then integers, and in each of the two groups the sum of the widths of the cusps, one from every class, is the index.

The translation $T_n$ belongs to $\Gamma(N)$ if and only if $N$ divides $n$. So $\infty$ has the width $N$, and since $\Gamma(N)$ is a normal subgroup of $\operatorname{PSL}_2(\mathbb{Z})$, the same holds for all other cusps. The number of cusps is therefore $[\operatorname{PSL}_2(\mathbb{Z}):\Gamma(N)]/N$. For $N=2$ the index is $6$, the order of $\operatorname{SL}_2(\mathbb{Z}/2\mathbb{Z})$. So $\Gamma(2)$ has three cusps, which are represented by $\infty$, $0$, and $1$.

Let $\gamma\in\operatorname{SL}_2(\mathbb{Z})$ have the first column $(a,c)$. The cusp $\gamma\infty=a/c$ has the scaling $\gamma^{-1}$, and
$$
\gamma\begin{pmatrix}1&n\\0&1\end{pmatrix}\gamma^{-1}=\begin{pmatrix}1-acn&a^2n\\-c^2n&1+acn\end{pmatrix}.
$$
So the width of $a/c$ for $\Gamma_0(N)$ is the smallest $n\ge1$ such that $N$ divides $c^2n$, that is, $N/\gcd(N,c^2)$. The cusp $\infty$ has the width $1$, and the cusp $0$ has the width $N$. If $N=p$ is a prime number, the index of $\Gamma_0(p)$ is $p+1$, the number of the points of the projective line over $\mathbb{Z}/p\mathbb{Z}$. So $\Gamma_0(p)$ has exactly two cusps, which are represented by $\infty$ and $0$.
:::

% history

The vertices at infinity of a fundamental polygon are in the memoir of Poincaré of 1882 on Fuchsian groups, which he had introduced in a note of 1881 {cite:p}`Poincare1881a`. For every cycle of such vertices he considers the substitution that generates the stabiliser of a vertex, and he remarks that it is parabolic or hyperbolic, since its fixed point is on the real axis (Section V of {cite}`Poincare1882`). In the hyperbolic case the images of the
polygon leave the inside of infinitely many circles uncovered (Section VIII of {cite}`Poincare1882`), so only the parabolic case occurs in {prf:ref}`thm-cusps-ideal-vertices`. This theorem is in the lecture notes of Katok (Theorem 14.6 and Corollary 14.7 of {cite}`Katok2010`).

A parabolic fixed point of a Fuchsian group has a horodisc in which two points are equivalent only if they are equivalent under its stabiliser. Petersson proved this in 1938 for the discrete groups that have every point of the real axis and the point $\infty$ as limit points. He showed that a parabolic fixed point is not a fixed point of a hyperbolic element, and that the numbers $|c|\ne0$, for the lower left entries $c$ of the matrices of the group, have a positive lower bound if $\infty$ is a cusp (pp. 33–34, Sätze 1 and 2, of {cite}`Petersson1938`).
The bound $|c|\ge1/|w|$ of {prf:ref}`thm-shimizu-lemma`(1) is Lemma 4 of a paper of Shimizu of 1963 on irreducible discrete groups of finite covolume that act on products of half-planes. His proof uses the sequence of the matrices $B_n$, as the proof on this page does, and in Lemma 5 he derives that suitable horodiscs at different cusps are disjoint {cite:p}`Shimizu1963`. Leutbecher carried both results over to complex matrices in 1967 (Lemmas 2.1 and 2.2 of {cite}`Leutbecher1967`). In 1974 Beardon and Maskit called the inequality $|c|\ge1$ for a group that contains $z\mapsto z+1$ well known, and referred to work of Leutbecher and of Kra. They used it to show that a horoball in three-dimensional hyperbolic space and its image under the group are equal or disjoint (p. 5, Lemma 1 of {cite}`BeardonMaskit1974`). Martin calls it the Shimizu–Leutbecher inequality, and presents Jørgensen's
inequality as its generalisation (Section 6.5.1 of {cite}`Martin2013`).

The width of a cusp and the coordinate $q$ are the tools with which the quotient of the half-plane is completed to a compact Riemann surface in the book of Diamond and Shurman on modular forms (Section 2.4 of {cite}`DiamondShurman2005`). The groups there are the congruence subgroups of the modular group.

% formalisation-note

The cusps of Fuchsian groups are formalised in Tau Ceti (the Tau Ceti contributors), in the folder `TauCeti/Analysis/Complex/Fuchsian`. Shimizu's lemma is in the file `Shimizu.lean`. The folder `Cusp` contains the scalings, the widths, the horodiscs, the coordinate, and the bound for the number of cusps. The comparison with the ideal vertices of a polygon is in the folder
`Polygon`, and the subgroups of finite index are treated in the folder `Compactification`. The widths for $\Gamma(N)$ and $\Gamma_0(N)$ are in the file `CongruenceSubgroups/Fuchsian.lean` of `TauCeti/NumberTheory/ModularForms`.
