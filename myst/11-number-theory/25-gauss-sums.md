(sec-gauss-sums)=
# Gauss sums

A Gauss sum is a finite sum of roots of unity, each multiplied by a value of a Dirichlet
character. For a Dirichlet character $\chi$ modulo $N$ it is the sum of the products
$\chi(a)\,e^{2\pi ia/N}$ over the integers $a$ from $1$ to $N$. Gauss sums are used to expand a
primitive character into exponential functions, and the Gauss sum of a primitive character modulo
$N$ has the absolute value $\sqrt N$. These two facts give bounds for sums of the values of a
character over intervals.

For example, the Gauss sum of the Legendre symbol modulo $5$ is
$e^{2\pi i/5}-e^{4\pi i/5}-e^{6\pi i/5}+e^{8\pi i/5}=2\cos\frac{2\pi}5-2\cos\frac{4\pi}5=\sqrt5$.

This page contains the following statements.

- {prf:ref}`def-gauss-sum`: Gauss sums of Dirichlet characters.
- {prf:ref}`prop-gauss-sum-rules`: rules for Gauss sums.
- {prf:ref}`thm-gauss-sum-primitive`: Gauss sums of primitive characters and their absolute value.
- {prf:ref}`prop-gauss-sum-imprimitive`: Gauss sums of imprimitive characters.
- {prf:ref}`thm-quadratic-gauss-sum`: the Gauss sum of the Legendre symbol, with its sign.
- {prf:ref}`def-jacobi-sum`: Jacobi sums.
- {prf:ref}`prop-jacobi-sums`: Jacobi sums and Gauss sums.
- {prf:ref}`thm-polya-vinogradov`: the Pólya–Vinogradov inequality.

Throughout, $N$ is a positive integer, and $\chi$ is a Dirichlet character modulo $N$ ({prf:ref}`def-dirichlet-character`). The function
$a\mapsto e^{2\pi ia/N}$ on the integers depends only on $a$ modulo $N$, and it takes sums to products. For every integer $k$,

$$
\sum_{a=1}^Ne^{2\pi ika/N}=
\begin{cases}
N&\text{if $N\mid k$,}\\
0&\text{otherwise,}
\end{cases}
$$ (eq-additive-orthogonality)
because the sum does not change if it is multiplied by $e^{2\pi ik/N}$.

:::{prf:definition} Gauss sum
:label: def-gauss-sum

For an integer $n$ let
$$
\tau(\chi,n)=\sum_{a=1}^N\chi(a)\,e^{2\pi ian/N}.
$$
The number $\tau(\chi)=\tau(\chi,1)$ is the *Gauss sum* of $\chi$.
:::

The terms depend only on the residue class of $a$ modulo $N$. So $a$ can run through any representatives of the residue classes modulo $N$.
For $N=1$ we have $\tau(\chi,n)=1$ for all $n$.

:::{prf:proposition} Rules for Gauss sums
:label: prop-gauss-sum-rules

Let $\chi$ be a Dirichlet character modulo $N$.

1. Let $m$ and $n$ be integers, and let $m$ be coprime to $N$. Then $\tau(\chi,mn)=\overline{\chi(m)}\,\tau(\chi,n)$. In particular
   $\tau(\chi,m)=\overline{\chi(m)}\,\tau(\chi)$.
1. We have $\overline{\tau(\chi)}=\chi(-1)\,\tau(\overline\chi)$.
1. Let $M$ be a positive integer that is coprime to $N$, and let $\psi$ be a Dirichlet character modulo $M$. The Gauss sum of the
   Dirichlet character $\psi\chi$ modulo $MN$ is
   $$
   \tau(\psi\chi)=\psi(N)\,\chi(M)\,\tau(\psi)\,\tau(\chi).
   $$
1. We have $\sum_{n=1}^N|\tau(\chi,n)|^2=N\varphi(N)$.

:::

:::{prf:proof}
(1) If $a$ runs through representatives of the residue classes modulo $N$, so does $b=am$, because $m$ is invertible modulo $N$. We have
$\chi(a)=\overline{\chi(m)}\,\chi(am)$, so
$\tau(\chi,mn)=\sum_a\chi(a)e^{2\pi iamn/N}=\overline{\chi(m)}\sum_b\chi(b)e^{2\pi ibn/N}$.

