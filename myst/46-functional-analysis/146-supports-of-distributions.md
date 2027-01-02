(sec-supports-of-distributions)=
# Supports of distributions

A distribution has no values at points, but it can be restricted to open sets, and it is determined by its restrictions to the members of an open cover. The support of a distribution is the complement of the largest open set on which it is $0$, and the singular support is the complement of the largest open set on which it is a smooth function. A distribution with compact support has finite order, and it can be applied to all smooth functions. If the support is one point, the distribution is a finite linear combination of derivatives of the Dirac distribution at this point.

For example, the function $|x|$ on $\mathbb{R}$ has the support $\mathbb{R}$ and the singular support $\{0\}$. Its second derivative is $2\delta$, and both the support and the singular support of $2\delta$ are $\{0\}$.

This page contains the following statements.

* {prf:ref}`def-restriction-distribution`: the restriction of a distribution to an open subset.
* {prf:ref}`thm-gluing-distributions`: distributions are determined by their restrictions to the members of an open cover, and they can be glued.
* {prf:ref}`def-support-distribution`: the support of a distribution.
* {prf:ref}`prop-support-distribution`: supports of sums, derivatives, products, and functions.
* {prf:ref}`ex-values-on-support`: values on the support, and a distribution that cannot be extended.
* {prf:ref}`thm-distributions-compact-support`: distributions with compact support and the space of all smooth functions.
* {prf:ref}`thm-distributions-supported-at-point`: distributions whose support is a point.
* {prf:ref}`def-singular-support`: the singular support.
* {prf:ref}`prop-singular-support`: properties of the singular support.

**Conventions.** The conventions of [](#sec-test-functions) and [](#sec-distributions) are in force. So $\Omega\subseteq\mathbb{R}^n$ is open, $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, $\mathcal{D}(\Omega)$ is the space of the test functions on $\Omega$, and $u_f$ is the distribution of a locally integrable function $f$. The support of a function on $\Omega$ is a closed subset of $\Omega$. The letters $k$ and $N$ denote integers that are at least $0$.

## Restriction and gluing

:::{prf:definition} Restriction of a distribution
:label: def-restriction-distribution

Let $\Omega'\subseteq\Omega$ be open and $u\in\mathcal{D}'(\Omega)$. The *restriction* $u|_{\Omega'}$ is the distribution on $\Omega'$ with $u|_{\Omega'}(\varphi)=u(\varphi)$ for $\varphi\in\mathcal{D}(\Omega')$, where $\varphi$ is extended by $0$ to $\Omega$. Two distributions $u$ and $v$ on $\Omega$ are *equal on* $\Omega'$ if $u|_{\Omega'}=v|_{\Omega'}$, and $u$ *vanishes on* $\Omega'$ if $u|_{\Omega'}=0$.
:::

By {prf:ref}`prop-operations-test-functions`(1) this is a distribution, and $u\mapsto u|_{\Omega'}$ is a continuous linear map $\mathcal{D}'(\Omega)\to\mathcal{D}'(\Omega')$, because the extension by $0$ maps bounded sets to bounded sets. For $\Omega''\subseteq\Omega'$ we have $(u|_{\Omega'})|_{\Omega''}=u|_{\Omega''}$. From the definitions it is clear that $(\partial^\alpha u)|_{\Omega'}=\partial^\alpha(u|_{\Omega'})$, that $(au)|_{\Omega'}=a|_{\Omega'}\,u|_{\Omega'}$ for smooth functions $a$ on $\Omega$, and that the restriction of $u_f$ is the distribution of the function $f|_{\Omega'}$.

:::{prf:theorem} Locality and gluing
:label: thm-gluing-distributions

Let $\Omega$ be the union of a family $(\Omega_i)_{i\in I}$ of open sets.

1. If $u,v\in\mathcal{D}'(\Omega)$ are equal on $\Omega_i$ for every $i\in I$, then $u=v$.
1. If $u$ is a linear functional on $\mathcal{D}(\Omega)$ whose restriction to $\mathcal{D}(\Omega_i)$ is continuous for every $i\in I$, then $u$ is a distribution on $\Omega$.
1. For every $i\in I$ let $u_i$ be a distribution on $\Omega_i$, such that $u_i$ and $u_j$ are equal on $\Omega_i\cap\Omega_j$ for all $i,j\in I$. There is exactly one distribution $u$ on $\Omega$ with $u|_{\Omega_i}=u_i$ for all $i\in I$.

