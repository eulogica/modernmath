(sec-topological-fields)=
# Topological fields and absolute values

A topological division ring is a topological ring that is a division ring and
in which inversion is continuous away from $0$. Every absolute value on a
field makes it a topological field, two non-trivial absolute values give the
same topology exactly when one is a power of the other, and completing with
respect to an absolute value gives a complete valued field. The complete
fields with an Archimedean absolute value are $\mathbb{R}$ and $\mathbb{C}$,
and these are also the only connected locally compact fields.

:::{prf:definition} Topological division rings and fields
:label: def-topological-division-ring

A *topological division ring* is a division ring $K$ with a topology
for which $K$ is a topological ring and the map $x\mapsto x^{-1}$ of
$K^*=K\setminus\{0\}$ into itself is continuous; a commutative topological
division ring is a *topological field*
(Chapter III, §6, no. 7, Definition 4 of {cite}`Bourbaki1989`; Definition 16.1.8 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). The
multiplicative group $K^*$, with the induced topology, is then a topological
group (Chapter III, §6, no. 7 of {cite}`Bourbaki1989`).
:::

:::{prf:proposition}
:label: prop-division-ring-topologies

In a topological division ring $K$ the closure of $\{0\}$ is a two-sided
ideal, hence equal to $\{0\}$ or to $K$; so the topology of $K$ is either the
indiscrete topology or Hausdorff. A division subring of $K$ is a topological
division ring with the induced topology, and so is its closure
(Chapter III, §6, no. 7 of {cite}`Bourbaki1989`).
:::

:::{prf:proposition}
:label: prop-division-ring-completion

The completion $\widehat K$ of a Hausdorff topological division ring $K$ is a
topological division ring if and only if the image under $x\mapsto x^{-1}$ of
every Cauchy filter, for the additive uniformity, without $0$ as a cluster
point is again a Cauchy filter for the additive uniformity; there are
topological division rings for which this fails
(Chapter III, §6, no. 8, Proposition 7 of {cite}`Bourbaki1989`). If a Hausdorff
topological field is complete, then its multiplicative group is complete
(Chapter III, §6, no. 8, Proposition 8 of {cite}`Bourbaki1989`).
:::

:::{prf:definition} Absolute values
:label: def-absolute-value

