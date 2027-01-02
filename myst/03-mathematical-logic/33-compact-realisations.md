(sec-compact-realisations)=
# Compact realisations of the $\ell^p$ equivalence relations

For $1\leq p<\infty$, the coset equivalence relation $E_{\ell^p}$ of $\ell^p$ on
$\mathbb{R}^{\mathbb{N}}$ ({prf:ref}`def-ell-infinity`) is $F_\sigma$ but not
$K_\sigma$, since $\mathbb{R}^{\mathbb{N}}$ is not $\sigma$-compact
({prf:ref}`prop-ellp-not-ksigma`). Changing finitely many coordinates of a
sequence, by arbitrarily large amounts, does not change its class. This page
replaces each real coordinate by bounded continuous functions of it, whose
increments detect summability ({prf:ref}`lem-clipping-increments`), and so
realises $E_{\ell^p}$ on the Hilbert cube $[0,1]^{\mathbb{N}}$ up to continuous
bireducibility; rounding to finite dyadic grids then realises it on a product of
finite sets up to Borel bireducibility, and on both compact spaces the relation is
$K_\sigma$ ({prf:ref}`prop-ellp-compact-realisation`). Distances to finite
sequences of rationals reduce $E_{\ell^p}$ continuously to $E_{\ell^\infty}$, and
the reduction is strict ({prf:ref}`prop-ellp-below-ell-infinity`).

:::{prf:lemma} Increments of clipping functions
:label: lem-clipping-increments

For $j\in\mathbb{Z}$ let $h_j\colon\mathbb{R}\to[0,1]$ be given by
$h_j(t)=\min(1,\max(0,t-j))$. Let $1\leq p<\infty$, let $s\leq t$ be real numbers,
let $d=t-s$, and let $a_j=h_j(t)-h_j(s)$ for $j\in\mathbb{Z}$. Then $a_j$ is the
length of $[s,t]\cap[j,j+1]$, $\sum_{j\in\mathbb{Z}}a_j=d$, and

$$
2^{1-p}\min(d,1)^p\leq\sum_{j\in\mathbb{Z}}a_j^p\leq d^p.
$$
:::

