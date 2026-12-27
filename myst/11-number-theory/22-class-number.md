(sec-class-number-of-number-fields)=
# The class number of a number field

The class number of a number field $K$ is the order of the ideal class group of its ring of
integers. This group is always finite, and its order measures how far the ring of integers is from
being a principal ideal domain: the class number is $1$ if and only if every ideal of the ring is
principal. For example, the class number of $\mathbb{Q}(i)$ is $1$, and the class number of
$\mathbb{Q}(\sqrt{-5})$ is $2$, so that $\mathbb{Z}[\sqrt{-5}\,]$ is not a principal ideal domain.
The proof of the finiteness finds in every class an ideal whose norm, that is, the number of
residue classes modulo the ideal, is at most a number that depends only on the degree, the
discriminant, and the number of complex places of $K$. Only finitely many ideals have so small a
norm.

This page contains

- the norm of an ideal ({prf:ref}`def-ideal-norm`), its multiplicativity ({prf:ref}`thm-ideal-norm-multiplicative`), its relation to the norm of elements and to discriminants ({prf:ref}`prop-ideal-norm-rules`), and the norms of prime ideals ({prf:ref}`prop-prime-ideal-norms`);
- elements of small norm in ideals ({prf:ref}`thm-minkowski-bound`), found with the volume of a convex body ({prf:ref}`lem-volume-trace-body`) and Minkowski's theorem on lattice points ({prf:ref}`thm-minkowski-convex-body`);
- the finiteness of the class number ({prf:ref}`thm-class-number-finite`);
- a lower bound for the discriminant ({prf:ref}`thm-discriminant-lower-bound`), and the theorem that, up to isomorphism, there are only finitely many number fields with bounded discriminant ({prf:ref}`thm-finitely-many-fields`);
- the class numbers of some fields of small discriminant ({prf:ref}`ex-class-numbers`).

**Conventions.** On this page $K$ is a number field of degree $n$ with the signature $(r_1,r_2)$, $\mathcal{O}_K$ is its ring of integers, and $d_K$ is its discriminant. We write $\operatorname{N}(x)$ for the norm $\operatorname{N}_{K/\mathbb{Q}}(x)$ of an element $x\in K$. The infinite places $v$, the numbers $n_v$, the space
$K_{\mathbb{R}}$, and the canonical embedding $j\colon K\to K_{\mathbb{R}}$ are those of {prf:ref}`def-infinite-places` and {prf:ref}`def-canonical-embedding`. The *volume* of a subset of $K_{\mathbb{R}}=\mathbb{R}^n$ is its Lebesgue measure.

:::{prf:definition} Norm of an ideal
:label: def-ideal-norm

The *norm* of a nonzero ideal $\mathfrak{a}$ of $\mathcal{O}_K$ is the number $\operatorname{N}(\mathfrak{a})=|\mathcal{O}_K/\mathfrak{a}|$ of its residue classes. It is finite by {prf:ref}`thm-integral-bases`(2). We have $\operatorname{N}(\mathfrak{a})=1$ if and only if $\mathfrak{a}=\mathcal{O}_K$.
:::

:::{prf:theorem} Multiplicativity of the norm of ideals
:label: thm-ideal-norm-multiplicative

For nonzero ideals $\mathfrak{a}$ and $\mathfrak{b}$ of $\mathcal{O}_K$ we have $\operatorname{N}(\mathfrak{a}\mathfrak{b})=\operatorname{N}(\mathfrak{a})\operatorname{N}(\mathfrak{b})$. So the norm has exactly one extension to a homomorphism, also denoted by $\operatorname{N}$, from the group of the nonzero fractional ideals of
$\mathcal{O}_K$ into the multiplicative group of the positive rational numbers.
:::

:::{prf:proof}
The ring $\mathcal{O}_K$ is a Dedekind domain by {prf:ref}`prop-ring-of-integers`(4). So $\mathfrak{b}$ is a product of prime ideals ({prf:ref}`thm-dedekind-ideals`), and it suffices to prove $\operatorname{N}(\mathfrak{a}\mathfrak{p})=\operatorname{N}(\mathfrak{a})\operatorname{N}(\mathfrak{p})$ for a nonzero prime ideal
$\mathfrak{p}$. Since $\mathfrak{a}\mathfrak{p}\subseteq\mathfrak{a}\subseteq\mathcal{O}_K$, we have $\operatorname{N}(\mathfrak{a}\mathfrak{p})=\operatorname{N}(\mathfrak{a})\cdot(\mathfrak{a}:\mathfrak{a}\mathfrak{p})$. So we have to show that $(\mathfrak{a}:\mathfrak{a}\mathfrak{p})=\operatorname{N}(\mathfrak{p})$.