(2) We replace $a$ by $-a$ in $\overline{\tau(\chi)}=\sum_a\overline{\chi(a)}\,e^{-2\pi ia/N}$ and use $\overline{\chi(-1)}=\chi(-1)$.

(3) By {prf:ref}`thm-chinese-remainder-integers` the integers $aN+bM$ with $1\leq a\leq M$ and $1\leq b\leq N$ represent all residue
classes modulo $MN$. For $c=aN+bM$ we have $\psi(c)\chi(c)=\psi(aN)\chi(bM)$ and $e^{2\pi ic/(MN)}=e^{2\pi ia/M}e^{2\pi ib/N}$. The claim
follows when we sum over $a$ and $b$.

(4) By {eq}`eq-additive-orthogonality`,
$$
\sum_{n=1}^N|\tau(\chi,n)|^2=\sum_{a=1}^N\sum_{b=1}^N\chi(a)\overline{\chi(b)}\sum_{n=1}^Ne^{2\pi i(a-b)n/N}=N\sum_{a=1}^N|\chi(a)|^2=N\varphi(N).
$$
:::

:::{prf:theorem} Gauss sums of primitive characters
:label: thm-gauss-sum-primitive

Let $\chi$ be primitive.

1. For all integers $n$ we have $\tau(\chi,n)=\overline{\chi(n)}\,\tau(\chi)$. So $\tau(\chi,n)=0$ if $n$ is not coprime to $N$.
1. We have $|\tau(\chi)|=\sqrt N$ and $\tau(\chi)\,\tau(\overline\chi)=\chi(-1)N$.
1. For all integers $n$,
   $$
   \chi(n)=\frac1{\tau(\overline\chi)}\sum_{a=1}^N\overline{\chi(a)}\,e^{2\pi ian/N}.
   $$

:::

:::{prf:proof}
(1) If $n$ is coprime to $N$, this is {prf:ref}`prop-gauss-sum-rules`(1). Let $g=\gcd(n,N)>1$. The number $\frac Ng$ is smaller than
$N$, so it is not an induced modulus of $\chi$. By {prf:ref}`prop-induced-modulus`(2) there is an integer $u$ that is coprime to $N$
with $u\equiv1\pmod{\frac Ng}$ and $\chi(u)\neq1$. Since $g\mid n$, the product $(u-1)n$ is divisible by $N$, so $un\equiv n\pmod N$. Hence
$\tau(\chi,n)=\tau(\chi,un)=\overline{\chi(u)}\,\tau(\chi,n)$ by {prf:ref}`prop-gauss-sum-rules`(1), and $\tau(\chi,n)=0$.

(2) By (1), $\sum_{n=1}^N|\tau(\chi,n)|^2=\varphi(N)|\tau(\chi)|^2$. With {prf:ref}`prop-gauss-sum-rules`(4) we get
$|\tau(\chi)|^2=N$. By {prf:ref}`prop-gauss-sum-rules`(2), $\tau(\chi)\tau(\overline\chi)=\chi(-1)\tau(\chi)\overline{\tau(\chi)}=\chi(-1)N$.

(3) The character $\overline\chi$ is primitive by {prf:ref}`thm-primitive-character`(4). By (1) for $\overline\chi$ the sum is
$\tau(\overline\chi,n)=\chi(n)\tau(\overline\chi)$, and $\tau(\overline\chi)\neq0$ by (2).
:::

:::{prf:proposition} Gauss sums of imprimitive characters
:label: prop-gauss-sum-imprimitive

Let $f$ be the conductor of $\chi$, and let $\chi^*$ be the primitive character modulo $f$ that induces $\chi$. Then
$$
\tau(\chi)=\mu\Bigl(\frac Nf\Bigr)\,\chi^*\Bigl(\frac Nf\Bigr)\,\tau(\chi^*).
$$
In particular, the Gauss sum of the principal character modulo $N$ is $\mu(N)$.
:::