:::{prf:proof}
For every real $r$, $h_j(r)$ is the length of $(-\infty,r]\cap[j,j+1]$, so $a_j$
is the length of $(s,t]\cap[j,j+1]$, which is that of $[s,t]\cap[j,j+1]$. The
intervals $[j,j+1]$ cover $\mathbb{R}$ and meet only at their endpoints, so
$\sum_ja_j=d$. If $d=0$, all $a_j$ vanish. Otherwise $0\leq a_j/d\leq1$, so
$(a_j/d)^p\leq a_j/d$ as $p\geq1$, and $\sum_ja_j^p\leq d^{p-1}\sum_ja_j=d^p$. For the
lower bound, let $d'=\min(d,1)$ and $i=\lfloor s\rfloor$. The interval
$[s,s+d']$ lies in $[i,i+2]$, since $s<i+1$ and $d'\leq1$; let $u$ and $v$ be the
lengths of its intersections with $[i,i+1]$ and $[i+1,i+2]$, so that $u+v=d'$.
As $[s,s+d']\subseteq[s,t]$, we have $u\leq a_i$ and $v\leq a_{i+1}$. The function
$r\mapsto r^p$ is convex on $[0,\infty)$, so

$$
\sum_ja_j^p\geq u^p+v^p\geq2\Bigl(\frac{u+v}{2}\Bigr)^p=2^{1-p}\min(d,1)^p.
$$
:::

:::{prf:proposition} Compact realisations of $E_{\ell^p}$
:label: prop-ellp-compact-realisation

Let $1\leq p<\infty$, let $\mathbb{X}=\prod_n\{k/2^n:0\leq k\leq2^n\}$, a
compact subset of $[0,1]^{\mathbb{N}}$, and write $E\restriction Y$ for the
restriction of an equivalence relation $E$ to $Y\times Y$.

1. $E_{\ell^p}$ and $E_{\ell^p}\restriction[0,1]^{\mathbb{N}}$ are Borel
   bireducible, and in fact
   $E_{\ell^p}\leq_cE_{\ell^p}\restriction[0,1]^{\mathbb{N}}\leq_cE_{\ell^p}$.
2. $E_{\ell^p}\restriction[0,1]^{\mathbb{N}}$ and
   $E_{\ell^p}\restriction\mathbb{X}$ are Borel bireducible, hence so are $E_{\ell^p}$ and
   $E_{\ell^p}\restriction\mathbb{X}$; but neither $E_{\ell^p}$ nor
   $E_{\ell^p}\restriction[0,1]^{\mathbb{N}}$ is continuously reducible to
   $E_{\ell^p}\restriction\mathbb{X}$.
3. $E_{\ell^p}\restriction[0,1]^{\mathbb{N}}$ and
   $E_{\ell^p}\restriction\mathbb{X}$ are $K_\sigma$, while $E_{\ell^p}$ is not.
:::

:::{prf:proof}
(1) Fix a bijection $k\mapsto(n_k,j_k)$ of $\mathbb{N}$ onto
$\mathbb{N}\times\mathbb{Z}$, and let
$H\colon\mathbb{R}^{\mathbb{N}}\to[0,1]^{\mathbb{N}}$ be given by
$H(x)_k=h_{j_k}(x_{n_k})$, with $h_j$ as in {prf:ref}`lem-clipping-increments`.
Each coordinate of $H$ is continuous, so $H$ is continuous. Applying the lemma
with $\{s,t\}=\{x_n,y_n\}$ for each $n$, and summing the non-negative terms in the
order given by the bijection, gives

$$
2^{1-p}\sum_n\min(|x_n-y_n|,1)^p\leq\sum_k|H(x)_k-H(y)_k|^p\leq\sum_n|x_n-y_n|^p.
$$

So $x\mathrel{E_{\ell^p}}y$ implies $H(x)\mathrel{E_{\ell^p}}H(y)$. Conversely,
if $H(x)\mathrel{E_{\ell^p}}H(y)$, then $|x_n-y_n|\geq1$ for only finitely many
$n$, and $\min(|x_n-y_n|,1)=|x_n-y_n|$ for the others, so
$x\mathrel{E_{\ell^p}}y$. Thus $H$ is a continuous reduction of $E_{\ell^p}$ to
$E_{\ell^p}\restriction[0,1]^{\mathbb{N}}$, and the inclusion of
$[0,1]^{\mathbb{N}}$ in $\mathbb{R}^{\mathbb{N}}$ is a continuous reduction in
the other direction.

(2) Let $r\colon[0,1]^{\mathbb{N}}\to\mathbb{X}$ be given by
$r(z)_k=2^{-k}\lfloor2^kz_k\rfloor$. It is Borel, and $|r(z)_k-z_k|\leq2^{-k}$,
so $e(z)=r(z)-z$ lies in $\ell^p$. Since $r(z)-r(w)=(z-w)+(e(z)-e(w))$, we have
$r(z)-r(w)\in\ell^p$ if and only if $z-w\in\ell^p$: $r$ is a Borel reduction of
$E_{\ell^p}\restriction[0,1]^{\mathbb{N}}$ to $E_{\ell^p}\restriction\mathbb{X}$,
$r\circ H$ is one of $E_{\ell^p}$ to $E_{\ell^p}\restriction\mathbb{X}$, and the
inclusions reduce in the other direction. The spaces $\mathbb{R}^{\mathbb{N}}$ and
$[0,1]^{\mathbb{N}}$ are connected, so a continuous map from either of them to a
finite discrete space $\{k/2^n:0\leq k\leq2^n\}$ is constant; hence every
continuous map from either of them to $\mathbb{X}$ is constant. It sends the
constant sequences $0$ and $1$, which are not $E_{\ell^p}$-equivalent, to the
same point, so it is not a reduction.

(3) If $Y=[0,1]^{\mathbb{N}}$ or $Y=\mathbb{X}$, then

$$
E_{\ell^p}\restriction Y=\bigcup_{M\in\mathbb{N}}\bigcap_{m\geq1}
\Bigl\{(z,w)\in Y^2:\sum_{k<m}|z_k-w_k|^p\leq M\Bigr\},
$$

since a series of non-negative terms converges if and only if its partial sums
are bounded; each of these intersections is closed in the compact space $Y^2$,
hence compact. By {prf:ref}`prop-ellp-not-ksigma`, $E_{\ell^p}$ is not
$K_\sigma$.
:::

:::{prf:proposition} Reduction to $E_{\ell^\infty}$
:label: prop-ellp-below-ell-infinity

For $1\leq p<\infty$, $E_{\ell^p}\leq_BE_{\ell^\infty}$ by a continuous
reduction, and $E_{\ell^p}<_BE_{\ell^\infty}$.
:::

:::{prf:proof}
Enumerate the pairs $(m,a)$ with $m\geq1$ and $a\in\mathbb{Q}^m$, write
$x_{<m}=(x_0,\dots,x_{m-1})$, and let $F(x)_{m,a}=\|x_{<m}-a\|_p$ for
$x\in\mathbb{R}^{\mathbb{N}}$. Each
coordinate of $F(x)$ depends continuously on finitely many coordinates of $x$,
so $F$ is continuous. By the reverse triangle inequality,
$|F(x)_{m,a}-F(y)_{m,a}|\leq\|x_{<m}-y_{<m}\|_p$; as $a$ tends to $x_{<m}$ in
$\mathbb{Q}^m$, $F(x)_{m,a}$ tends to $0$ and $F(y)_{m,a}$ to
$\|x_{<m}-y_{<m}\|_p$. Hence

$$
\sup_{m,a}|F(x)_{m,a}-F(y)_{m,a}|=\sup_{m\geq1}\Bigl(\sum_{n<m}|x_n-y_n|^p\Bigr)^{1/p},
$$

which is finite if and only if $x-y\in\ell^p$: $F$ is a continuous reduction of
$E_{\ell^p}$ to $E_{\ell^\infty}$. If a Borel map $G$ reduced $E_{\ell^\infty}$
to $E_{\ell^p}$, then composing $G$ with the reduction of $E_{\ell^{p+1}}$ to
$E_{\ell^\infty}$ just constructed would reduce $E_{\ell^{p+1}}$ to
$E_{\ell^p}$, contrary to {prf:ref}`thm-dougherty-hjorth`.
:::

% history

The equivalence relations $E_{\ell^p}$ were compared by Dougherty and Hjorth in 1999
{cite:p}`DoughertyHjorth1999`. To show that $E_{\ell^q}$ is not Borel reducible to $E_{\ell^p}$
for $p<q$, they restrict a hypothetical reduction to the dyadic grid $\mathbb{X}$ of
{prf:ref}`prop-ellp-compact-realisation` (Theorem 2.2 of {cite}`DoughertyHjorth1999`). Hjorth
proved in 2000 that $E_{\ell^p}$ does not change, up to Borel bireducibility, when it is
restricted to the sequences whose $n$-th term is an integer multiple of $\varepsilon_n$, for a
sequence $(\varepsilon_n)$ of positive numbers in $\ell^p$ (Lemma 2.2 of
{cite}`Hjorth2000Banach`). A reduction of $E_{\ell^p}$ itself to its restriction to $\mathbb{X}$
is in Kanovei's notes of 2006 (Definition 5.4 and Lemma 5.5 of {cite}`KanoveiVaria2006`), which
are a preprint, and in Kanovei's book of 2008 (Lemma 6.2.2 of {cite}`Kanovei2008`). In 2006 Oliver
reduced $E_{c_0}$ to the equivalence relation of the density ideal by translated clipping
functions and by rounding to the nearest dyadic rational (Claim 1.7 and Definitions 1.8 and 1.9 of
{cite}`Oliver2006`).

Mátrai studied in 2009 the relations on $[0,1]^{\mathbb{N}}$ given by the convergence of
$\sum_nf(|x_n-y_n|)$ for a function $f$, and used the functions $h_j$ of
{prf:ref}`lem-clipping-increments` to show that $E_{\ell^p}$ and its restriction to
$[0,1]^{\mathbb{N}}$ are Borel bireducible (Lemma 3 of {cite}`Matrai2009`). That proof bounds
the increments from below only for differences at most $1$; the reduction also needs the bound
for larger differences, which the lemma gives. The passage from the cube to the grid is a case
of a remark that Ding made in 2011, without a proof: for a compact metric space $K$, the relation
$\sum_nd(x_n,y_n)^p<\infty$ on $K^{\mathbb{N}}$ does not change, up to Borel bireducibility,
when $K$ is replaced coordinate by coordinate by finite sets $F_0\subseteq F_1\subseteq\cdots$
with dense union (Remark 3.3 of {cite}`Ding2011`).

The continuous reduction of $E_{\ell^p}$ to $E_{\ell^\infty}$ is in Gao's survey of 2006 (Lemma
5.2 of {cite}`Gao2006`), which notes that Casevitz knew the case $p=1$ (p. 80 of {cite}`Gao2006`).
That it is strict follows from the theorem of Dougherty and Hjorth
({prf:ref}`thm-dougherty-hjorth`).