The ideal $\mathfrak{a}$ is invertible, so $\mathfrak{a}\mathfrak{p}\neq\mathfrak{a}$. Let $b\in\mathfrak{a}$ with $b\notin\mathfrak{a}\mathfrak{p}$, and let $\mathfrak{c}=b\mathcal{O}_K+\mathfrak{a}\mathfrak{p}$. Then $\mathfrak{a}\mathfrak{p}\subsetneq\mathfrak{c}\subseteq\mathfrak{a}$, and the multiplication by $\mathfrak{a}^{-1}$ gives
$\mathfrak{p}\subsetneq\mathfrak{c}\mathfrak{a}^{-1}\subseteq\mathcal{O}_K$. As $\mathfrak{p}$ is a maximal ideal, $\mathfrak{c}\mathfrak{a}^{-1}=\mathcal{O}_K$ and $\mathfrak{c}=\mathfrak{a}$. So the homomorphism of $\mathcal{O}_K$-modules from $\mathcal{O}_K$ to $\mathfrak{a}/\mathfrak{a}\mathfrak{p}$ that takes $y$ to the class of $yb$ is surjective. Its kernel
contains $\mathfrak{p}$, and it does not contain $1$. So the kernel is $\mathfrak{p}$, and $\mathcal{O}_K/\mathfrak{p}$ and $\mathfrak{a}/\mathfrak{a}\mathfrak{p}$ have the same number of elements.

Every nonzero fractional ideal can be written as $\mathfrak{a}\mathfrak{b}^{-1}$ with ideals $\mathfrak{a}$ and $\mathfrak{b}$ of $\mathcal{O}_K$. The value of an extension at it must be $\operatorname{N}(\mathfrak{a})/\operatorname{N}(\mathfrak{b})$. If $\mathfrak{a}\mathfrak{b}^{-1}=\mathfrak{a}_1\mathfrak{b}_1^{-1}$, then
$\mathfrak{a}\mathfrak{b}_1=\mathfrak{a}_1\mathfrak{b}$, and hence $\operatorname{N}(\mathfrak{a})\operatorname{N}(\mathfrak{b}_1)=\operatorname{N}(\mathfrak{a}_1)\operatorname{N}(\mathfrak{b})$. So this value is well defined, and it gives a homomorphism.
:::

:::{prf:proposition} Norm, index, and discriminant
:label: prop-ideal-norm-rules

Let $\mathfrak{a}$ be a nonzero fractional ideal of $\mathcal{O}_K$.

1. For every nonzero $x\in K$ we have $\operatorname{N}(x\mathcal{O}_K)=|\operatorname{N}(x)|$.
1. If $\mathfrak{b}\subseteq\mathfrak{a}$ is another nonzero fractional ideal, then $(\mathfrak{a}:\mathfrak{b})=\operatorname{N}(\mathfrak{b})/\operatorname{N}(\mathfrak{a})$.
1. We have $d(\mathfrak{a})=\operatorname{N}(\mathfrak{a})^2d_K$, and $j(\mathfrak{a})$ is a lattice in $K_{\mathbb{R}}$ with the covolume $2^{-r_2}\operatorname{N}(\mathfrak{a})\sqrt{|d_K|}$.
1. If $\mathfrak{a}\subseteq\mathcal{O}_K$, then $\operatorname{N}(\mathfrak{a})\in\mathfrak{a}$.

:::

:::{prf:proof}
(1) First let $x\in\mathcal{O}_K$, and let $w_1,\dots,w_n$ be an integral basis. Then $xw_1,\dots,xw_n$ is a $\mathbb{Z}$-basis of $x\mathcal{O}_K$. The matrix that expresses it by $w_1,\dots,w_n$ is the matrix of the multiplication by $x$. Its determinant is $\operatorname{N}(x)$. So (1) follows from
{prf:ref}`lem-subgroups-free-abelian-group`(3). In general $x=y/z$ with $y,z\in\mathcal{O}_K$, and both sides of (1) are multiplicative.