:::{prf:proof}
Let $r=\frac Nf$. By {prf:ref}`thm-moebius-convolution`(1) the sum $\sum_{d\mid\gcd(a,N)}\mu(d)$ is $1$ if $a$ is coprime to $N$, and it is
$0$ otherwise. So
$$
\tau(\chi)=\sum_{a=1}^N\chi^*(a)\,e^{2\pi ia/N}\sum_{d\mid\gcd(a,N)}\mu(d)
=\sum_{d\mid N}\mu(d)\,\chi^*(d)\,S_d,
$$
where $S_d$ is the sum of $\chi^*(b)\,e^{2\pi ibd/N}$ over $b=1,\dots,\frac Nd$ and $a=bd$. Only the divisors $d$ of $N=fr$ that are coprime to $f$ contribute, and they divide $r$. For such a $d$ we write $b=c+fk$ with
$1\leq c\leq f$ and $0\leq k<\frac rd$ and get
$$
S_d=\sum_{c=1}^f\chi^*(c)\,e^{2\pi icd/N}\sum_{k=0}^{r/d-1}e^{2\pi ikd/r}.
$$
By {eq}`eq-additive-orthogonality`, with $\frac rd$ in place of $N$, the inner sum is $0$ if $d\neq r$. For $d=r$ we have $S_r=\tau(\chi^*)$. So if $r$ is
coprime to $f$, then $\tau(\chi)=\mu(r)\chi^*(r)\tau(\chi^*)$. If $r$ is not coprime to $f$, then $\tau(\chi)=0$ and $\chi^*(r)=0$.
:::

:::{prf:theorem} The quadratic Gauss sum
:label: thm-quadratic-gauss-sum

Let $p$ be an odd prime number, and let $\chi$ be the Legendre symbol modulo $p$, $\chi(a)=\bigl(\frac ap\bigr)$. Then
$$
\tau(\chi)=\sum_{a=1}^{p-1}\Bigl(\frac ap\Bigr)e^{2\pi ia/p}=\sum_{x=0}^{p-1}e^{2\pi ix^2/p}=
\begin{cases}
\sqrt p&\text{if $p\equiv1\pmod4$,}\\
i\sqrt p&\text{if $p\equiv3\pmod4$.}
\end{cases}
$$
In particular $\tau(\chi)^2=(-1)^{(p-1)/2}p$.
:::

:::{prf:proof}
By {prf:ref}`prop-legendre-symbol-properties`(2) exactly $1+\bigl(\frac ap\bigr)$ of the integers $x=0,\dots,p-1$ satisfy
$x^2\equiv a\pmod p$. So the sum over $x$ is $\sum_{a=1}^p\bigl(1+\bigl(\frac ap\bigr)\bigr)e^{2\pi ia/p}$, and this is $\tau(\chi)$ by {eq}`eq-additive-orthogonality`. The
character $\chi$ is real, and it is primitive by {prf:ref}`prop-jacobi-dirichlet-character`(2). So
$\tau(\chi)^2=\bigl(\frac{-1}p\bigr)p=(-1)^{(p-1)/2}p$ by {prf:ref}`thm-gauss-sum-primitive`(2) and
{prf:ref}`prop-legendre-symbol-properties`(4). It remains to determine the sign.

Let $m=\frac{p-1}2$ and $\zeta=e^{2\pi i/p}$, and let
$$
P=\prod_{k=1}^m\bigl(\zeta^{2k-1}-\zeta^{-(2k-1)}\bigr)=\prod_{k=1}^m2i\sin\frac{2\pi(2k-1)}p.
$$
We show first that $P^2=(-1)^mp$, then that $P$ has the value claimed for $\tau(\chi)$, and at last that $\tau(\chi)=P$.

