(sec-p-adic-numbers)=
# $p$-adic numbers

The field $\mathbb{Q}_p$ of $p$-adic numbers, for a prime number $p$, is the completion of the
field of rational numbers for the $p$-adic absolute value, in which the powers $p^n$ converge to
$0$. It serves to study congruences modulo all powers of $p$ at the same time: a system of
polynomial equations with integral coefficients has a solution in the ring $\mathbb{Z}_p$ of
$p$-adic integers if and only if it has a solution modulo every power of $p$. The elements of
$\mathbb{Q}_p$ have expansions $\sum_{i\geq m}a_ip^i$ with digits $a_i\in\{0,1,\dots,p-1\}$, which
can be infinite on the side of the large powers of $p$. For example, $-1=\sum_{i\geq0}(p-1)p^i$ in
$\mathbb{Q}_p$. The elements with an expansion without negative powers form the ring
$\mathbb{Z}_p$. This ring is compact, and an element of it is the same as a compatible system of
residue classes modulo the powers $p^n$.

This page contains

* the definition of the field $\mathbb{Q}_p$ and the ring $\mathbb{Z}_p$, and their algebraic structure ({prf:ref}`def-p-adic-numbers` and {prf:ref}`thm-structure-p-adic-integers`);
* $p$-adic expansions, and the expansions of the rational numbers ({prf:ref}`thm-p-adic-expansions`, {prf:ref}`prop-rational-p-adic-expansions`, and {prf:ref}`ex-p-adic-series`);
* the topology of $\mathbb{Z}_p$ and $\mathbb{Q}_p$ ({prf:ref}`thm-topology-of-p-adic-numbers`);
* two other descriptions of $\mathbb{Z}_p$, as the inverse limit of the rings $\mathbb{Z}/p^n$ and as a quotient of a ring of power series ({prf:ref}`thm-p-adic-integers-inverse-limit` and {prf:ref}`prop-p-adic-integers-power-series`);
* the relation between solutions of polynomial equations in $\mathbb{Z}_p$ and of congruences modulo $p^n$ ({prf:ref}`prop-solutions-modulo-powers`);
* the group of invertible $p$-adic integers ({prf:ref}`prop-p-adic-unit-groups`);
* rational numbers that approximate given $p$-adic numbers for finitely many $p$ at the same time ({prf:ref}`prop-simultaneous-approximation-rational-numbers`).