(2) There is an integer $m\geq1$ with $m\mathfrak{a}\subseteq\mathcal{O}_K$, because $\mathfrak{a}$ is finitely generated as a group ({prf:ref}`thm-integral-bases`) and by {prf:ref}`prop-ring-of-integers`(2). The index $(\mathfrak{a}:\mathfrak{b})=(m\mathfrak{a}:m\mathfrak{b})$ is
$\operatorname{N}(m\mathfrak{b})/\operatorname{N}(m\mathfrak{a})=\operatorname{N}(\mathfrak{b})/\operatorname{N}(\mathfrak{a})$.

(3) With $m$ as in (2), {prf:ref}`prop-discriminant-index`(1) gives $d(m\mathfrak{a})=\operatorname{N}(m\mathfrak{a})^2d_K$. Here $\operatorname{N}(m\mathfrak{a})=m^n\operatorname{N}(\mathfrak{a})$ by (1) and {prf:ref}`prop-trace-norm-rules`(2), and $d(m\mathfrak{a})=m^{2n}d(\mathfrak{a})$ by
{prf:ref}`prop-discriminant-rules`(1). This proves the first statement, and the second one follows from {prf:ref}`thm-canonical-embedding-covolume`(2).

(4) The additive group $\mathcal{O}_K/\mathfrak{a}$ has $\operatorname{N}(\mathfrak{a})$ elements. So $\operatorname{N}(\mathfrak{a})\cdot1\in\mathfrak{a}$.
:::

:::{prf:proposition} Norms of prime ideals
:label: prop-prime-ideal-norms

1. Every nonzero prime ideal $\mathfrak{p}$ of $\mathcal{O}_K$ contains exactly one prime number $p$, and $\operatorname{N}(\mathfrak{p})=p^f$ with an integer $f$ such that $1\leq f\leq n$.
1. Let $p$ be a prime number, and let $p\mathcal{O}_K=\mathfrak{p}_1^{e_1}\cdots\mathfrak{p}_g^{e_g}$ with different prime ideals $\mathfrak{p}_i$ and $e_i\geq1$. Then $\mathfrak{p}_1,\dots,\mathfrak{p}_g$ are the prime ideals of $\mathcal{O}_K$ that contain $p$. If $\operatorname{N}(\mathfrak{p}_i)=p^{f_i}$, then
   $e_1f_1+\dots+e_gf_g=n$. In particular $1\leq g\leq n$.
1. For every real number $B$ there are only finitely many ideals $\mathfrak{a}$ of $\mathcal{O}_K$ with $\operatorname{N}(\mathfrak{a})\leq B$.
1. An ideal of $\mathcal{O}_K$ whose norm is a prime number is a prime ideal.

:::

:::{prf:proof}
(1) The ideal $\mathfrak{p}$ is maximal, so $\mathcal{O}_K/\mathfrak{p}$ is a finite field. Let $p$ be its characteristic. Then $p\in\mathfrak{p}$, and $\operatorname{N}(\mathfrak{p})=p^f$ with $f\geq1$. If $\mathfrak{p}$ contained another prime number, it would contain $1$. By
{prf:ref}`cor-dedekind-fractional-ideals`(2) we have $p\mathcal{O}_K=\mathfrak{p}\mathfrak{c}$ with an ideal $\mathfrak{c}$. So $p^f$ divides $\operatorname{N}(p\mathcal{O}_K)$. This number is $|\operatorname{N}(p)|=p^n$ by {prf:ref}`prop-ideal-norm-rules`(1) and {prf:ref}`prop-trace-norm-rules`(2).

(2) A prime ideal contains $p$ if and only if it divides $p\mathcal{O}_K$, by {prf:ref}`cor-dedekind-fractional-ideals`(2). The multiplicativity of the norm gives $p^n=\prod_ip^{e_if_i}$. As $n\geq1$, we have $g\geq1$.

(3) Let $m=\operatorname{N}(\mathfrak{a})\leq B$. By {prf:ref}`prop-ideal-norm-rules`(4) we have $m\in\mathfrak{a}$, so $\mathfrak{a}$ divides $m\mathcal{O}_K$. By the uniqueness of the factorisation ({prf:ref}`thm-dedekind-ideals`) the ideal $m\mathcal{O}_K$ has only finitely many divisors, and there are only finitely many positive integers
$m\leq B$.

(4) Let $\operatorname{N}(\mathfrak{a})$ be a prime number. Then $\mathfrak{a}\neq\mathcal{O}_K$, and if $\mathfrak{a}=\mathfrak{b}\mathfrak{c}$, then one of the factors has the norm $1$, that is, it is $\mathcal{O}_K$. So $\mathfrak{a}$ is a prime ideal by {prf:ref}`thm-dedekind-ideals`.
:::