From $1+X+\dots+X^{p-1}=\prod_{j=1}^{p-1}(X-\zeta^j)$ we get $p=\prod_{j=1}^{p-1}(1-\zeta^j)$. The $p-1$ integers $\pm(2k-1)$ with
$1\leq k\leq m$ are pairwise incongruent modulo $p$, since the numbers $2k-1$ are the odd ones among $1,\dots,p-1$ and the numbers $p-(2k-1)$
are the even ones. So the integers $\pm2(2k-1)$ represent all nonzero residue classes modulo $p$, and
$$
\begin{aligned}
p&=\prod_{k=1}^m\bigl(1-\zeta^{2(2k-1)}\bigr)\bigl(1-\zeta^{-2(2k-1)}\bigr)\\
&=\prod_{k=1}^m\bigl(\zeta^{-(2k-1)}-\zeta^{2k-1}\bigr)\bigl(\zeta^{2k-1}-\zeta^{-(2k-1)}\bigr)=(-1)^mP^2.
\end{aligned}
$$

The number $\sin\frac{2\pi(2k-1)}p$ with $1\leq k\leq m$ is negative if $2(2k-1)>p$, that is, if $k>\frac{p+2}4$, and it is positive
otherwise. If $p=4l+1$, then $m=2l$, and the negative factors are those with $l+1\leq k\leq 2l$. Their number is $l$, so
$P=i^{2l}(-1)^l|P|=|P|=\sqrt p$. If $p=4l+3$, then $m=2l+1$, and the negative factors are those with $l+2\leq k\leq2l+1$. Their number is again
$l$, so $P=i^{2l+1}(-1)^l|P|=i\sqrt p$.

We have $\tau(\chi)^2=P^2$, so $\tau(\chi)=P$ or $\tau(\chi)=-P$. To exclude the second case we compute in the ring $\mathbb{Z}[\zeta]$ modulo
powers of the element $\lambda=1-\zeta$. For $j$ not divisible by $p$ the quotient $\frac{1-\zeta^j}{1-\zeta}$ is a unit of
$\mathbb{Z}[\zeta]$: we can take $j\geq1$, so it is $1+\zeta+\dots+\zeta^{j-1}$, and its inverse is of the same form, because
$\zeta=(\zeta^j)^k$ for an integer $k\geq1$ with $jk\equiv1\pmod p$. Hence $p=\prod_{j=1}^{p-1}(1-\zeta^j)=\eta\lambda^{p-1}$ with a unit
$\eta$. In particular $\lambda^{m+1}\mid p$, since $m+1\leq p-1$.

For $j\geq1$ we have $\zeta^j=(1-\lambda)^j\equiv1-j\lambda\pmod{\lambda^2}$. So
$$
P=\prod_{k=1}^m\zeta^{-(2k-1)}\bigl(\zeta^{2(2k-1)}-1\bigr)\equiv\prod_{k=1}^m\bigl(-2(2k-1)\lambda\bigr)=(-1)^mc\,\lambda^m\pmod{\lambda^{m+1}}
$$
with the integer $c=2^m\cdot1\cdot3\cdots(p-2)$. Since $2^m\,m!=2\cdot4\cdots(p-1)$, we have $c\,m!=(p-1)!\equiv-1\pmod p$ by
{prf:ref}`thm-wilson`. On the other hand,
$$
\tau(\chi)=\sum_{j=1}^{p-1}\Bigl(\frac jp\Bigr)(1-\lambda)^j=\sum_{r=0}^{p-1}(-1)^rc_r\lambda^r
\quad\text{with}\quad
c_r=\sum_{j=1}^{p-1}\Bigl(\frac jp\Bigr)\binom jr.
$$
By {prf:ref}`thm-euler-criterion`, $r!\,c_r\equiv\sum_{j=1}^{p-1}j^m\,j(j-1)\cdots(j-r+1)\pmod p$. The polynomial
$X^m\,X(X-1)\cdots(X-r+1)$ has the leading term $X^{m+r}$, and it contains only powers $X^s$ with $m\leq s\leq m+r$. For $1\leq s<p-1$ the sum
$\sum_{j=1}^{p-1}j^s$ is divisible by $p$: if $g$ is a primitive root modulo $p$, then multiplication by $g^s\not\equiv1$ does not change
the sum modulo $p$. For $s=p-1$ the sum is congruent to $p-1$. So $c_r\equiv0\pmod p$ for $0\leq r<m$, and $m!\,c_m\equiv-1\pmod p$. Hence
$c_m\equiv c\pmod p$. Since $\lambda^{m+1}\mid p$, we get
$$
\tau(\chi)\equiv(-1)^mc_m\lambda^m\equiv(-1)^mc\,\lambda^m\equiv P\pmod{\lambda^{m+1}}.
$$

