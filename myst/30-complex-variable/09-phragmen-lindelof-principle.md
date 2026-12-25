(sec-phragmen-lindelof-principle)=
# The Phragmén–Lindelöf principle and the three lines theorem

The Phragmén–Lindelöf principle extends the maximum modulus principle to unbounded regions such as strips, sectors, and half-planes. A holomorphic function that is bounded by a constant on the boundary is bounded by the same constant inside, if it does not grow too fast at infinity. How fast it may grow depends on the width of the strip or on the angle of the sector. For instance, $e^z$ has absolute value $1$ on the imaginary axis and is unbounded on the right half-plane. By contrast, a holomorphic function $f$ that is bounded on the imaginary axis is bounded on the whole half-plane if $|f(z)|\le Ae^{B|z|^\beta}$ there with constants $A,B\ge0$ and $0\le\beta<1$. A refinement for strips is the three lines theorem, which is used in the interpolation of operators.

This page contains:

* the principle for a strip ({prf:ref}`thm-phragmen-lindelof-strip`), and an example showing that the growth condition is sharp ({prf:ref}`ex-phragmen-lindelof-sharp`);
* the principle for a sector ({prf:ref}`thm-phragmen-lindelof-sector`) and for a half-plane ({prf:ref}`thm-phragmen-lindelof-half-plane`), and a uniqueness theorem for functions that decay quickly on a half-line ({prf:ref}`thm-superexponential-decay-half-plane`);
* the three lines theorem ({prf:ref}`thm-three-lines`), the convexity of the logarithm of the supremum on vertical lines ({prf:ref}`cor-three-lines-convexity`), and the three circles theorem ({prf:ref}`cor-three-circles`).