:::{prf:lemma} Volume of a convex body
:label: lem-volume-trace-body

For $t>0$ the set
$$
X_t=\Bigl\{z\in K_{\mathbb{R}}:\sum_vn_v|z_v|\leq t\Bigr\}
$$
is compact, convex, and symmetric about the origin, and its volume is $2^{r_1}\bigl(\tfrac\pi2\bigr)^{r_2}\dfrac{t^n}{n!}$.
:::

:::{prf:proof}
The set is convex by the triangle inequality, and the other properties in the first statement are clear. To compute the volume we consider for all integers $r,s\geq0$ and all $t\geq0$ the volume $V_{r,s}(t)$ of the set of the $(x,z)\in\mathbb{R}^r\times\mathbb{C}^s$ with $\sum_i|x_i|+2\sum_i|z_i|\leq t$, and we show by induction on
$r+s$ that
$$
V_{r,s}(t)=2^r\Bigl(\frac\pi2\Bigr)^s\frac{t^m}{m!}\qquad\text{with }m=r+2s.
$$
For $r=s=0$ the space is a point with the volume $1$. In the induction steps we use Tonelli's theorem on repeated integrals. Let $r\geq1$, and let $x$ be one of the real coordinates. Then
$$
V_{r,s}(t)=\int_{-t}^tV_{r-1,s}(t-|x|)\,dx=2^r\Bigl(\frac\pi2\Bigr)^s\int_0^t\frac{(t-x)^{m-1}}{(m-1)!}\,dx=2^r\Bigl(\frac\pi2\Bigr)^s\frac{t^m}{m!}.
$$
Let $s\geq1$, and let $z$ be one of the complex coordinates. With polar coordinates ({prf:ref}`ex-polar-coordinates`) and the substitution $u=2\varrho$ we get
$$
\begin{aligned}
V_{r,s}(t)&=\int_{|z|\leq t/2}V_{r,s-1}(t-2|z|)\,dz=2\pi\int_0^{t/2}V_{r,s-1}(t-2\varrho)\,\varrho\,d\varrho\\
&=2^r\Bigl(\frac\pi2\Bigr)^{s-1}\frac{\pi}{2}\int_0^t\frac{(t-u)^{m-2}}{(m-2)!}\,u\,du=2^r\Bigl(\frac\pi2\Bigr)^s\frac{t^m}{m!},
\end{aligned}
$$
because an integration by parts shows that $\int_0^t(t-u)^{m-2}u\,du=\frac{t^m}{(m-1)m}$.
:::

:::{prf:theorem} Elements and ideals of small norm
:label: thm-minkowski-bound

Let
$$
M_K=\frac{n!}{n^n}\Bigl(\frac4\pi\Bigr)^{r_2}\sqrt{|d_K|}.
$$
This number is called the *Minkowski bound* of $K$.

1. Every nonzero fractional ideal $\mathfrak{a}$ of $\mathcal{O}_K$ contains a nonzero element $x$ with $|\operatorname{N}(x)|\leq M_K\operatorname{N}(\mathfrak{a})$.
1. Every class in the ideal class group of $\mathcal{O}_K$ contains an ideal $\mathfrak{b}\subseteq\mathcal{O}_K$ with $\operatorname{N}(\mathfrak{b})\leq M_K$.

:::

:::{prf:proof}
(1) We use Minkowski's theorem on convex bodies ({prf:ref}`thm-minkowski-convex-body`): if $\Lambda$ is a lattice in $\mathbb{R}^n$, and $X\subseteq\mathbb{R}^n$ is a compact convex set that is symmetric about the origin and has a volume of at least $2^n\operatorname{covol}(\Lambda)$, then $X$ contains a nonzero element of $\Lambda$. We
apply it to $\Lambda=j(\mathfrak{a})$ and to the set $X_t$ of {prf:ref}`lem-volume-trace-body`. By {prf:ref}`prop-ideal-norm-rules`(3) the condition on the volume is
$$
2^{r_1}\Bigl(\frac\pi2\Bigr)^{r_2}\frac{t^n}{n!}\geq2^n2^{-r_2}\operatorname{N}(\mathfrak{a})\sqrt{|d_K|}.
$$
Since $n-r_1=2r_2$, there is equality for the positive number $t$ with $t^n=n!\,(4/\pi)^{r_2}\operatorname{N}(\mathfrak{a})\sqrt{|d_K|}$. So there is a nonzero $x\in\mathfrak{a}$ with $\sum_vn_v|x|_v\leq t$. By {prf:ref}`prop-infinite-places-norm`(1) the number $|\operatorname{N}(x)|=\prod_v|x|_v^{n_v}$ is a product
of $n$ numbers whose sum is $\sum_vn_v|x|_v$. By {prf:ref}`thm-weighted-am-gm` we have
$$
|\operatorname{N}(x)|\leq\Bigl(\frac1n\sum_vn_v|x|_v\Bigr)^n\leq\frac{t^n}{n^n}=M_K\operatorname{N}(\mathfrak{a}).
$$