**Conventions.** Throughout this page $p$ is a prime number. The $p$-adic absolute value of $\mathbb{Q}$ is normalised by $|p|_p=1/p$, as on [](#sec-non-archimedean-absolute-values). We write $\mathbb{Z}/n$ for the ring of the residue classes modulo $n$, $|\cdot|_\infty$ for the usual absolute value, and $A^\times$ for the group of the invertible elements of a ring $A$. On
some other pages the additive group or the ring $\mathbb{Z}_p$ is written $\mathbb{J}_p$. The localisation of $\mathbb{Z}$ at the prime ideal $(p)$ is $\mathbb{Z}_{(p)}$. It consists of the rational numbers with a denominator that is not divisible by $p$.

:::{prf:definition} $p$-adic numbers
:label: def-p-adic-numbers

The *field $\mathbb{Q}_p$ of $p$-adic numbers* is the completion of $\mathbb{Q}$ for the $p$-adic absolute value ({prf:ref}`thm-valued-field-completion`). Its absolute value is also written $|\cdot|_p$, and the valuation $v_p$ of $\mathbb{Q}_p$ with $|x|_p=p^{-v_p(x)}$ for $x\neq0$ is the *$p$-adic valuation*. The ring

$$
\mathbb{Z}_p=\{x\in\mathbb{Q}_p:|x|_p\leq1\}
$$

is the *ring of $p$-adic integers*.
:::

:::{prf:theorem} Structure of the $p$-adic integers
:label: thm-structure-p-adic-integers

1. The absolute value of $\mathbb{Q}_p$ is non-Archimedean and discrete, $p$ is a uniformiser, and $v_p(\mathbb{Q}_p^\times)=\mathbb{Z}$. The field $\mathbb{Q}_p$ has characteristic $0$.
1. $\mathbb{Z}_p$ is a discrete valuation ring with maximal ideal $p\mathbb{Z}_p$ and field of fractions $\mathbb{Q}_p=\mathbb{Z}_p[1/p]$. Every $x\in\mathbb{Q}_p^\times$ has a unique representation $x=up^n$ with $u\in\mathbb{Z}_p^\times$ and $n\in\mathbb{Z}$, and $n=v_p(x)$. The nonzero ideals of $\mathbb{Z}_p$ are the ideals $p^n\mathbb{Z}_p$ with $n\geq0$.
1. $\mathbb{Z}$ is dense in $\mathbb{Z}_p$, $\mathbb{Z}_p\cap\mathbb{Q}=\mathbb{Z}_{(p)}$, and for every $n\geq0$ the inclusion of $\mathbb{Z}$ induces an isomorphism $\mathbb{Z}/p^n\to\mathbb{Z}_p/p^n\mathbb{Z}_p$. In particular the residue field is isomorphic to $\mathbb{Z}/p$.
1. An element of $\mathbb{Z}_p$ is invertible in $\mathbb{Z}_p$ if and only if its class in $\mathbb{Z}_p/p\mathbb{Z}_p$ is not $0$.

:::

:::{prf:proof}
(1) This follows from {prf:ref}`prop-completion-value-group-residue-field`(1) and {prf:ref}`cor-valuations-of-rational-numbers-and-functions`. The characteristic is $0$ because $\mathbb{Q}\subseteq\mathbb{Q}_p$.

(2) This is {prf:ref}`thm-noetherian-valuation-rings` for the valuation $v_p$ of $\mathbb{Q}_p$. If $x\in\mathbb{Q}_p$, then $p^nx\in\mathbb{Z}_p$ for a sufficiently large $n$, so $\mathbb{Q}_p=\mathbb{Z}_p[1/p]$.

(3) The ring of $v_p$ on $\mathbb{Q}$ is $\mathbb{Z}_{(p)}$. By {prf:ref}`prop-completion-value-group-residue-field`(3) the inclusion induces an isomorphism $\mathbb{Z}_{(p)}/p^n\mathbb{Z}_{(p)}\to\mathbb{Z}_p/p^n\mathbb{Z}_p$. We show that $\mathbb{Z}/p^n\to\mathbb{Z}_{(p)}/p^n\mathbb{Z}_{(p)}$ is an isomorphism. It is injective, because an integer $m\neq0$ with $v_p(m)\geq n$ is
divisible by $p^n$. Let $a,b\in\mathbb{Z}$, and let $b$ not be divisible by $p$. By {prf:ref}`prop-units-modulo-n` there is $c\in\mathbb{Z}$ with $bc\equiv1$ modulo $p^n$, and $a/b-ac=a(1-bc)/b\in p^n\mathbb{Z}_{(p)}$. So the map is surjective. Since it is surjective for all $n$, for every $x\in\mathbb{Z}_p$ and every $n$ there is an integer $m$ with $|x-m|_p\leq p^{-n}$.

(4) The elements of the local ring $\mathbb{Z}_p$ that are not invertible form its maximal ideal $p\mathbb{Z}_p$.
:::

:::{prf:theorem} $p$-adic expansions
:label: thm-p-adic-expansions

1. Every series $\sum_{i=m}^\infty a_ip^i$ with $m\in\mathbb{Z}$ and $a_i\in\{0,1,\dots,p-1\}$ converges in $\mathbb{Q}_p$. If $a_m\neq0$, then its sum has the absolute value $p^{-m}$. Every $x\in\mathbb{Q}_p^\times$ is the sum of exactly one such series with $a_m\neq0$. The numbers $a_i$ are the *digits* of $x$.
1. The sums of the series with $m=0$ are the elements of $\mathbb{Z}_p$. If $x=\sum_{i=0}^\infty a_ip^i$ is one of them, then $s_n=\sum_{i=0}^{n-1}a_ip^i$ is the only integer $s$ with $0\leq s<p^n$ and $x-s\in p^n\mathbb{Z}_p$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-structure-p-adic-integers` this is {prf:ref}`thm-uniformiser-expansions`(1) for $\pi=p$ and $R=\{0,1,\dots,p-1\}$.

(2) The first statement follows from (1). We have $0\leq s_n\leq\sum_{i=0}^{n-1}(p-1)p^i=p^n-1$ and $x-s_n=\sum_{i\geq n}a_ip^i\in p^n\mathbb{Z}_p$. The integer is unique by {prf:ref}`thm-structure-p-adic-integers`(3).
:::

:::{prf:example} Some series
:label: ex-p-adic-series

If $x\in\mathbb{Q}_p$ and $|x|_p<1$, then $\sum_{i=0}^\infty x^i=1/(1-x)$, because $(1-x)\sum_{i=0}^{n-1}x^i=1-x^n$ and $x^n\to0$. For $x=p$ we get

$$
\sum_{i=0}^\infty p^i=\frac1{1-p}\qquad\text{and}\qquad\sum_{i=0}^\infty(p-1)p^i=-1.
$$

So all digits of $1/(1-p)$ are $1$ and all digits of $-1$ are $p-1$. In $\mathbb{Q}_3$ we have $\frac12=2+3\cdot\frac1{1-3}=2+3+3^2+3^3+\cdots$.

The integers $n!$ converge to $0$ in $\mathbb{Q}_p$ for every $p$, because $n!$ is divisible by $p^k$ if $n\geq kp$. So the series $\sum_{n=1}^\infty n\cdot n!$ converges in $\mathbb{Q}_p$. Since $n\cdot n!=(n+1)!-n!$, its partial sums are $(n+1)!-1$, and its sum is $-1$ for every $p$. The series $\sum_{n=1}^\infty1/n$ does not converge in $\mathbb{Q}_p$,
because $|1/n|_p\geq1$ for all $n$.
:::

:::{prf:proposition} Expansions of rational numbers
:label: prop-rational-p-adic-expansions

A $p$-adic number $x\neq0$ with digits $a_m,a_{m+1},\dots$ is rational if and only if its digits are eventually periodic, that is, there are $r\geq1$ and $N\geq m$ with $a_{i+r}=a_i$ for all $i\geq N$.
:::

:::{prf:proof}
Multiplication by a power of $p$ only shifts the digits. So we may assume that $x\in\mathbb{Z}_p$ and $x=\sum_{i=0}^\infty a_ip^i$. Let $s_n=\sum_{i=0}^{n-1}a_ip^i$.

If $a_{i+r}=a_i$ for all $i\geq N$, let $c=\sum_{i=0}^{r-1}a_{N+i}p^i$. Then $x=s_N+p^Nc\sum_{j=0}^\infty p^{jr}=s_N+p^Nc/(1-p^r)$, by {prf:ref}`ex-p-adic-series`. So $x\in\mathbb{Q}$.

Conversely let $x\in\mathbb{Q}$. By {prf:ref}`thm-structure-p-adic-integers`(3) we have $x=a/b$ with integers $a$ and $b\geq1$ such that $p$ does not divide $b$. By {prf:ref}`thm-euler-theorem` there is $r\geq1$ such that $b$ divides $1-p^r$. So $x=c/(1-p^r)$ for some $c\in\mathbb{Z}$. For $n\geq0$ let $y_n=(x-s_n)/p^n$. This is an element of
$\mathbb{Z}_p$ with the digits $a_n,a_{n+1},\dots$, and $y_n=c_n/(1-p^r)$ with

$$
c_n=\frac{c-(1-p^r)s_n}{p^n}.
$$

The rational number $c_n=(1-p^r)y_n$ is in $\mathbb{Z}_p$, so its denominator is not divisible by $p$. But the denominator divides $p^n$, so $c_n$ is an integer. Since $0\leq s_n<p^n$, we have $|c_n|_\infty\leq|c|_\infty+p^r$. So the numbers $c_n$ take only finitely many values, and there are $n\geq0$ and $t\geq1$ with $c_n=c_{n+t}$. Then $y_n=y_{n+t}$, and $a_i=a_{i+t}$ for all $i\geq n$.
:::

:::{prf:theorem} Topology of $\mathbb{Z}_p$ and $\mathbb{Q}_p$
:label: thm-topology-of-p-adic-numbers

1. $\mathbb{Z}_p$ is compact, and it is open and closed in $\mathbb{Q}_p$. The map $(a_i)_{i\geq0}\mapsto\sum_{i=0}^\infty a_ip^i$ is a homeomorphism from the product of infinitely many copies of the discrete space $\{0,1,\dots,p-1\}$, indexed by $i\geq0$, to $\mathbb{Z}_p$.
1. $\mathbb{Q}_p$ is locally compact, complete, and totally disconnected, and it is not compact. A subset of $\mathbb{Q}_p$ is compact if and only if it is closed and bounded.
1. The closed subgroups of the additive group of $\mathbb{Z}_p$ are $0$ and the subgroups $p^n\mathbb{Z}_p$ with $n\geq0$.
1. $\mathbb{Q}_p$ is uncountable. So $\mathbb{Q}$ is not complete for the $p$-adic absolute value.

:::

:::{prf:proof}
(1) and (2): By {prf:ref}`thm-structure-p-adic-integers` and {prf:ref}`thm-compact-valuation-ring` the ring $\mathbb{Z}_p$ is compact and $\mathbb{Q}_p$ is locally compact. The ball $\mathbb{Z}_p$ is open and closed by {prf:ref}`prop-ultrametric-balls`, and $\mathbb{Q}_p$ is totally disconnected by {prf:ref}`prop-ultrametric-topology`. The map in (1) is bijective by {prf:ref}`thm-p-adic-expansions`. It is
continuous, because the sums of two series whose terms with $i<n$ are equal have at most the distance $p^{-n}$. The product is compact by {prf:ref}`thm-tychonoff`, so the map is a homeomorphism by {prf:ref}`thm-compact-to-hausdorff`. A compact subset of the metric space $\mathbb{Q}_p$ is closed and bounded. A closed and bounded subset is a closed subset of $p^{-n}\mathbb{Z}_p$ for some $n\geq0$. This
ball is the image of $\mathbb{Z}_p$ under the multiplication by $p^{-n}$, so it is compact, and so are its closed subsets. The space $\mathbb{Q}_p$ is not bounded, and so it is not compact.

(3) Let $H$ be a closed subgroup of $\mathbb{Z}_p$. For $x\in H$ the closed set $\{a\in\mathbb{Z}_p:ax\in H\}$ contains $\mathbb{Z}$, which is dense, so it is $\mathbb{Z}_p$. So $H$ is an ideal, and the statement follows from {prf:ref}`thm-structure-p-adic-integers`(2). The ideals $p^n\mathbb{Z}_p$ are closed balls.

(4) By (1) the set $\mathbb{Z}_p$ has the cardinality of the set of all sequences in a set with $p\geq2$ elements, which is uncountable by {prf:ref}`thm-cantor-cardinality`. If $\mathbb{Q}$ were complete, then it would be closed in $\mathbb{Q}_p$ and equal to $\mathbb{Q}_p$.
:::

:::{prf:theorem} $\mathbb{Z}_p$ as an inverse limit
:label: thm-p-adic-integers-inverse-limit

For $n\geq1$ let $\varepsilon_n\colon\mathbb{Z}_p\to\mathbb{Z}/p^n$ be the homomorphism with kernel $p^n\mathbb{Z}_p$ that is given by {prf:ref}`thm-structure-p-adic-integers`(3).

1. The map $x\mapsto(\varepsilon_n(x))_{n\geq1}$ is an isomorphism of rings and a homeomorphism from $\mathbb{Z}_p$ to the inverse limit of the discrete rings $\mathbb{Z}/p^n$ with the canonical maps $\mathbb{Z}/p^{n+1}\to\mathbb{Z}/p^n$.
1. Let $S$ be a ring with an identity element, and let $f_n\colon S\to\mathbb{Z}/p^n$ for $n\geq1$ be homomorphisms of rings that preserve the identity elements and are compatible with the canonical maps. Then there is exactly one homomorphism of rings $f\colon S\to\mathbb{Z}_p$ with $\varepsilon_n\circ f=f_n$ for all $n\geq1$.

:::

:::{prf:proof}
(1) This is {prf:ref}`thm-uniformiser-expansions`(2) for $\pi=p$, if we identify $\mathbb{Z}_p/p^n\mathbb{Z}_p$ with $\mathbb{Z}/p^n$ by {prf:ref}`thm-structure-p-adic-integers`(3).

(2) The map $s\mapsto(f_n(s))_{n\geq1}$ is a homomorphism from $S$ to the inverse limit. So the statement follows from (1).
:::

By (1) the additive group of $\mathbb{Z}_p$ is the group of {prf:ref}`ex-p-adic-integers`.

:::{prf:proposition} $\mathbb{Z}_p$ as a quotient of a power series ring
:label: prop-p-adic-integers-power-series

The map $\sum_{i=0}^\infty a_iX^i\mapsto\sum_{i=0}^\infty a_ip^i$ from the ring $\mathbb{Z}[[X]]$ of formal power series over $\mathbb{Z}$ to $\mathbb{Z}_p$ is a surjective homomorphism of rings, and its kernel is the ideal generated by $X-p$.
:::

:::{prf:proof}
The series converge by {prf:ref}`prop-non-archimedean-convergence`, and the map is a homomorphism, because modulo $p^n\mathbb{Z}_p$ the value depends only on the coefficients $a_i$ with $i<n$. It is surjective by {prf:ref}`thm-p-adic-expansions`, and $X-p$ is in the kernel. Let $f=\sum a_iX^i$ be in the kernel. For $n\geq1$ the integer
$t_n=a_0+a_1p+\cdots+a_{n-1}p^{n-1}$ is in $p^n\mathbb{Z}_p$, so it is divisible by $p^n$, by {prf:ref}`thm-structure-p-adic-integers`(3). Let $b_{n-1}=-t_n/p^n\in\mathbb{Z}$. Then $a_0=t_1=-pb_0$, and for $n\geq1$ we have $a_np^n=t_{n+1}-t_n=-p^{n+1}b_n+p^nb_{n-1}$, so that $a_n=b_{n-1}-pb_n$. So $f=(X-p)\sum_{i=0}^\infty b_iX^i$.
:::

:::{prf:proposition} Solutions modulo all powers of $p$
:label: prop-solutions-modulo-powers

Let $(F_j)_{j\in J}$ be a family of polynomials in $\mathbb{Z}_p[X_1,\dots,X_m]$ with $m\geq1$.

1. There is $x\in\mathbb{Z}_p^m$ with $F_j(x)=0$ for all $j\in J$ if and only if for every $n\geq1$ there is $x\in\mathbb{Z}_p^m$ with $F_j(x)\in p^n\mathbb{Z}_p$ for all $j\in J$.
1. Let all $F_j$ be homogeneous. There is $x\in\mathbb{Q}_p^m$ with $x\neq0$ and $F_j(x)=0$ for all $j\in J$ if and only if for every $n\geq1$ there is $x\in\mathbb{Z}_p^m$, not all of whose coordinates are in $p\mathbb{Z}_p$, with $F_j(x)\in p^n\mathbb{Z}_p$ for all $j\in J$.

If the $F_j$ have coefficients in $\mathbb{Z}$, then in the conditions for $n$ one can take $x\in\mathbb{Z}^m$ and the congruences $F_j(x)\equiv0$ modulo $p^n$.
:::

:::{prf:proof}
The space $\mathbb{Z}_p^m$ is compact by {prf:ref}`thm-topology-of-p-adic-numbers` and {prf:ref}`thm-tychonoff`, and so is its closed subset $D=\mathbb{Z}_p^m\setminus p\mathbb{Z}_p^m$. Let $E$ be $\mathbb{Z}_p^m$ or $D$, and let $E_n$ be the set of the $x\in E$ with $F_j(x)\in p^n\mathbb{Z}_p$ for all $j\in J$. The sets $E_n$ are closed, because polynomials are continuous, and
$E_1\supseteq E_2\supseteq\cdots$. If all of them are nonempty, then their intersection is nonempty, by {prf:ref}`thm-compact-criteria`, and an element $x$ of it satisfies $F_j(x)=0$ for all $j\in J$. With $E=\mathbb{Z}_p^m$ this proves (1), whose other direction is clear. With $E=D$ it proves one direction of (2). Conversely let $x\in\mathbb{Q}_p^m$ be as in (2), and let $n$ be the least of the numbers
$v_p(x_i)$. Then $p^{-n}x\in D$, and $F_j(p^{-n}x)=0$, because $F_j$ is homogeneous.

The last statement holds because every element of $\mathbb{Z}_p$ is congruent to an integer modulo $p^n\mathbb{Z}_p$, by {prf:ref}`thm-structure-p-adic-integers`(3), and $F_j(x)$ modulo $p^n\mathbb{Z}_p$ depends only on $x$ modulo $p^n\mathbb{Z}_p$.
:::

:::{prf:proposition} Invertible $p$-adic integers
:label: prop-p-adic-unit-groups

Let $U=\mathbb{Z}_p^\times$ and $U_n=1+p^n\mathbb{Z}_p$ for $n\geq1$.

1. The sets $U\supseteq U_1\supseteq U_2\supseteq\cdots$ are open compact subgroups of $\mathbb{Q}_p^\times$, and the subgroups $U_n$ form a basis of neighbourhoods of $1$.
1. For $n\geq1$ the reduction modulo $p^n$ induces an isomorphism $U/U_n\to(\mathbb{Z}/p^n)^\times$, and $1+p^na\mapsto a+p\mathbb{Z}_p$ induces an isomorphism from $U_n/U_{n+1}$ to the additive group $\mathbb{Z}_p/p\mathbb{Z}_p\cong\mathbb{Z}/p$.
1. The map $(n,u)\mapsto p^nu$ is an isomorphism of groups and a homeomorphism from $\mathbb{Z}\times U$ to $\mathbb{Q}_p^\times$, where $\mathbb{Z}$ is discrete.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-structure-p-adic-integers`(4) the set $U$ is the complement of $p\mathbb{Z}_p$ in $\mathbb{Z}_p$. An element of $U_n$ is not in $p\mathbb{Z}_p$, so it is in $U$, and $U_n$ is the kernel of the homomorphism $U\to(\mathbb{Z}_p/p^n\mathbb{Z}_p)^\times$. All these sets are open and closed in $\mathbb{Z}_p$, so they are compact. The set $U_n$ is the closed ball of radius $p^{-n}$ with centre $1$.

(2) If the class of $x\in\mathbb{Z}_p$ in $\mathbb{Z}_p/p^n\mathbb{Z}_p$ is invertible, then $x\notin p\mathbb{Z}_p$, and $x\in U$. So the homomorphism $U\to(\mathbb{Z}_p/p^n\mathbb{Z}_p)^\times$ is surjective, and the first statement follows from {prf:ref}`thm-structure-p-adic-integers`(3). We have $(1+p^na)(1+p^nb)=1+p^n(a+b+p^nab)$. So $1+p^na\mapsto a+p\mathbb{Z}_p$ is a surjective homomorphism from $U_n$ to $\mathbb{Z}_p/p\mathbb{Z}_p$ with
kernel $U_{n+1}$.

(3) The map is an isomorphism of groups by {prf:ref}`thm-structure-p-adic-integers`(2). It is continuous, and it maps the open subset $\{n\}\times V$, for an open subset $V$ of $U$, to the open set $p^nV$.
:::

:::{prf:proposition} Simultaneous approximation
:label: prop-simultaneous-approximation-rational-numbers

Let $S$ be a finite set of prime numbers, let $x_p\in\mathbb{Q}_p$ for $p\in S$, and let $\varepsilon>0$.

1. There is $x\in\mathbb{Q}$ with $|x-x_p|_p<\varepsilon$ for all $p\in S$ and $|x|_q\leq1$ for all prime numbers $q\notin S$.
1. For every real number $x_\infty$ there is $x\in\mathbb{Q}$ with $|x-x_p|_p<\varepsilon$ for all $p\in S$ and $|x-x_\infty|_\infty<\varepsilon$.

So the image of the diagonal map from $\mathbb{Q}$ to $\mathbb{R}\times\prod_{p\in S}\mathbb{Q}_p$ is dense.
:::

:::{prf:proof}
Let $P$ be the product of the elements of $S$, and let $n\geq0$ be such that $p^{-n}<\varepsilon$ for all $p\in S$.

(1) Let $j\geq0$ be such that $P^jx_p\in\mathbb{Z}_p$ for all $p\in S$. By {prf:ref}`thm-structure-p-adic-integers`(3) there are integers $a_p$ with $a_p-P^jx_p\in p^{n+j}\mathbb{Z}_p$, and by {prf:ref}`thm-chinese-remainder-integers` there is an integer $a$ with $a\equiv a_p$ modulo $p^{n+j}$ for all $p\in S$. Let $x=a/P^j$. Since $|P|_p=1/p$ for $p\in S$, we get
$|x-x_p|_p=p^j|a-P^jx_p|_p\leq p^{-n}<\varepsilon$. If $q\notin S$, then $|P|_q=1$ and $|x|_q=|a|_q\leq1$.

(2) Let $y$ be a rational number as in (1). We choose an integer $l\geq1$ with $l\equiv1$ modulo $P$ and $P^n/l<\varepsilon$. There is an integer $c$ with $|y+cP^n/l-x_\infty|_\infty<\varepsilon$. Let $x=y+cP^n/l$. For $p\in S$ the prime number $p$ does not divide $l$, so $|cP^n/l|_p\leq p^{-n}<\varepsilon$, and $|x-x_p|_p\leq\max\{|y-x_p|_p,|cP^n/l|_p\}<\varepsilon$.
:::

The second part also follows from {prf:ref}`thm-approximation-theorem`, because $\mathbb{Q}$ is dense in its completions. The first part contains in addition a condition for the prime numbers that are not in $S$.

% history

Neukirch and Roquette ascribe the $p$-adic numbers to Hensel (Chapter II, Section 1, p. 99 of
{cite}`Neukirch1999`; Introduction of {cite}`Roquette2002`). The History of
[](#sec-topological-fields) says more about his work. Roquette writes that the main motive of
Kürschák's axioms for absolute values was to provide a solid foundation for the $p$-adic fields of
Hensel (abstract of {cite}`Roquette2002`).

The books cited here introduce the $p$-adic numbers in different ways. Engler and Prestel define
$\mathbb{Q}_p$ as the completion of $\mathbb{Q}$ (Section 1.3 of {cite}`EnglerPrestel2005`), as
this page does. Neukirch starts with formal series of residue classes and then gives the
completion and the inverse limit (Chapter II, Sections 1 and 2 of {cite}`Neukirch1999`). Robert
defines the $p$-adic integers by their digits and $\mathbb{Q}_p$ as the field of fractions of
$\mathbb{Z}_p$ (Chapter 1, Sections 1 and 5 of {cite}`Robert2000`).

The proof of {prf:ref}`prop-rational-p-adic-expansions` is suggested by an exercise in the book of
Neukirch (Chapter II, Section 1, Exercise 1, p. 106 of {cite}`Neukirch1999`). It differs from that
of Robert, who follows the digits in the multiplication by the denominator. The first part of
{prf:ref}`prop-simultaneous-approximation-rational-numbers` is the strong approximation theorem
for $\mathbb{Q}$, which Cassels proves for all global fields (Section 15 of {cite}`Cassels1967`).
The second part is a special case of an approximation theorem that Engler and Prestel ascribe to
Artin and Whaples (Theorem 1.1.3 of {cite}`EnglerPrestel2005`).

% formalisation-note

In Mathlib the $p$-adic numbers are defined by Cauchy sequences of rational numbers in
`Mathlib/NumberTheory/Padics/PadicNumbers.lean` by Robert Y. Lewis, and
`Mathlib/NumberTheory/Padics/WithVal.lean` by Yakov Pechersky compares them with the completion for the
valuation. The $p$-adic integers are treated in `Mathlib/NumberTheory/Padics/PadicIntegers.lean` by Robert
Y. Lewis, Mario Carneiro, and Johan Commelin, the homomorphisms to $\mathbb{Z}/p^n$ and the universal property in
`Mathlib/NumberTheory/Padics/RingHoms.lean` by Johan Commelin and Robert Y. Lewis, and the compactness in
`Mathlib/NumberTheory/Padics/ProperSpace.lean` by Jou Glasheen and Kevin Buzzard. The approximation theorem
is in `Mathlib/Analysis/AbsoluteValue/Equivalence.lean` by Michael Stoll.

The isomorphism with the inverse limit is in Tau Ceti, in `TauCeti/NumberTheory/Padics/InverseLimit.lean` by
the Tau Ceti contributors, who also treat the groups $U_n$, in
`TauCeti/NumberTheory/Padics/PrincipalUnits.lean` and
`TauCeti/NumberTheory/Padics/CongruenceQuotients.lean`, and the cardinality of $\mathbb{Q}_p$, in
`TauCeti/NumberTheory/Padics/Cardinality.lean`. The homomorphism in
{prf:ref}`prop-p-adic-integers-power-series` is a case of the evaluation of power series in
`TauCeti/RingTheory/PowerSeries/Evaluation.lean`, and
{prf:ref}`prop-simultaneous-approximation-rational-numbers`(1) is a case of the strong approximation theorem
for number fields in `TauCeti/NumberTheory/NumberField/Global/Approximation/Strong.lean`. The expansions as
series of digits, the characterisation of the rational numbers among them, the kernel in
{prf:ref}`prop-p-adic-integers-power-series`, and {prf:ref}`prop-solutions-modulo-powers` were not found
in Mathlib or Tau Ceti.