**Conventions.** As on [](#sec-holomorphic-functions), $E$ is a complex Banach space with norm $\|\cdot\|$, and the main case is $E=\mathbb{C}$. A function on a closed set is called holomorphic on the interior of the set if its restriction to the interior is holomorphic. We write $x$ and $y$ for the real and the imaginary part of $z$.

## Strips

:::{prf:theorem} Phragmén–Lindelöf principle for a strip
:label: thm-phragmen-lindelof-strip

Let $a<b$, let $S=\{z\in\mathbb{C}:a\le\operatorname{Re}z\le b\}$, and let $f\colon S\to E$ be a continuous function that is holomorphic on the interior of $S$. Assume that

1. there is $C\ge0$ with $\|f(z)\|\le C$ for all $z$ with $\operatorname{Re}z=a$ or $\operatorname{Re}z=b$;
1. for all $z\in S$ we have $\|f(z)\|\le A\exp\bigl(Be^{\kappa|\operatorname{Im}z|}\bigr)$, where $A,B,\kappa\ge0$ are constants with $\kappa<\frac\pi{b-a}$.

Then $\|f(z)\|\le C$ for all $z\in S$.
:::

:::{prf:proof}
Let $m=\frac{a+b}2$, and let $\lambda$ be a number with $\kappa<\lambda<\frac\pi{b-a}$. For $z=x+iy$ let
$$
\cos(\lambda(z-m))=\tfrac12\bigl(e^{i\lambda(z-m)}+e^{-i\lambda(z-m)}\bigr).
$$
By {prf:ref}`prop-complex-exponential`(3) the real part of this number is
$$
\tfrac12\bigl(e^{-\lambda y}+e^{\lambda y}\bigr)\cos(\lambda(x-m))\ge\tfrac\delta2e^{\lambda|y|}\quad\text{with }\delta=\cos\bigl(\tfrac{\lambda(b-a)}2\bigr)>0,
$$
because $\lambda|x-m|\le\frac{\lambda(b-a)}2<\frac\pi2$ for $z\in S$ ({prf:ref}`prop-exponential-logarithm-powers`(4)–(6)). For $\varepsilon>0$ let $g_\varepsilon(z)=\exp(-\varepsilon\cos(\lambda(z-m)))f(z)$. This function is continuous on $S$ and holomorphic on the interior, and
$$
\|g_\varepsilon(z)\|\le\exp\bigl(-\tfrac{\varepsilon\delta}2e^{\lambda|y|}\bigr)\|f(z)\|\le A\exp\bigl(Be^{\kappa|y|}-\tfrac{\varepsilon\delta}2e^{\lambda|y|}\bigr).
$$
Since $\lambda>\kappa$, the right-hand side tends to $0$ as $|y|\to\infty$. Let $z\in S$ and $\eta>0$, and let $t>|\operatorname{Im}z|$ be so large that $\|g_\varepsilon\|\le\eta$ on the two sides $\operatorname{Im}z=\pm t$ of the rectangle $\{z\in S:|\operatorname{Im}z|\le t\}$. On the other two sides $\|g_\varepsilon\|\le\|f\|\le C$. By {prf:ref}`cor-maximum-modulus-boundary`(1) $\|g_\varepsilon(z)\|\le\max(C,\eta)$. As $\eta>0$ is arbitrary, $\|g_\varepsilon(z)\|\le C$. For $\varepsilon\to0$ we have $g_\varepsilon(z)\to f(z)$, and the claim follows.
:::

In particular a function that satisfies (2) and is $0$ on the boundary of the strip is $0$ on the strip. It is enough to assume (2) for $|\operatorname{Im}z|\ge t_0$, because $f$ is bounded on the rest of the strip. The theorem for a horizontal strip $a\le\operatorname{Im}z\le b$, with $|\operatorname{Re}z|$ in the growth condition, follows if one replaces $f(z)$ by $f(iz)$.

:::{prf:example} The growth condition is sharp
:label: ex-phragmen-lindelof-sharp

Let $a=-\frac\pi2$ and $b=\frac\pi2$, so that $\frac\pi{b-a}=1$, and let $f(z)=\exp(\cos z)$ with $\cos z=\frac12(e^{iz}+e^{-iz})$. For $z=\pm\frac\pi2+iy$ the number $\cos z=\mp i\sinh y$ is purely imaginary, so $|f(z)|=1$ on the boundary of the strip. But $f(iy)=\exp(\cosh y)$ is unbounded. Here $|f(z)|\le\exp(e^{|\operatorname{Im}z|})$, which is condition (2) of {prf:ref}`thm-phragmen-lindelof-strip` with $\kappa=1=\frac\pi{b-a}$. So in this condition $\kappa=\frac\pi{b-a}$ cannot be allowed.
:::

## Sectors and half-planes

:::{prf:theorem} Phragmén–Lindelöf principle for a sector
:label: thm-phragmen-lindelof-sector

Let $\alpha>\frac12$, and let $S_\alpha=\{0\}\cup\{re^{i\theta}:r>0,\ |\theta|\le\frac\pi{2\alpha}\}$ be the closed sector with vertex $0$ and opening angle $\frac\pi\alpha<2\pi$ that is symmetric about the positive real half-line. Its boundary consists of the numbers $re^{i\theta}$ with $r\ge0$ and $\theta=\pm\frac\pi{2\alpha}$. Let $f\colon S_\alpha\to E$ be a continuous function that is holomorphic on the interior of $S_\alpha$. Assume that $\|f(z)\|\le C$ for all $z$ on the boundary of $S_\alpha$, and that there are constants $A,B,\beta\ge0$ with $\beta<\alpha$ and
$$
\|f(z)\|\le A\exp(B|z|^\beta)\qquad\text{for all }z\in S_\alpha.
$$
Then $\|f(z)\|\le C$ for all $z\in S_\alpha$.
:::

:::{prf:proof}
Let $S=\{w\in\mathbb{C}:|\operatorname{Re}w|\le\frac\pi{2\alpha}\}$, a strip of width $\frac\pi\alpha$, and let $g(w)=f(e^{iw})$ for $w\in S$. For $w=\theta+iy$ we have $e^{iw}=e^{-y}e^{i\theta}$. So $w\mapsto e^{iw}$ maps $S$ onto $S_\alpha\setminus\{0\}$, the boundary of $S$ into the boundary of $S_\alpha$, and the interior of $S$ into the interior of $S_\alpha$. Hence $g$ is continuous on $S$ and holomorphic on the interior, $\|g\|\le C$ on the boundary, and
$$
\|g(w)\|\le A\exp(Be^{-\beta y})\le A\exp(Be^{\beta|\operatorname{Im}w|}).
$$
Since $\beta<\alpha=\pi/\frac\pi\alpha$, {prf:ref}`thm-phragmen-lindelof-strip` gives $\|g\|\le C$ on $S$, that is, $\|f\|\le C$ on $S_\alpha\setminus\{0\}$. The point $0$ belongs to the boundary.
:::

For $\alpha=1$ the sector is the closed right half-plane. By a rotation and a translation the theorem holds for every closed sector with opening angle $\frac\pi\alpha$ and any vertex. A quadrant is the case $\alpha=2$. As in the theorem for strips, it is enough to assume the growth condition for large $|z|$. The function $\exp(z^\alpha)$, where $z^\alpha=r^\alpha e^{i\alpha\theta}$ for $z=re^{i\theta}$, has absolute value $1$ on the boundary of $S_\alpha$ and is unbounded on the positive half-line. So $\beta=\alpha$ cannot be allowed.

:::{prf:theorem} Phragmén–Lindelöf principle for a half-plane
:label: thm-phragmen-lindelof-half-plane

Let $H=\{z\in\mathbb{C}:\operatorname{Re}z\ge0\}$, and let $f\colon H\to E$ be a continuous function that is holomorphic on the interior of $H$. Assume that

1. $\|f(iy)\|\le C$ for all $y\in\mathbb{R}$;
1. $f$ is bounded on the half-line $[0,\infty)$;
1. there are constants $A,B,\beta\ge0$ with $\beta<2$ and $\|f(z)\|\le A\exp(B|z|^\beta)$ for all $z\in H$.

Then $\|f(z)\|\le C$ for all $z\in H$.
:::

:::{prf:proof}
Let $M$ be the supremum of $\|f\|$ on $[0,\infty)$. The half-plane $H$ is the union of two closed quadrants, on whose boundaries $\|f\|\le\max(C,M)$. {prf:ref}`thm-phragmen-lindelof-sector` with $\alpha=2$, after a rotation, gives $\|f\|\le\max(C,M)$ on both quadrants, and hence on $H$. So $f$ satisfies the growth condition of {prf:ref}`thm-phragmen-lindelof-sector` for $\alpha=1$ with $\beta=0$. Since $\|f\|\le C$ on the boundary of $H=S_1$, we get $\|f\|\le C$ on $H$.
:::

:::{prf:theorem} Functions with fast decay on a half-line
:label: thm-superexponential-decay-half-plane

Let $H=\{z\in\mathbb{C}:\operatorname{Re}z\ge0\}$, and let $f\colon H\to E$ be a continuous function that is holomorphic on the interior of $H$. Assume that $f$ is bounded on the imaginary axis, that $\|f(z)\|\le A\exp(B|z|^\beta)$ for all $z\in H$ with constants $A,B,\beta\ge0$ and $\beta<2$, and that $e^{nx}\|f(x)\|\to0$ as $x\to\infty$ along the real numbers, for every $n\ge1$. Then $f=0$.
:::

:::{prf:proof}
Let $\|f(iy)\|\le C$ for all $y\in\mathbb{R}$. For $n\ge1$ let $g_n(z)=e^{nz}f(z)$. Then $\|g_n(iy)\|=\|f(iy)\|\le C$ for all real $y$. The function $g_n$ is bounded on $[0,\infty)$, because it is continuous and tends to $0$ at infinity. With $\beta'=\max(\beta,1)<2$ we have
$$
\|g_n(z)\|\le A\exp(n|z|+B|z|^\beta)\le Ae^{n+B}\exp\bigl((n+B)|z|^{\beta'}\bigr)\qquad\text{for }z\in H,
$$
because $|z|\le1+|z|^{\beta'}$ and $|z|^\beta\le1+|z|^{\beta'}$. By {prf:ref}`thm-phragmen-lindelof-half-plane` $\|g_n(z)\|\le C$ for all $z\in H$, that is, $\|f(z)\|\le Ce^{-n\operatorname{Re}z}$. For $\operatorname{Re}z>0$ and $n\to\infty$ this gives $f(z)=0$, and $f=0$ on the imaginary axis by continuity.
:::

The condition on the decay is needed for all $n$: for $N\ge1$ the function $e^{-(N+1)z}$ is bounded on $H$, it satisfies the condition for $n\le N$, and it is not $0$.

## The three lines theorem

:::{prf:theorem} Hadamard three lines theorem
:label: thm-three-lines

Let $a<b$, let $S=\{z\in\mathbb{C}:a\le\operatorname{Re}z\le b\}$, and let $f\colon S\to E$ be a bounded continuous function that is holomorphic on the interior of $S$. Let $M_a,M_b\ge0$ with $\|f(z)\|\le M_a$ if $\operatorname{Re}z=a$, and $\|f(z)\|\le M_b$ if $\operatorname{Re}z=b$. Then for $a<\operatorname{Re}z<b$
$$
\|f(z)\|\le M_a^{1-t}M_b^t,\qquad\text{where }t=\frac{\operatorname{Re}z-a}{b-a}.
$$
:::

:::{prf:proof}
Assume first that $M_a$ and $M_b$ are positive. Let $\tau(z)=\frac{z-a}{b-a}$ and
$$
g(z)=\exp\bigl(-(1-\tau(z))\log M_a-\tau(z)\log M_b\bigr)f(z).
$$
By {prf:ref}`prop-complex-exponential`(3) the exponential factor has absolute value $M_a^{-(1-t)}M_b^{-t}$ with $t=\operatorname{Re}\tau(z)\in[0,1]$. So $g$ is bounded on $S$, and $\|g\|\le1$ on the boundary. By {prf:ref}`thm-phragmen-lindelof-strip` with $\kappa=0$ we have $\|g\|\le1$ on $S$, and this is the claim. If $M_a$ or $M_b$ is $0$, we apply this to $M_a+\eta$ and $M_b+\eta$ for $\eta>0$ and let $\eta\to0$.
:::

If one of the numbers $M_a$ and $M_b$ is $0$, then the theorem says that $f=0$. The assumption that $f$ is bounded can be replaced by condition (2) of {prf:ref}`thm-phragmen-lindelof-strip`, with the same proof.

:::{prf:corollary} Convexity on vertical lines
:label: cor-three-lines-convexity

Let $a<b$, let $S=\{z\in\mathbb{C}:a\le\operatorname{Re}z\le b\}$, let $f\colon S\to E$ be a bounded continuous function that is holomorphic on the interior of $S$, and let $M(x)=\sup_{y\in\mathbb{R}}\|f(x+iy)\|$ for $a\le x\le b$. Then for $a\le x_0<x_1\le b$ and $0<t<1$
$$
M\bigl((1-t)x_0+tx_1\bigr)\le M(x_0)^{1-t}M(x_1)^t.
$$
So if $f$ is not identically $0$, then $M(x)>0$ for all $x\in[a,b]$, and $\log M$ is a convex function on $[a,b]$ ({prf:ref}`def-convex-functional`).
:::

:::{prf:proof}
The inequality is {prf:ref}`thm-three-lines` for the strip $x_0\le\operatorname{Re}z\le x_1$. Let $M(x)=0$ for some $x\in[a,b]$. The inequality with $x$ as one end shows that $M=0$ on $(a,b)$, and $f=0$ on $S$ by continuity. If $f\ne0$, then the logarithm of the inequality says that $\log M$ is convex.
:::

:::{prf:corollary} Hadamard three circles theorem
:label: cor-three-circles

Let $0<r<R$, and let $f\colon\{z\in\mathbb{C}:r\le|z|\le R\}\to E$ be a continuous function that is holomorphic on the open annulus $\{z:r<|z|<R\}$. For $r\le\varrho\le R$ let $M(\varrho)=\max_{|z|=\varrho}\|f(z)\|$. Then for $r<\varrho<R$
$$
M(\varrho)\le M(r)^{1-t}M(R)^t,\qquad\text{where }t=\frac{\log(\varrho/r)}{\log(R/r)}.
$$
So if $f$ is not identically $0$, then $\log M(\varrho)$ is a convex function of $\log\varrho$.
:::

:::{prf:proof}
The function $g(w)=f(e^w)$ is continuous and bounded on the strip $\log r\le\operatorname{Re}w\le\log R$ and holomorphic on its interior. By {prf:ref}`prop-complex-exponential` the map $w\mapsto e^w$ maps the line $\operatorname{Re}w=\log\varrho$ onto the circle $|z|=\varrho$, so $M(\varrho)$ is the supremum of $\|g\|$ on this line. The claims follow from {prf:ref}`thm-three-lines` and {prf:ref}`cor-three-lines-convexity` for $g$.
:::

% history

Phragmén and Lindelöf published the principle in 1908, as an extension of a classical principle of
analysis: if the absolute value of a regular function has an upper bound on the contour of a
region, then the same bound holds inside (p. 381 of {cite}`PhragmenLindelof1908`). They begin with
an abstract form of the principle, in which the function is multiplied by small powers of an
auxiliary function without zeros, and this is also the idea of the proof of
{prf:ref}`thm-phragmen-lindelof-strip`. Then they treat angles, and they obtain strips from angles
by the logarithm (Sections 4–6 of {cite}`PhragmenLindelof1908`). Here the order is reversed, as in
Mathlib. Dividing an angle by its middle half-line, as in the proof of
{prf:ref}`thm-phragmen-lindelof-half-plane`, is also an idea of their paper (pp. 386–387 of
{cite}`PhragmenLindelof1908`). They quote an earlier paper of Phragmén that extends a classical
theorem of the theory of functions.

According to Cartwright, Hadamard stated the three circles theorem in a note on entire functions
of 1896, and he does not seem to have thought a proof necessary until others had given theirs (p.
733 of {cite}`Cartwright1965`). Landau reports in 1916 that Blumenthal and Faber found it again
independently, and that Hadamard published his proof later, in a text of 1912 (pp. 14 and 105 of
{cite}`Landau1916`). Landau states the inequality for three circles and remarks that it expresses
the convexity of $\log M(\varrho)$ as a function of $\log\varrho$. He proves it by applying the
maximum modulus principle to the functions $z^\alpha f(z)$ with a real number $\alpha$ (§21, pp.
76–77 of {cite}`Landau1916`).

Tao calls the theorem for a strip Lindelöf's theorem, and he proves it under a condition on the
growth like the one of {prf:ref}`thm-phragmen-lindelof-strip` (Section 1.11 of {cite}`Tao2010`).
Cwikel names Hadamard for the three circles theorem and Doetsch for its variant for three lines
(p. 11 of {cite}`Cwikel2014`). In these lecture notes, which are on arXiv and have not been
refereed, he proves the three lines theorem with the auxiliary function $e^{\varepsilon z^2}$, for
functions with at most linear growth, and he uses it for the complex interpolation spaces of
Calderón.

% formalisation-note

The Phragmén–Lindelöf principle is formalised in Mathlib by Yury Kudryashov, in the file `Mathlib/Analysis/Complex/PhragmenLindelof.lean`, for strips, the four quadrants, and the right half-plane. The three lines theorem is in the file `Mathlib/Analysis/Complex/Hadamard.lean` by Xavier Généreux. Sectors with an arbitrary angle are not part of these files. The three circles theorem was not found in Mathlib, but it is in Tau Ceti, in the file `TauCeti/Analysis/Complex/Annulus/ThreeCircles.lean` by the Tau Ceti contributors. The growth conditions of Mathlib are stated with filters, and they concern only the points of the region that are far from the origin.