(2) Let $\mathfrak{a}$ be a fractional ideal in the inverse of the given class, and let $x\in\mathfrak{a}$ be as in (1). Then $\mathfrak{b}=x\mathfrak{a}^{-1}$ is in the given class, and $\mathfrak{b}\subseteq\mathfrak{a}\mathfrak{a}^{-1}=\mathcal{O}_K$. By {prf:ref}`prop-ideal-norm-rules`(1) the norm of $\mathfrak{b}$ is
$|\operatorname{N}(x)|/\operatorname{N}(\mathfrak{a})\leq M_K$.
:::

:::{prf:theorem} Finiteness of the class number
:label: thm-class-number-finite

1. The ideal class group of $\mathcal{O}_K$ is finite. Its order $h_K$ is called the *class number* of $K$.
1. The ideal class group is generated by the classes of the prime ideals $\mathfrak{p}$ with $\operatorname{N}(\mathfrak{p})\leq M_K$.
1. The ring $\mathcal{O}_K$ is a principal ideal domain if and only if $h_K=1$, and if and only if every prime ideal $\mathfrak{p}$ with $\operatorname{N}(\mathfrak{p})\leq M_K$ is principal.

:::

:::{prf:proof}
By {prf:ref}`thm-minkowski-bound`(2) every class contains an ideal $\mathfrak{b}\subseteq\mathcal{O}_K$ with $\operatorname{N}(\mathfrak{b})\leq M_K$. By {prf:ref}`prop-prime-ideal-norms`(3) there are only finitely many such ideals. This proves (1). The ideal $\mathfrak{b}$ is a product of prime ideals, and the norm of each of them is a divisor of
$\operatorname{N}(\mathfrak{b})$. This proves (2). The first equivalence in (3) is {prf:ref}`prop-dedekind-principal`(2), and the second one follows from (2).
:::

:::{prf:theorem} Lower bound for the discriminant
:label: thm-discriminant-lower-bound