:::

:::{prf:proof}
Let $K\subseteq\Omega$ be compact. By {prf:ref}`thm-decomposition-test-functions` there are indices $i_1,\dots,i_r$ and smooth functions $\chi_1,\dots,\chi_r$ such that $\operatorname{supp}\chi_k$ is a compact subset of $\Omega_{i_k}$ and $\varphi=\sum_k\chi_k\varphi$ for all $\varphi\in\mathcal{D}_K$. Here $\chi_k\varphi\in\mathcal{D}(\Omega_{i_k})$. We call this a decomposition for $K$.

(1) For $\varphi\in\mathcal{D}_K$ we have $u(\varphi)=\sum_ku(\chi_k\varphi)=\sum_kv(\chi_k\varphi)=v(\varphi)$.

(2) The map $\varphi\mapsto\chi_k\varphi$ is continuous from $\mathcal{D}_K$ to $\mathcal{D}(\Omega_{i_k})$. As $u(\varphi)=\sum_ku(\chi_k\varphi)$, the restriction of $u$ to $\mathcal{D}_K$ is continuous. This holds for all $K$, so $u$ is continuous ({prf:ref}`thm-continuity-test-functions`(4)).

(3) By (1) there is at most one such $u$. For $\varphi\in\mathcal{D}(\Omega)$ we choose a decomposition for a compact set $K$ with $\varphi\in\mathcal{D}_K$ and let $u(\varphi)=\sum_ku_{i_k}(\chi_k\varphi)$. This number does not depend on the choice. For let $\chi_1',\dots,\chi_s'$, with the indices $j_1,\dots,j_s$, be a decomposition for a compact set $K'$ with $\varphi\in\mathcal{D}_{K'}$. The support of $\chi_k\chi_l'\varphi$ is contained in $\Omega_{i_k}\cap\Omega_{j_l}$, and so
$$
\sum_ku_{i_k}(\chi_k\varphi)=\sum_{k,l}u_{i_k}(\chi_k\chi_l'\varphi)=\sum_{k,l}u_{j_l}(\chi_k\chi_l'\varphi)=\sum_lu_{j_l}(\chi_l'\varphi).
$$
Two test functions belong to a common space $\mathcal{D}_K$, and with one decomposition for both we see that $u$ is linear. Let $i\in I$ and $\varphi\in\mathcal{D}(\Omega_i)$. By {prf:ref}`thm-decomposition-test-functions`(3) there is a decomposition for $\operatorname{supp}\varphi$ that consists of one function $\chi$ with compact support in $\Omega_i$, and hence $u(\varphi)=u_i(\chi\varphi)=u_i(\varphi)$. So $u$ extends the functionals $u_i$, and by (2) it is a distribution.
:::

## The support of a distribution

:::{prf:definition} Support of a distribution
:label: def-support-distribution

Let $u\in\mathcal{D}'(\Omega)$. The union $W$ of all open subsets of $\Omega$ on which $u$ vanishes is the largest open set on which $u$ vanishes, by {prf:ref}`thm-gluing-distributions`(1). The *support* of $u$ is the set $\operatorname{supp}u=\Omega\setminus W$.
:::

So a point $x\in\Omega$ belongs to $\operatorname{supp}u$ if and only if for every neighbourhood $U$ of $x$ there is a test function $\varphi$ with support in $U$ and $u(\varphi)\ne0$.

:::{prf:proposition} Properties of the support
:label: prop-support-distribution

Let $u,v\in\mathcal{D}'(\Omega)$.

1. The support of $u$ is closed in $\Omega$, and it is empty if and only if $u=0$. If $\varphi\in\mathcal{D}(\Omega)$ and $\operatorname{supp}\varphi\cap\operatorname{supp}u=\emptyset$, then $u(\varphi)=0$. If $\varphi,\psi\in\mathcal{D}(\Omega)$ are equal on a neighbourhood of $\operatorname{supp}u$, then $u(\varphi)=u(\psi)$.
1. We have $\operatorname{supp}(u+v)\subseteq\operatorname{supp}u\cup\operatorname{supp}v$ and $\operatorname{supp}\partial^\alpha u\subseteq\operatorname{supp}u$ for every multi-index $\alpha$. For every smooth function $a$ on $\Omega$ we have $\operatorname{supp}(au)\subseteq\operatorname{supp}a\cap\operatorname{supp}u$.
1. Let $f$ be a locally integrable function on $\Omega$. Then $\operatorname{supp}u_f$ is the complement in $\Omega$ of the largest open set on which $f$ is $0$ almost everywhere. If $f$ is continuous, then $\operatorname{supp}u_f=\operatorname{supp}f$.
1. For $a\in\Omega$ and every multi-index $\alpha$ we have $\operatorname{supp}\partial^\alpha\delta_a=\{a\}$.

:::

:::{prf:proof}
(1) The first claim holds by definition. If the supports of $\varphi$ and $u$ are disjoint, then $\varphi$ is a test function on $\Omega\setminus\operatorname{supp}u$, and $u$ vanishes there. If $\varphi=\psi$ on a neighbourhood of $\operatorname{supp}u$, this applies to $\varphi-\psi$.

(2) If $u$ and $v$ vanish on an open set $\Omega'$, then so do $u+v$, $\partial^\alpha u$, and $au$. If $a=0$ on $\Omega'$, then $au$ vanishes on $\Omega'$.

(3) By {prf:ref}`thm-locally-integrable-distributions`(2) $u_f$ vanishes on an open set $\Omega'$ if and only if $f=0$ almost everywhere on $\Omega'$. If $f$ is continuous, this means that $f=0$ on $\Omega'$, because nonempty open sets do not have measure $0$.

(4) By definition $\partial^\alpha\delta_a$ vanishes on $\Omega\setminus\{a\}$. It is not $0$ by {prf:ref}`ex-dirac-distribution`(2).
:::

:::{prf:example} Values on the support, and extension
:label: ex-values-on-support

1. Let $\varphi$ be a test function on $\mathbb{R}$ with $\varphi(x)=x$ for $|x|\le1$. Then $\varphi=0$ on the support $\{0\}$ of $\delta'$, but $\delta'(\varphi)=-1$. So in {prf:ref}`prop-support-distribution`(1) it does not suffice that $\varphi$ and $\psi$ are equal on $\operatorname{supp}u$.
1. The distribution $u(\varphi)=\sum_{j=1}^\infty\varphi^{(j)}(1/j)$ on $(0,\infty)$ of {prf:ref}`ex-dirac-distribution`(3) is not the restriction of a distribution on $\mathbb{R}$. For a distribution $v$ on $\mathbb{R}$ there are $N$ and $C$ with $|v(\varphi)|\le C\,\|\varphi\|_{C^N}$ for all test functions $\varphi$ with support in $[0,2]$. But $u$ does not satisfy such an estimate for the test functions with support in a small neighbourhood of $1/(N+1)$.

:::

## Distributions with compact support

We give the space $C^\infty(\Omega)$ of the smooth functions $\Omega\to\mathbb{F}$ the topology that is defined by the seminorms
$$
\|f\|_{K,N}=\max_{|\alpha|\le N}\,\sup_{x\in K}|\partial^\alpha f(x)|,
$$
where $K$ runs through the compact subsets of $\Omega$ and $N$ through the integers $N\ge0$. The inclusion of $\mathcal{D}(\Omega)$ in $C^\infty(\Omega)$ is continuous.

:::{prf:theorem} Distributions with compact support
:label: thm-distributions-compact-support

1. Let $u$ be a distribution on $\Omega$ whose support is compact, and let $L\subseteq\Omega$ be a compact neighbourhood of $\operatorname{supp}u$. There are $N$ and $C$ with $|u(\varphi)|\le C\,\|\varphi\|_{L,N}$ for all $\varphi\in\mathcal{D}(\Omega)$. In particular $u$ has finite order.
1. Every distribution $u$ on $\Omega$ with compact support has a unique extension to a continuous linear functional on $C^\infty(\Omega)$. The extension maps $f$ to $u(\chi f)$, where $\chi$ is any test function on $\Omega$ that is equal to $1$ on a neighbourhood of $\operatorname{supp}u$.
1. The restriction of functionals to $\mathcal{D}(\Omega)$ is a bijection from the set of the continuous linear functionals on $C^\infty(\Omega)$ onto the set of the distributions on $\Omega$ with compact support.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-decomposition-test-functions`(3) there is a test function $\chi$ whose support is contained in the interior of $L$ and that is equal to $1$ on a neighbourhood of $\operatorname{supp}u$. By {prf:ref}`prop-support-distribution`(1) $u(\varphi)=u(\chi\varphi)$ for all $\varphi\in\mathcal{D}(\Omega)$. There are $N$ and $C'$ with $|u(\psi)|\le C'\,\|\psi\|_{C^N}$ for $\psi\in\mathcal{D}_L$, and $\|\chi\varphi\|_{C^N}\le C''\,\|\varphi\|_{L,N}$ by the Leibniz rule.

(2) For $\chi$ as in the statement the functional $f\mapsto u(\chi f)$ is continuous on $C^\infty(\Omega)$, because $|u(\chi f)|\le C\,\|f\|_{K,N}$ with $K=\operatorname{supp}\chi$ and suitable numbers $C$ and $N$, by the same estimates. By {prf:ref}`prop-support-distribution`(1) it extends $u$. To show the uniqueness, we prove that $\mathcal{D}(\Omega)$ is dense in $C^\infty(\Omega)$. Let $K_1\subseteq K_2\subseteq\cdots$ be an exhaustion of $\Omega$ by compact sets ({prf:ref}`thm-locally-compact-sigma-compact`), and let $\chi_j$ be a test function on $\Omega$ that is equal to $1$ on a neighbourhood of $K_j$. For $f\in C^\infty(\Omega)$ and every compact set $K\subseteq\Omega$ we have $\|\chi_jf-f\|_{K,N}=0$ as soon as $K\subseteq K_j$. So $\chi_jf\to f$.

(3) Let $v$ be a continuous linear functional on $C^\infty(\Omega)$. By {prf:ref}`prop-seminorm-continuity`(3) there are a compact set $K$ and numbers $N$ and $C$ with $|v(f)|\le C\,\|f\|_{K,N}$. For $\varphi\in\mathcal{D}(\Omega)$ this is at most $C\,\|\varphi\|_{C^N}$, so the restriction $u$ of $v$ to $\mathcal{D}(\Omega)$ is a distribution. If the support of $\varphi$ is disjoint from $K$, then $u(\varphi)=0$. Hence $\operatorname{supp}u\subseteq K$, and $\operatorname{supp}u$ is compact. By (2) every distribution with compact support is obtained in this way from exactly one functional.
:::

We denote the extension in (2) by $u$ too, and write $u(f)$ for $f\in C^\infty(\Omega)$. If $\Omega$ is contained in an open set $\Omega_1$, the formula $\varphi\mapsto u(\varphi|_\Omega)$ defines a distribution on $\Omega_1$ that has the same support as $u$ and whose restriction to $\Omega$ is $u$.

:::{prf:theorem} Distributions with support in a point
:label: thm-distributions-supported-at-point

Let $a\in\Omega$ and $u\in\mathcal{D}'(\Omega)$. Then $\operatorname{supp}u\subseteq\{a\}$ if and only if there are $N$ and numbers $c_\alpha\in\mathbb{F}$ with
$$
u=\sum_{|\alpha|\le N}c_\alpha\,\partial^\alpha\delta_a.
$$
In this case $u$ has finite order, one can take the order of $u$ for $N$, and the numbers $c_\alpha$ are uniquely determined: $c_\alpha=\frac{(-1)^{|\alpha|}}{\alpha!}\,u((x-a)^\alpha)$.
:::

:::{prf:proof}
If $u$ is such a sum, then $\operatorname{supp}u\subseteq\{a\}$ by {prf:ref}`prop-support-distribution`. The value of $\partial^\alpha\delta_a$ at the smooth function $(x-a)^\beta$ is $(-1)^{|\alpha|}\alpha!$ for $\beta=\alpha$, and it is $0$ for $\beta\ne\alpha$. This proves the formula for $c_\alpha$.

Let $\operatorname{supp}u\subseteq\{a\}$. By {prf:ref}`thm-distributions-compact-support`(1) $u$ has finite order. Let $N$ be this order. We can assume that $a=0$. Let $r>0$ be such that the closed ball $L$ with centre $0$ and radius $r$ is contained in $\Omega$. There is $C$ with $|u(\psi)|\le C\,\|\psi\|_{C^N}$ for $\psi\in\mathcal{D}_L$.

First let $\varphi\in\mathcal{D}(\Omega)$ be a function with $\partial^\alpha\varphi(0)=0$ for all $|\alpha|\le N$. We show that $u(\varphi)=0$. Let $|\alpha|\le N$. The derivatives of the function $t\mapsto\partial^\alpha\varphi(tx)$ of the orders $0,\dots,N-|\alpha|$ are $0$ at $t=0$, and its derivative of order $N-|\alpha|+1$ is bounded on $[0,1]$ by $C'\,|x|^{N-|\alpha|+1}$ for $x\in L$, with a number $C'$ that does not depend on $x$. By {prf:ref}`thm-taylor-bound`(1)
$$
|\partial^\alpha\varphi(x)|\le C'\,|x|^{N+1-|\alpha|}\qquad(x\in L,\ |\alpha|\le N).
$$
Let $\chi$ be a smooth function on $\mathbb{R}^n$ that is equal to $1$ for $|x|\le\frac12$ and to $0$ for $|x|\ge1$ ({prf:ref}`lem-smooth-step-function`). For $0<\varepsilon\le\min(1,r)$ let $\chi_\varepsilon(x)=\chi(x/\varepsilon)$. Then $u(\varphi)=u(\chi_\varepsilon\varphi)$ by {prf:ref}`prop-support-distribution`(1). For $|\alpha|\le N$ the derivative $\partial^\alpha(\chi_\varepsilon\varphi)$ is a linear combination of the products $\varepsilon^{-|\beta|}(\partial^\beta\chi)(x/\varepsilon)\,\partial^{\alpha-\beta}\varphi(x)$ with $\beta\le\alpha$. These vanish for $|x|\ge\varepsilon$, and for $|x|\le\varepsilon$ they are bounded by a multiple of $\varepsilon^{-|\beta|}\varepsilon^{N+1-|\alpha|+|\beta|}\le\varepsilon$. Hence $|u(\varphi)|=|u(\chi_\varepsilon\varphi)|\le C\,\|\chi_\varepsilon\varphi\|_{C^N}\le C''\varepsilon$ with a number $C''$ that does not depend on $\varepsilon$, and so $u(\varphi)=0$.

Now let $\varphi\in\mathcal{D}(\Omega)$ be arbitrary, and let $\zeta\in\mathcal{D}(\Omega)$ be equal to $1$ on a neighbourhood of $0$. The function $\varphi-\zeta\sum_{|\alpha|\le N}\frac{\partial^\alpha\varphi(0)}{\alpha!}x^\alpha$ satisfies the condition above. Therefore
$$
u(\varphi)=\sum_{|\alpha|\le N}\frac{\partial^\alpha\varphi(0)}{\alpha!}\,u(\zeta x^\alpha)=\sum_{|\alpha|\le N}c_\alpha\,(\partial^\alpha\delta_0)(\varphi)\qquad\text{with}\quad c_\alpha=\frac{(-1)^{|\alpha|}}{\alpha!}\,u(\zeta x^\alpha),
$$
because $(\partial^\alpha\delta_0)(\varphi)=(-1)^{|\alpha|}\,\partial^\alpha\varphi(0)$.
:::

## The singular support

:::{prf:definition} Singular support
:label: def-singular-support

Let $u\in\mathcal{D}'(\Omega)$. The *singular support* $\operatorname{sing\,supp}u$ is the set of the points $x\in\Omega$ that do not have an open neighbourhood $\Omega'\subseteq\Omega$ on which $u$ is a smooth function, that is, for which $u|_{\Omega'}=u_f$ for some $f\in C^\infty(\Omega')$.
:::

:::{prf:proposition} Properties of the singular support
:label: prop-singular-support

Let $u,v\in\mathcal{D}'(\Omega)$.

1. The singular support of $u$ is closed in $\Omega$ and contained in $\operatorname{supp}u$. There is a smooth function $f$ on $\Omega\setminus\operatorname{sing\,supp}u$ such that $u$ is equal to $u_f$ on this set. In particular $\operatorname{sing\,supp}u=\emptyset$ if and only if $u$ is a smooth function on $\Omega$.
1. We have $\operatorname{sing\,supp}(u+v)\subseteq\operatorname{sing\,supp}u\cup\operatorname{sing\,supp}v$ and $\operatorname{sing\,supp}\partial^\alpha u\subseteq\operatorname{sing\,supp}u$ for every multi-index $\alpha$. For every smooth function $a$ on $\Omega$ we have $\operatorname{sing\,supp}(au)\subseteq\operatorname{supp}a\cap\operatorname{sing\,supp}u$, and $\operatorname{sing\,supp}(au)=\operatorname{sing\,supp}u$ if $a$ has no zeros.
1. For $a\in\Omega$ we have $\operatorname{sing\,supp}\delta_a=\{a\}$.

:::

:::{prf:proof}
(1) By definition the complement of the singular support is open. If $x\notin\operatorname{supp}u$, then $u$ is the function $0$ on a neighbourhood of $x$. Let $(\Omega_i)$ be the family of all open subsets of $\Omega$ on which $u$ is a smooth function $f_i$. Their union is $\Omega\setminus\operatorname{sing\,supp}u$. On $\Omega_i\cap\Omega_j$ the functions $f_i$ and $f_j$ are equal almost everywhere by {prf:ref}`thm-locally-integrable-distributions`(2), and so they are equal, because they are continuous. Therefore there is a smooth function $f$ on the union with $f=f_i$ on $\Omega_i$ for all $i$. By {prf:ref}`thm-gluing-distributions`(1) $u$ is equal to $u_f$ on the union.

(2) If $u=u_f$ and $v=u_g$ on an open set, with smooth functions $f$ and $g$, then $u+v$, $\partial^\alpha u$, and $au$ are the smooth functions $f+g$, $\partial^\alpha f$, and $af$ there ({prf:ref}`prop-operations-distributions`(4)). On $\Omega\setminus\operatorname{supp}a$ the distribution $au$ is $0$. If $a$ has no zeros, then $u=a^{-1}(au)$, and we get the other inclusion.

(3) By (1) and {prf:ref}`prop-support-distribution`(4) the singular support is contained in $\{a\}$. It is not empty, because $\delta_a$ is not a function ({prf:ref}`ex-dirac-distribution`(1)).
:::

The inclusion for derivatives in (2) can be strict. The Heaviside function $H$ on $\mathbb{R}^2$ with $H(x)=1$ for $x_1>0$ and $H(x)=0$ for $x_1\le0$ has the singular support $\{x:x_1=0\}$, and $\partial_2H=0$.

% history

Sobolev said in 1936 that a functional vanishes on a domain if it does not depend on the values of
the functions there (p. 63 of {cite}`Sobolev1936`). The support of a distribution is defined in
Schwartz's paper of 1945 under the name *noyau* (p. 60 of {cite}`Schwartz1945`). He replaced this
word by *support* in his next paper, because it could lead to confusion (p. 7 of
{cite}`Schwartz1948`). That paper warns by the example $x\,\delta'=-\delta$ that a distribution
whose support is contained in the set of the zeros of a function need not be annihilated by it,
and it uses the fact that the distributions with support in the origin have polynomials as Fourier
transforms (pp. 22–23 of {cite}`Schwartz1948`).

Rudin proves {prf:ref}`thm-distributions-supported-at-point` by the argument given here, followed by
a lemma of linear algebra on linear functionals with a given common kernel (Theorem 6.25 of
{cite}`Rudin1991`). Reed and Simon state it for tempered distributions (Theorem V.11 of
{cite}`ReedSimon1980`). Treves writes $\mathcal{E}'$ for the space of the distributions with compact
support, as the dual of $C^\infty(\Omega)$ (Chapter 24 of {cite}`Treves1967`). The singular support
is defined as here in the book of Duistermaat and Kolk, which also proves item (1) of
{prf:ref}`prop-singular-support` (Definition 7.8, p. 68 of {cite}`DuistermaatKolk2010`). Grubb
defines it as the complement of the largest open set on which the distribution is a smooth function,
and shows that pseudodifferential operators do not enlarge it ((7.35) and Proposition 7.11, p. 177
of {cite}`Grubb2009`). Dyatlov's lecture notes, which have not been refereed, prove item (1) and the
inclusions for derivatives and for products in item (2) (Section 8.3 of
{cite}`Dyatlov2026Distributions`).

% formalisation-note

The support of a distribution, its restriction to open sets, and the support of the derivatives and of the Dirac distributions are formalised in Mathlib, in the file `Mathlib/Analysis/Distribution/Support.lean`, by Moritz Doll and Anatole Dedecker. The other results on supports, gluing, and the singular support are formalised in Tau Ceti by the Tau Ceti contributors, in the files `Restriction.lean`, `Gluing.lean`, `Support.lean`, and `SingularSupport.lean` of the folder `TauCeti/Analysis/Distribution`. There the distributions have values in a real normed space. {prf:ref}`thm-distributions-supported-at-point` is formalised there for tempered distributions. The claims of {prf:ref}`prop-singular-support` on derivatives and products follow there from the results on wave-front sets, in the folder `WaveFrontSet`. The space $C^\infty(\Omega)$ and its dual were not found there.