Assume that $\tau(\chi)=-P$. Then $2P=\lambda^{m+1}\beta$ with $\beta\in\mathbb{Z}[\zeta]$. We square this equation and use
$P^2=(-1)^mp=(-1)^m\eta\lambda^{p-1}$ and $2(m+1)=p+1$. It follows that $4(-1)^m\eta=\lambda^2\beta^2$, so $\lambda\mid4$. Also $\lambda\mid p$,
and $4$ and $p$ are coprime integers, so $\lambda$ is a unit. Then $p=\eta\lambda^{p-1}$ is a unit of $\mathbb{Z}[\zeta]$, and
$\frac1p\in\mathbb{Z}[\zeta]$. But the elements of $\mathbb{Z}[\zeta]$ are integral over $\mathbb{Z}$ by
{prf:ref}`cor-integral-closure-is-a-ring`, and a rational number that is integral over $\mathbb{Z}$ is an integer by
{prf:ref}`prop-integrally-closed-domains`(1). This is a contradiction. So $\tau(\chi)=P$.
:::

By {prf:ref}`thm-gauss-sum-primitive`(1) the sum $\tau(\chi,n)$ for the Legendre symbol $\chi$ is $-\tau(\chi)$ if $n$ is a
quadratic nonresidue modulo $p$. So the sign of $\tau(\chi)$ depends on the choice of the root of unity $e^{2\pi i/p}$, and it cannot be
found by algebraic manipulations that hold for all primitive $p$-th roots of unity.

:::{prf:definition} Jacobi sum
:label: def-jacobi-sum

Let $p$ be a prime number, and let $\chi$ and $\psi$ be Dirichlet characters modulo $p$. The *Jacobi sum* of $\chi$ and $\psi$ is
$$
J(\chi,\psi)=\sum_{a=1}^p\chi(a)\,\psi(1-a).
$$
:::

:::{prf:proposition} Jacobi sums and Gauss sums
:label: prop-jacobi-sums

Let $p$ be a prime number, and let $\chi$ and $\psi$ be Dirichlet characters modulo $p$ that are not principal.

1. If $\chi\psi$ is not principal, then $\tau(\chi)\,\tau(\psi)=J(\chi,\psi)\,\tau(\chi\psi)$, and so $|J(\chi,\psi)|=\sqrt p$.
1. We have $J(\chi,\overline\chi)=-\chi(-1)$.
1. Let $p\equiv1\pmod4$. There is a Dirichlet character $\chi$ modulo $p$ that takes only the values $0$, $1$, $-1$, $i$, and $-i$ and
   whose square is not principal. For such a $\chi$ we have $J(\chi,\chi)=x+iy$ with integers $x$ and $y$, and $x^2+y^2=p$.

:::

:::{prf:proof}
Let $\zeta=e^{2\pi i/p}$. A Dirichlet character modulo $p$ that is not principal is primitive, because its conductor divides $p$ and is not
$1$ by {prf:ref}`thm-primitive-character`(4).

(1) We put $a+b=c$ in the product of the two sums and get
$$
\tau(\chi)\,\tau(\psi)=\sum_{a=1}^p\sum_{b=1}^p\chi(a)\psi(b)\,\zeta^{a+b}=\sum_{c=1}^p\zeta^c\sum_{a=1}^p\chi(a)\,\psi(c-a).
$$
For $c=p$ the inner sum is $\psi(-1)\sum_a(\chi\psi)(a)=0$ by {prf:ref}`thm-dirichlet-character-orthogonality`(1). For $c<p$ we write
$a\equiv cx\pmod p$, where $x$ runs through the residue classes modulo $p$, and the inner sum is $\chi(c)\psi(c)J(\chi,\psi)$. So the product is
$J(\chi,\psi)\,\tau(\chi\psi)$. By {prf:ref}`thm-gauss-sum-primitive`(2) the three Gauss sums have the absolute value $\sqrt p$.