1. We have $\sqrt{|d_K|}\geq\dfrac{n^n}{n!}\Bigl(\dfrac\pi4\Bigr)^{r_2}$.
1. If $n\geq2$, then $|d_K|\geq\tfrac14\pi^n$.
1. If $K\neq\mathbb{Q}$, then $|d_K|\geq3$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-minkowski-bound`(1) there is a nonzero $x\in\mathcal{O}_K$ with $|\operatorname{N}(x)|\leq M_K$. As $\operatorname{N}(x)$ is a nonzero integer, $M_K\geq1$.

(2) We have $2r_2\leq n$ and $\tfrac\pi4<1$. So (1) gives $|d_K|\geq a_n$ with $a_n=(\tfrac\pi4)^n\bigl(\tfrac{n^n}{n!}\bigr)^2$. Here $a_2=\tfrac14\pi^2$ and
$$
\frac{a_{n+1}}{a_n}=\frac\pi4\Bigl(1+\frac1n\Bigr)^{2n}\geq\frac\pi4\cdot2^2=\pi,
$$
because $(1+\frac1n)^n\geq2$ by the binomial theorem. By induction $a_n\geq\frac14\pi^n$ for all $n\geq2$.

(3) If $n\geq2$, then $|d_K|\geq\frac14\pi^2>2$ by (2), and $d_K$ is an integer.
:::

:::{prf:theorem} Number fields with bounded discriminant
:label: thm-finitely-many-fields

For every real number $B$ there are only finitely many number fields $K\subset\mathbb{C}$ with $|d_K|\leq B$. In particular there are only finitely many isomorphism classes of number fields with a given discriminant.
:::

:::{prf:proof}
We may assume that $B\geq1$, because $|d_K|\geq1$ for all $K$. By {prf:ref}`thm-discriminant-lower-bound`(2) the degree of these fields is bounded. So we fix $n$ and the signature $(r_1,r_2)$, and we consider a number field $K\subset\mathbb{C}$ of this kind with $|d_K|\leq B$. Let $v$ be a real place of $K$ if $r_1>0$, and a complex place otherwise. Let
$A=2^n(4/\pi)^n\sqrt B$, and let $X\subset K_{\mathbb{R}}$ be the set of the points $z$ with $|z_w|\leq\frac12$ for all infinite places $w\neq v$ and
$$
|z_v|\leq A\ \text{ if }v\text{ is real},\qquad|\operatorname{Re}z_v|\leq\tfrac12\ \text{ and }\ |\operatorname{Im}z_v|\leq A\ \text{ if }v\text{ is complex}.
$$
This set is compact, convex, and symmetric about the origin. An interval $|z_w|\leq\frac12$ in $\mathbb{R}$ has the length $1$, and a disc $|z_w|\leq\frac12$ in $\mathbb{C}$ has the area $\frac\pi4<1$. So the volume of $X$ is at least $2A(\frac\pi4)^{r_2}\geq2^n\sqrt B$. This is at least $2^n\operatorname{covol}(j(\mathcal{O}_K))$, by
{prf:ref}`thm-canonical-embedding-covolume`(2). By Minkowski's theorem on convex bodies ({prf:ref}`thm-minkowski-convex-body`) there is a nonzero $x\in\mathcal{O}_K$ with $j(x)\in X$.

We have $|x|_w<1$ for all $w\neq v$. So $|x|_v\geq1$ by {prf:ref}`prop-infinite-places-norm`(2). If $v$ is complex, then $|\operatorname{Re}\sigma_v(x)|\leq\frac12$, and hence $\sigma_v(x)$ is not real. So $K=\mathbb{Q}(x)$ by {prf:ref}`lem-one-large-place`. All numbers $\sigma(x)$, for the embeddings $\sigma$ of $K$, have an absolute value of at most
$A+1$. So the coefficients of the polynomial $\prod_\sigma(t-\sigma(x))$ are bounded by a number that depends only on $n$ and $B$. By {prf:ref}`thm-trace-norm-embeddings`(2) and {prf:ref}`thm-trace-norm-minimal-polynomial` this polynomial is a power of the minimal polynomial of $x$, and its coefficients are integers. So it is one of finitely many polynomials
that depend only on $n$ and $B$. The element $x\in\mathbb{C}$ is one of their finitely many roots, and it determines $K=\mathbb{Q}(x)$.

Every number field is isomorphic to a subfield of $\mathbb{C}$ by {prf:ref}`prop-embeddings-number-field`(1). This proves the last statement.
:::

:::{prf:example} Class numbers of some fields
:label: ex-class-numbers

Suppose that $\mathcal{O}_K=\mathbb{Z}[\omega]$, let $g\in\mathbb{Z}[t]$ be the minimal polynomial of $\omega$, and let $p$ be a prime number. If an ideal $\mathfrak{p}$ has the norm $p$, then $\mathcal{O}_K/\mathfrak{p}$ is the field $\mathbb{F}_p$ with $p$ elements. So the ideals of norm $p$ are the kernels of the homomorphisms $\mathcal{O}_K\to\mathbb{F}_p$, and these correspond to the
roots of $g$ in $\mathbb{F}_p$.

(1) Let $K$ be a quadratic field. Then $M_K=\frac12\sqrt{d_K}$ if $K$ is real, and $M_K=\frac2\pi\sqrt{|d_K|}$ if $K$ is imaginary. So $M_K<2$ if $0<d_K<16$ or $-\pi^2<d_K<0$, and in these cases $h_K=1$. The discriminants of this kind are $5$, $8$, $12$, and $13$, and $-3$, $-4$, $-7$, and $-8$. They belong to the fields $\mathbb{Q}(\sqrt m)$ with $m=5,2,3,13$ and
$m=-3,-1,-7,-2$.

For $d_K=-11$ and for $d_K=17$ we have $M_K<3$, and we have to consider the ideals of norm $2$. Let $\omega=\frac12(1+\sqrt{d_K})$. In the first case $g=t^2-t+3$ has no root in $\mathbb{F}_2$, so there is no ideal of norm $2$, and $h_K=1$. In the second case $g=t^2-t-4$ has two roots in $\mathbb{F}_2$. The elements $\frac12(3\pm\sqrt{17})$ are in $\mathcal{O}_K$
and have the norm $-2$. They generate two ideals of norm $2$, whose product is $2\mathcal{O}_K$. These ideals are different, because an ideal that contains both elements contains their sum $3$ and their product $-2$, and hence $1$. So both ideals of norm $2$ are principal, and $h_K=1$.

(2) For $K=\mathbb{Q}(\sqrt{-5})$ we have $d_K=-20$ and $M_K<3$. The polynomial $t^2+5$ has one root in $\mathbb{F}_2$. So the only ideal of norm $2$ is the ideal $\mathfrak{p}=(2,1+\sqrt{-5})$ of {prf:ref}`ex-dedekind-domains`. Its class generates the ideal class group, and it has the order $2$ by that example. So $h_K=2$.

(3) Let $K=\mathbb{Q}(\sqrt{-23})$ and $\omega=\frac12(1+\sqrt{-23})$, so $g=t^2-t+6$ and $\operatorname{N}(a+b\omega)=a^2+ab+6b^2$ for $a,b\in\mathbb{Q}$. We have $3<M_K<4$. Modulo $2$ and modulo $3$ the polynomial $g$ is $t(t-1)$. So there are two ideals of norm $2$, namely $\mathfrak{p}_2$, which contains $\omega$, and $\mathfrak{q}_2$, which contains
$\omega-1$, and two ideals $\mathfrak{p}_3$ and $\mathfrak{q}_3$ of norm $3$ with $\omega\in\mathfrak{p}_3$ and $\omega-1\in\mathfrak{q}_3$. By {prf:ref}`prop-prime-ideal-norms`(2) we have $\mathfrak{p}_2\mathfrak{q}_2=2\mathcal{O}_K$ and $\mathfrak{p}_3\mathfrak{q}_3=3\mathcal{O}_K$. The ideal $\omega\mathcal{O}_K$ has the norm $6$ and is contained in
$\mathfrak{p}_2$ and $\mathfrak{p}_3$. So $\omega\mathcal{O}_K=\mathfrak{p}_2\mathfrak{p}_3$. Hence the class $c$ of $\mathfrak{q}_2$ generates the ideal class group, because $\mathfrak{p}_2$ has the class $c^{-1}$, $\mathfrak{p}_3$ has the class $c$, and $\mathfrak{q}_3$ has the class $c^{-1}$. The element $1+\omega=(\omega-1)+2$ is in $\mathfrak{q}_2$ and has the
norm $8$. It is not divisible by $2$ in $\mathcal{O}_K$, and $2\mathcal{O}_K=\mathfrak{p}_2\mathfrak{q}_2$. So $\mathfrak{p}_2$ does not divide $(1+\omega)\mathcal{O}_K$, and $(1+\omega)\mathcal{O}_K=\mathfrak{q}_2^3$. So $c^3=1$. If $\mathfrak{q}_2$ were principal, there would be integers $a$ and $b$ with $a^2+ab+6b^2=2$, that is, $(2a+b)^2+23b^2=8$. This is impossible. So $c\neq1$, and $h_K=3$.

(4) Let $K=\mathbb{Q}(\theta)$ with $\theta^5-\theta+1=0$. By {prf:ref}`ex-rings-of-integers`(2) and {prf:ref}`ex-infinite-places`(4) we have $\mathcal{O}_K=\mathbb{Z}[\theta]$, $d_K=2869$, and $r_2=2$. So
$$
M_K=\frac{5!}{5^5}\Bigl(\frac4\pi\Bigr)^2\sqrt{2869}<4.
$$
The polynomial $t^5-t+1$ has the value $1$ at every element of $\mathbb{F}_2$ and of $\mathbb{F}_3$. So there are no ideals of norm $2$ or $3$. Hence $h_K=1$, and $\mathbb{Z}[\theta]$ is a principal ideal domain.
:::

% history

In a notice of 1871 on the second edition of Dirichlet's lectures on number theory, to which he
had added his theory of ideals, Dedekind defines the norm of an ideal as the number of residue
classes and writes that it is multiplicative (p. 403 of the reprint of {cite}`Dedekind1871`), and
that the ideals of a number field form finitely many classes (p. 406 of the reprint of
{cite}`Dedekind1871`). Proofs are in his eleventh supplement to the fourth edition of the lectures
(Supplement XI, Section 180, p. 564, and Section 181, p. 575 of {cite}`Dirichlet1894`). His proof
of the finiteness does not use volumes. It finds an element of small norm in an ideal by comparing
the number of residue classes with the number of linear combinations of an integral basis with
small coefficients. Marcus gives a proof of this kind too (Chapter 5, Theorem 35, pp. 91–92 of
{cite}`Marcus2018`). For a bound on the norm of an ideal in every class Dedekind refers in a
footnote to Minkowski (Supplement XI, Section 181, p. 575 of {cite}`Dirichlet1894`).

In 1891 Minkowski proved for number fields of degree $n\geq2$ that every ideal class contains an
ideal whose norm is less than $\sqrt{|d_K|}$. This gives a new proof that there are only finitely
many classes, a theorem that he traces back to Kronecker in a footnote (p. 258 of the reprint of
{cite}`Minkowski1891a`). He concludes that the discriminant of such a field is never $1$ or $-1$,
and he writes that Kronecker had stated this and that no proof had been published (p. 259 of the
reprint of {cite}`Minkowski1891a`). In a letter to Hermite of the same year he gave the lower
bound in {prf:ref}`thm-discriminant-lower-bound`(1), and he concluded that a given number is the
discriminant of fields of only finitely many degrees (p. 262 of the reprint of
{cite}`Minkowski1891`). This page does not trace the constant $M_K$ in
{prf:ref}`thm-minkowski-bound` to its first proof. The theorems on the discriminant are also in
his *Geometrie der Zahlen* of 1896 (Section 41, pp. 130–133, and Section 42, pp. 133–135 of
{cite}`Minkowski1896`).

Neukirch calls {prf:ref}`thm-finitely-many-fields` Hermite's theorem (Chapter III, Theorem 2.16,
p. 206 of {cite}`Neukirch1999`). In 1854 Hermite proved that the roots of all equations with
integral coefficients, a given degree, and a given discriminant can be expressed by rational
substitutions through finitely many irrational numbers (p. 225 of the reprint of
{cite}`Hermite1854`). In 1857 he proved the same for equations whose coefficients are Gaussian
integers (pp. 415 and 428 of the reprint of {cite}`Hermite1857`). These theorems are about the
discriminant of an equation and not about the discriminant of a field. This page does not trace
{prf:ref}`thm-finitely-many-fields` to its first proof. Lang gives the name of Hermite to a
similar theorem on the number fields of bounded degree that are unramified outside a given finite
set of prime numbers (Chapter V, Section 4, Corollary, p. 122 of {cite}`Lang1994`).

The proof of {prf:ref}`thm-minkowski-bound` is that of the books of Marcus and Lang (Chapter 5,
Theorem 37, pp. 95–99 of {cite}`Marcus2018`; Chapter V, Sections 3 and 4, pp. 116–119 of
{cite}`Lang1994`). According to Lang, the field of degree $5$ in {prf:ref}`ex-class-numbers`(4) is
an example due to Artin (Chapter V, Section 4, p. 121 of {cite}`Lang1994`). Neukirch lists the
nine squarefree numbers $d<0$ for which $\mathbb{Q}(\sqrt d)$ has the class number $1$, namely
$-1$, $-2$, $-3$, $-7$, $-11$, $-19$, $-43$, $-67$, and $-163$ (Chapter I, Section 6, p. 37 of
{cite}`Neukirch1999`). The theorem on repeated integrals and the polar coordinates that are used
to compute the volumes in {prf:ref}`lem-volume-trace-body` are in the book of Cohn (Proposition
5.2.1, p. 147, and Example 6.1.10, p. 162 of {cite}`Cohn2013`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the norm of an ideal is in `Mathlib/RingTheory/Ideal/Norm/AbsNorm.lean` (by Anne Baanen and Alex J. Best). It is defined for all ideals of a Dedekind domain, with the value $0$ if the quotient is infinite, and it is extended to fractional
ideals in `Mathlib/RingTheory/FractionalIdeal/Norm.lean` (by Xavier Roblot). The class number is in `Mathlib/NumberTheory/NumberField/ClassNumber.lean` (by Anne Baanen, Riccardo Brasca, and Xavier Roblot). There its finiteness is proved by the more general method of
`Mathlib/NumberTheory/ClassNumber/Finite.lean` (by Anne Baanen), which also applies to extensions of the field of rational functions over a finite field. The convex bodies and their volumes are in `Mathlib/NumberTheory/NumberField/CanonicalEmbedding/ConvexBody.lean`, and the bounds for the discriminant are
in `Mathlib/NumberTheory/NumberField/Discriminant/Basic.lean` (both by Xavier Roblot). Part (2) of {prf:ref}`thm-class-number-finite` and some of the class numbers in {prf:ref}`ex-class-numbers` are in Tau Ceti (by the Tau Ceti contributors), in the folders `NumberField` and `ClassNumberOne` of `TauCeti/NumberTheory`.