An *absolute value* on a field $K$ is a map
$|\cdot|\colon K\to\mathbb{R}$ such that $|x|>0$ for $x\neq0$, $|0|=0$,
$|xy|=|x||y|$ and $|x+y|\leq|x|+|y|$ for all $x,y\in K$; the *trivial*
absolute value has $|x|=1$ for all $x\neq0$; an absolute value is
*non-Archimedean* if $|x+y|\leq\max\{|x|,|y|\}$ for all $x,y$, and
*Archimedean* otherwise. The metric $|x-y|$ defines the topology of the
absolute value (Section 1.1 of {cite}`EnglerPrestel2005`), which makes $K$ a
topological field (Example 16.1.11 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
For a prime $p$ the *$p$-adic absolute value* on $\mathbb{Q}$ is given by
$|p^\nu m/n|_p=e^{-\nu}$ for $\nu\in\mathbb{Z}$ and non-zero integers $m,n$
not divisible by $p$ (Section 1.1 of {cite}`EnglerPrestel2005`).
Engler and Prestel normalise it with the base $e$ of the natural logarithms;
many authors use $p^{-\nu}$ instead, which is its power with exponent $\ln p$.
:::

:::{prf:proposition}
:label: prop-absolute-value-basics

Let $|\cdot|$ be an absolute value on a field $K$.

1. $|\cdot|$ is non-Archimedean if and only if the set
   $\{|n\cdot1|:n\in\mathbb{Z}\}$ is bounded; in particular every absolute value
   on a field of non-zero characteristic is non-Archimedean
   (Proposition 1.1.1 of {cite}`EnglerPrestel2005`).
1. Two non-trivial absolute values $|\cdot|'$ and $|\cdot|''$ on $K$ define
   the same topology if and only if $|x|'<1$ implies $|x|''<1$ for all
   $x\in K$, and then $|x|'=(|x|'')^\lambda$ for some real $\lambda>0$ and all
   $x$ (Proposition 1.1.2 of {cite}`EnglerPrestel2005`).

:::

:::{prf:theorem} Approximation theorem
:label: thm-approximation-theorem

Let $|\cdot|_1,\dots,|\cdot|_n$ be non-trivial absolute values on a field $K$
defining pairwise distinct topologies. For all $x_1,\dots,x_n\in K$ and
$\varepsilon>0$ there is $x\in K$ with $|x-x_i|_i<\varepsilon$ for every $i$
(Theorem 1.1.3 of {cite}`EnglerPrestel2005`). Engler and Prestel attribute the
theorem to Artin and Whaples.
:::

:::{prf:theorem} Completion of a valued field
:label: thm-valued-field-completion

Let $|\cdot|$ be an absolute value on a field $K$. There is a field
$\widehat K$, complete for an absolute value extending $|\cdot|$, containing
$K$ as a dense subfield; if $\widehat K'$ is another such field, there is a
unique continuous isomorphism $\widehat K\to\widehat K'$ that preserves the
absolute value and is the identity on $K$
(Theorem 1.1.4 of {cite}`EnglerPrestel2005`). Thus the completion of $K$ as a
topological ring ({prf:ref}`thm-ring-completion`) is a topological field.
:::

:::{prf:proof}
The Cauchy sequences of $K$ form a commutative ring under termwise operations,
in which the null sequences form an ideal; a Cauchy sequence that is not null
is bounded away from $0$ and so invertible modulo null sequences, so the
quotient is a field. The absolute value extends by
$|(a_n)|=\lim_n|a_n|$, the constant sequences form a dense copy of $K$, and
the quotient is complete (Theorem 1.1.4 of {cite}`EnglerPrestel2005`).
:::

:::{prf:theorem}
:label: thm-archimedean-complete-fields

Every Archimedean absolute value on $\mathbb{Q}$ defines the same topology as
the usual absolute value (Proposition 1.2.1 of {cite}`EnglerPrestel2005`). A field
that contains $\mathbb{R}$ and has an absolute value inducing the usual one on
$\mathbb{R}$ is $\mathbb{R}$ or $\mathbb{C}$; hence the fields complete for an
Archimedean absolute value are, up to isomorphism, $\mathbb{R}$ and
$\mathbb{C}$, with an absolute value defining their usual topology
(Theorem 1.2.3 of {cite}`EnglerPrestel2005`).
:::

:::{prf:proof}
Let $K$ be a field containing $\mathbb{R}$, with an absolute value inducing
the usual one on $\mathbb{R}$. If $K$ contains no square root $j$ of $-1$,
adjoin one, with the norm $\|x+yj\|=|x|+|y|$ for $x,y\in K$. The result is a
commutative normed $\mathbb{R}$-algebra containing $\mathbb{C}$ in which every
non-zero element is invertible, and by the Gelfand–Mazur argument every
element $x$ has $x-c$ non-invertible for some $c\in\mathbb{C}$, so the algebra
is $\mathbb{C}$ and $K$ is $\mathbb{R}$ or $\mathbb{C}$ (Section 1.2, Proposition 1.2.4 and the proof of
Theorem 1.2.3 of {cite}`EnglerPrestel2005`). Now let $K$
be complete for an Archimedean absolute value $|\cdot|$. By
{prf:ref}`prop-absolute-value-basics` and the first statement, $K$ has
characteristic $0$, and on $\mathbb{Q}$ the absolute value $|\cdot|$ is a power
$|\cdot|_0^\lambda$, with $\lambda>0$, of the usual one $|\cdot|_0$. The function
$N=|\cdot|^{1/\lambda}$ is multiplicative, $N(m\cdot1)=m$ for $m\in\mathbb{N}$,
and $N(a+b)\leq2^{1/\lambda}\max\{N(a),N(b)\}$, so
$N(a_0+\cdots+a_n)\leq2^{k/\lambda}\max_iN(a_i)$ when $n<2^k$. Expanding
$(x+y)^n$ by the binomial theorem gives
$N(x+y)^n\leq2^{k/\lambda}(N(x)+N(y))^n$ for the least such $k$, for which
$2^k\leq2n+2$, and letting $n\to\infty$ gives $N(x+y)\leq N(x)+N(y)$. So $N$
is an absolute value defining the same topology as $|\cdot|$ and inducing
$|\cdot|_0$ on $\mathbb{Q}$; the closure of $\mathbb{Q}$ in $K$ is then
$\mathbb{R}$ with its usual absolute value ({prf:ref}`thm-valued-field-completion`), and the
first part applies.
:::

:::{prf:proposition} Valuation rings
:label: prop-valuation-ring

Let $|\cdot|$ be a non-Archimedean absolute value on a field $K$ and
$v(x)=-\ln|x|$, with $v(0)=\infty$. Then $\mathcal{O}_v=\{x:v(x)\geq0\}$ is a
valuation ring of $K$, that is, a subring containing $x$ or $x^{-1}$ for every
$x\neq0$; it is a local ring whose unique maximal ideal is
$\mathcal{M}_v=\{x:v(x)>0\}$, and $\mathcal{O}_v/\mathcal{M}_v$ is the
*residue field*. For the $p$-adic absolute value on $\mathbb{Q}$,
$\mathcal{O}_v$ is the localisation $\mathbb{Z}_{(p)}$ of $\mathbb{Z}$ at
$p\mathbb{Z}$ and the residue field is $\mathbb{F}_p$
(Section 1.3 of {cite}`EnglerPrestel2005`).
:::

:::{prf:theorem} Locally compact fields
:label: thm-locally-compact-fields

The only connected locally compact fields are $\mathbb{R}$ and $\mathbb{C}$
(Theorem 16.1.10 of {cite}`AussenhoferDikranjanGiordanoBruno2022`), a theorem that
Außenhofer, Dikranjan and Giordano Bruno attribute to Pontryagin. The fields
$\mathbb{Q}_p$ of $p$-adic numbers, with $\mathbb{J}_p$ open, are locally
compact (Example 16.1.9 and Section 2.2.1 of {cite}`AussenhoferDikranjanGiordanoBruno2022`),
and for a finite field $k$ the field $k((x))$ of formal Laurent series, with
the compact subring $k[[x]]$ open, is a locally compact field of the same
characteristic as $k$, whose additive group is topologically isomorphic to
its dual group (Example 16.1.13 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::