(2) In the field $\mathbb{Z}/p\mathbb{Z}$ the map $a\mapsto a(1-a)^{-1}$ is a bijection from the elements $a\neq1$ to the elements $b\neq-1$,
with the inverse map $b\mapsto b(1+b)^{-1}$. For $a\not\equiv1$ and $b\equiv a(1-a)^{-1}$ we have $\chi(a)\overline{\chi(1-a)}=\chi(b)$. So
$J(\chi,\overline\chi)$ is the sum of $\chi(b)$ over all residue classes $b\neq-1$, and this is $-\chi(-1)$ by
{prf:ref}`thm-dirichlet-character-orthogonality`(1).

(3) Let $g$ be a primitive root modulo $p$ ({prf:ref}`thm-primitive-roots-prime`). Every integer that is not divisible by $p$ is congruent
to a power $g^k$, and $k$ is unique modulo $p-1$ ({prf:ref}`prop-order-properties`(1)). Since $4\mid p-1$, there is a Dirichlet
character $\chi$ with $\chi(g^k)=i^k$ for all $k\geq0$. Its square has the value $-1$ at $g$. The values of $\chi$ are in the ring
$\mathbb{Z}[i]=\{x+iy:x,y\in\mathbb{Z}\}$, so $J(\chi,\chi)=x+iy$ with integers $x$ and $y$. By (1), $x^2+y^2=|J(\chi,\chi)|^2=p$.
:::

Part (3) gives another proof that every prime number $p\equiv1\pmod4$ is a sum of two squares; see [](#sec-sums-of-squares).

:::{prf:theorem} Pólya–Vinogradov inequality
:label: thm-polya-vinogradov

Let $\chi$ be a Dirichlet character modulo $N$ that is not principal, and let $M$ and $K\geq0$ be integers.

1. If $\chi$ is primitive, then
   $$
   \Bigl|\sum_{n=M+1}^{M+K}\chi(n)\Bigr|<\sqrt N\log N.
   $$
1. In general the absolute value of the sum is less than $2\sqrt N\log N$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-gauss-sum-primitive`(3),
$$
\sum_{n=M+1}^{M+K}\chi(n)=\frac1{\tau(\overline\chi)}\sum_{a=1}^{N-1}\overline{\chi(a)}\sum_{n=M+1}^{M+K}e^{2\pi ian/N};
$$
the term with $a=N$ is $0$, because $N\geq2$. For $1\leq a<N$ the inner sum is geometric, and its absolute value is
$$
\Bigl|\frac{e^{2\pi iaK/N}-1}{e^{2\pi ia/N}-1}\Bigr|\leq\frac2{2\sin(\pi a/N)}=\frac1{\sin(\pi a/N)}.
$$
Since $|\tau(\overline\chi)|=\sqrt N$, the absolute value of the sum in question is at most
$\frac1{\sqrt N}\sum_{a=1}^{N-1}\frac1{\sin(\pi a/N)}$. The function $h(x)=\frac1{\sin(\pi x)}$ is convex on the interval $(0,1)$, so its
value at the midpoint of an interval is at most its mean value over the interval. We apply this to the intervals
$\bigl[\frac{2a-1}{2N},\frac{2a+1}{2N}\bigr]$ and use $h(1-x)=h(x)$, and then $\sin(\pi x)>2x$ for $0<x<\frac12$. This gives
$$
\begin{aligned}
\sum_{a=1}^{N-1}h\Bigl(\frac aN\Bigr)&\leq N\int_{1/(2N)}^{1-1/(2N)}h(x)\,dx=2N\int_{1/(2N)}^{1/2}h(x)\,dx\\
&<2N\int_{1/(2N)}^{1/2}\frac{dx}{2x}=N\log N.
\end{aligned}
$$

(2) Let $f$ be the conductor of $\chi$, let $\chi^*$ be the primitive character modulo $f$ that induces $\chi$, and let $r=\frac Nf$. We have
$f\geq2$ by {prf:ref}`thm-primitive-character`(4). If $n$ is coprime to $f$, then $n$ is coprime to $N$ if and only if it is coprime
to $r$. So by {prf:ref}`thm-moebius-convolution`(1),
$$
\sum_{n=M+1}^{M+K}\chi(n)=\sum_{n=M+1}^{M+K}\chi^*(n)\sum_{d\mid\gcd(n,r)}\mu(d)
=\sum_{d\mid r}\mu(d)\,\chi^*(d)\sum_{\frac Md<k\leq\frac{M+K}d}\chi^*(k).
$$
By (1) each inner sum has an absolute value less than $\sqrt f\log f$. For every positive divisor $d$ of $r$ one of the numbers $d$ and
$\frac rd$ is at most $\sqrt r$, so $r$ has at most $2\sqrt r$ positive divisors. So the absolute value of the sum is less than
$2\sqrt r\sqrt f\log f\leq2\sqrt N\log N$.
:::

For large $N$ these bounds are much smaller than the bound $\frac{\varphi(N)}2$ of {prf:ref}`thm-dirichlet-character-orthogonality`(3). For the Legendre
symbol modulo $p$, part (1) says that an interval with $K$ integers contains $\frac K2$ quadratic residues modulo $p$ up to an error of at most
$\sqrt p\log p$ plus the number of multiples of $p$ in the interval.

% history

Gauss determined the sign of the quadratic Gauss sum after many unsuccessful attempts. He remarked
that every proof has to use the order of the $p$-th roots of unity that the exponential function
provides (Chapter 2, pp. 12–13 of {cite}`Davenport1980`). Dirichlet gave a proof in 1835 with the
summation formula of Poisson, which treats the sums $\sum_{n=0}^{N-1}e^{2\pi in^2/N}$ for all $N$
together (Chapter 2, pp. 13–16 of {cite}`Davenport1980`). The book of Iwaniec and Kowalski derives
the law of quadratic reciprocity from these sums (Section 3.5, Theorems 3.3–3.5 of
{cite}`IwaniecKowalski2004`).

The formula for $\chi(n)$ in {prf:ref}`thm-gauss-sum-primitive` is a step in the proof of the
functional equation of the Dirichlet $L$-functions (Chapter 9 of {cite}`Davenport1980`; Chapter
VII, Section 2 of {cite}`Neukirch1999`).

Pólya and Vinogradov proved an inequality like the one of {prf:ref}`thm-polya-vinogradov`
independently in 1918 (Chapter 23, p. 135 of {cite}`Davenport1980`). Pólya treats primitive
characters, and asymptotically his bound is better, with the factor $\frac1\pi$ (pp. 22 and 25 of
{cite}`Polya1918`). The bound $\sqrt N\log N$ for primitive characters and an elementary argument
for it are due to Schur, in the same year (pp. 31–32 of {cite}`Schur1918`). The form of the
argument given here, with the estimate by a convex function, and the case of the other characters
are in Davenport's book (Chapter 23, pp. 135–137 of {cite}`Davenport1980`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the Gauss sum of a multiplicative character and an
additive character of a finite commutative ring is in `Mathlib/NumberTheory/GaussSum.lean` (by Michael Stoll). The rule for
primitive Dirichlet characters is in `Mathlib/NumberTheory/DirichletCharacter/GaussSum.lean` (by David Loeffler), and the absolute
value of their Gauss sums is in `Mathlib/NumberTheory/LSeries/Nonvanishing.lean` (by Michael Stoll, David Loeffler, and Terence
Tao), where it is derived from the functional equation of the $L$-function. Jacobi sums are in
`Mathlib/NumberTheory/JacobiSum/Basic.lean` (by Michael Stoll). Several results are in Tau Ceti (by the Tau Ceti contributors):
the Gauss sums of products and of imprimitive characters, in the folder `TauCeti/NumberTheory/DirichletCharacter/GaussSum`, the
value of the quadratic Gauss sum, in `TauCeti/NumberTheory/LegendreSymbol/QuadraticChar/GaussSum.lean`, the absolute value of a
Jacobi sum, in `TauCeti/NumberTheory/JacobiSum/Norm.lean`, and the Pólya–Vinogradov inequality with a slightly larger bound, in
`TauCeti/NumberTheory/DirichletCharacter/PolyaVinogradov.lean`.
