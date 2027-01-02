(sec-schatten-classes)=
# Schatten classes and the Dixmier trace

For $1\leq p<\infty$ the Schatten class $S_p$ consists of the operators between Hilbert spaces whose singular values are summable to the power $p$. The trace class is
$S_1$, and $S_2$ consists of the Hilbert–Schmidt operators. More generally, every symmetric norm on sequences gives a normed ideal of operators through the
singular values. The operators whose first $N$ singular values have a sum of order at most $\log N$ form an ideal that is slightly larger than $S_1$. On this ideal there are traces that vanish on $S_1$, the Dixmier traces.
For example, the diagonal operator on $\ell^2$ with the entries $1,\frac12,\frac13,\dots$ is in $S_p$ for every $p>1$ but not in $S_1$, and all its Dixmier traces are $1$.

This page contains the following statements.

* {prf:ref}`def-symmetric-gauge-function` and {prf:ref}`thm-gauge-operator-ideal`: symmetric gauge functions, the ideals that they define, and
Ky Fan's dominance theorem.
* {prf:ref}`def-schatten-class` and {prf:ref}`thm-schatten-classes`: Schatten classes and their properties.
* {prf:ref}`prop-schatten-strong-convergence`: products with strongly convergent operators.
* {prf:ref}`ex-schatten-classes`: projections and diagonal operators.
* {prf:ref}`def-logarithmic-ideal` and {prf:ref}`prop-logarithmic-ideal`: the logarithmic ideal.
* {prf:ref}`def-generalised-limit` and {prf:ref}`lem-dilation-invariant-limit`: generalised limits that are invariant under dilations.
* {prf:ref}`def-dixmier-trace`, {prf:ref}`thm-dixmier-trace`, and {prf:ref}`ex-dixmier-trace`: the Dixmier trace.

Throughout, the scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $H$, $K$, $H'$, and $K'$ are Hilbert spaces over $\mathbb{F}$, which need
not be separable. The numbers $s_n(T)$ are the singular values of $T$ ({prf:ref}`def-approximation-numbers`), and
$\|T\|_{(k)}=s_1(T)+\dots+s_k(T)$ is the $k$-th Ky Fan norm. Let $c_{00}^+$ be the set of sequences $(a_n)_{n\geq1}$ of non-negative real numbers with only finitely many non-zero terms. Inequalities between
sequences are meant term by term.

:::{prf:definition} Symmetric gauge functions
:label: def-symmetric-gauge-function

A *symmetric gauge function* is a map $\Phi\colon c_{00}^+\to[0,\infty)$ with the following properties for all $a,b\in c_{00}^+$.

1. $\Phi(a+b)\leq\Phi(a)+\Phi(b)$, and $\Phi(ca)=c\,\Phi(a)$ for $c\geq0$.
1. $\Phi((a_{\pi(n)})_n)=\Phi(a)$ for every permutation $\pi$ of $\{1,2,3,\dots\}$.
1. If $a\leq b$, then $\Phi(a)\leq\Phi(b)$.
1. $\Phi(1,0,0,\dots)=1$.

For a sequence $a$ in $[0,\infty]$ put $\Phi(a)=\sup\{\Phi(b):b\in c_{00}^+,\ b\leq a\}$; for $a\in c_{00}^+$ this is the given value by (3). For $T\in B(H,K)$ let
$$
\|T\|_\Phi=\Phi\bigl((s_n(T))_{n\geq1}\bigr)\in[0,\infty],\qquad S_\Phi(H,K)=\{T\in B(H,K):\|T\|_\Phi<\infty\}.
$$
:::

:::{prf:theorem} Ideals of symmetric gauge functions
:label: thm-gauge-operator-ideal

Let $\Phi$ be a symmetric gauge function.

1. $\|T\|\leq\|T\|_\Phi\leq\|T\|_1$ for every $T\in B(H,K)$.
1. (Ky Fan's dominance theorem) Let $S\in B(H,K)$ and $T\in B(H',K')$ satisfy $\|S\|_{(k)}\leq\|T\|_{(k)}$ for all $k\geq1$. Then $\|S\|_\Phi\leq\|T\|_\Phi$.
1. $S_\Phi(H,K)$ is a linear subspace of $B(H,K)$, and it is a Banach space with the norm $\|\cdot\|_\Phi$.
1. $\|T^*\|_\Phi=\|T\|_\Phi$ for $T\in B(H,K)$. If $T\in S_\Phi(H,K)$, $R\in B(K,K')$, and $Q\in B(H',H)$, then $RTQ\in S_\Phi(H',K')$ and
   $\|RTQ\|_\Phi\leq\|R\|\,\|T\|_\Phi\,\|Q\|$. In particular $S_\Phi(H,H)$ is a two-sided ideal of $B(H)$.
1. If $(T_i)$ is a net in $B(H,K)$ with $T_ix\to Tx$ for every $x\in H$, where $T\in B(H,K)$, then $\|T\|_\Phi\leq\liminf_i\|T_i\|_\Phi$.
:::

:::{prf:proof}
(1) Let $a\in c_{00}^+$, and let $e_n$ be the sequence with $1$ in place $n$ and $0$ elsewhere. Then $\Phi(e_n)=1$, and
$$
a_n=\Phi(a_ne_n)\leq\Phi(a)\leq\sum_n\Phi(a_ne_n)=\sum_na_n.
$$
The same inequalities $\sup_na_n\leq\Phi(a)\leq\sum_na_n$ follow for all sequences $a$ in $[0,\infty]$.

(2) We show more. Let $a$ and $b$ be decreasing sequences of non-negative real numbers with $\sum_{n\leq k}a_n\leq\sum_{n\leq k}b_n$ for all $k$. Then
$\Phi(a)\leq\Phi(b)$. For $N\geq1$ let $a^{(N)}=(a_1,\dots,a_N,0,0,\dots)$. Every element of $c_{00}^+$ below $a$ is below some $a^{(N)}$, so
$\Phi(a)=\sup_N\Phi(a^{(N)})$. The sequences $a^{(N)}$ and $b^{(N)}$ are decreasing, and they satisfy the same inequalities between the partial sums. The formula $\Lambda(x)=\Phi((|x_n|)_n)$ defines a norm on
the space $c_{00}$ of finitely supported sequences in $\mathbb{F}$, and $\Lambda$ is invariant under permutations and under multiplication of the terms by scalars of modulus one. So
{prf:ref}`lem-weak-majorisation`(1), applied to $\Lambda$, gives $\Phi(a^{(N)})\leq\Phi(b^{(N)})\leq\Phi(b)$.

(3) Let $S,T\in B(H,K)$. By {prf:ref}`cor-ky-fan-norms`(1), $\sum_{n\leq k}s_n(S+T)\leq\sum_{n\leq k}(s_n(S)+s_n(T))$ for all $k$. So the claim proved in (2)
gives $\|S+T\|_\Phi\leq\Phi((s_n(S)+s_n(T))_n)$. The extended function $\Phi$ is subadditive: if $c\in c_{00}^+$ and $c\leq a+b$, let $c'_n=\min(c_n,a_n)$; then
$c'\leq a$, $c-c'\leq b$, and $\Phi(c)\leq\Phi(c')+\Phi(c-c')\leq\Phi(a)+\Phi(b)$. Hence $\|S+T\|_\Phi\leq\|S\|_\Phi+\|T\|_\Phi$. Since $s_n(cT)=|c|s_n(T)$, $\|\cdot\|_\Phi$ is a
seminorm on the linear space $S_\Phi(H,K)$, and by (1) it is a norm. Now let $(T_m)$ be a Cauchy sequence for this norm. By (1) it has a limit $T$ in $B(H,K)$. If
$\|T_l-T_m\|_\Phi\leq\varepsilon$ for $l,m\geq m_0$, then $\|T-T_m\|_\Phi\leq\varepsilon$ for $m\geq m_0$ by (5). So $T\in S_\Phi(H,K)$, and $T$ is the limit of $(T_m)$ for $\|\cdot\|_\Phi$.

(4) This follows from $s_n(T^*)=s_n(T)$ ({prf:ref}`cor-singular-values-comparison`(2)) and $s_n(RTQ)\leq\|R\|s_n(T)\|Q\|$ ({prf:ref}`prop-approximation-numbers`(3)).

(5) Let $c\in c_{00}^+$ with $c\leq(s_n(T))_n$, and let $0<t<1$. By {prf:ref}`cor-singular-values-comparison`(3) we have $s_n(T_i)\geq tc_n$ for all $n$ and all large $i$, since only finitely many $c_n$ are
not $0$. So $t\Phi(c)\leq\|T_i\|_\Phi$ for all large $i$, and $t\Phi(c)\leq\liminf_i\|T_i\|_\Phi$. Let $t\to1$ and take the supremum over $c$.
:::

:::{prf:definition} Schatten classes
:label: def-schatten-class

Let $1\leq p<\infty$. For $T\in B(H,K)$ let
$$
\|T\|_p=\Bigl(\sum_{n=1}^\infty s_n(T)^p\Bigr)^{1/p}\in[0,\infty].
$$
The *Schatten class* $S_p(H,K)$ is the set of operators $T\in B(H,K)$ with $\|T\|_p<\infty$. Moreover $S_\infty(H,K)$ is the space of compact operators from $H$ to $K$ with the
operator norm $\|T\|_\infty=\|T\|$. For $H=K$ we write $S_p(H)$.
:::

For $p=1$ this is the trace class with the trace norm. For $p=2$ it is the space of Hilbert–Schmidt operators with its norm, by {prf:ref}`thm-hilbert-schmidt-singular-values`. For
$p<\infty$, $S_p(H)$ is the symmetric operator ideal of the sequence space $\ell^p$ in {prf:ref}`def-symmetric-operator-ideal`.

:::{prf:theorem} Properties of the Schatten classes
:label: thm-schatten-classes

Let $1\leq p\leq\infty$.

1. $S_p(H,K)$ is a linear space, and it is a Banach space with the norm $\|\cdot\|_p$.
1. If $T\in S_p(H,K)$, $R\in B(K,K')$, and $Q\in B(H',H)$, then $T^*\in S_p(K,H)$ with $\|T^*\|_p=\|T\|_p$, and $RTQ\in S_p(H',K')$ with
   $\|RTQ\|_p\leq\|R\|\,\|T\|_p\,\|Q\|$. In particular $S_p(H)$ is a two-sided ideal of $B(H)$.
1. If $p\leq q\leq\infty$, then $S_p(H,K)\subseteq S_q(H,K)$ and $\|T\|_q\leq\|T\|_p$ for $T\in S_p(H,K)$. In particular every operator in $S_p(H,K)$ is compact.
1. The operators of finite rank are dense in $S_p(H,K)$ for the norm $\|\cdot\|_p$.
1. Let $p<\infty$, and let $(T_i)$ be a net in $B(H,K)$ with $T_ix\to Tx$ for every $x\in H$, where $T\in B(H,K)$. Then $\|T\|_p\leq\liminf_i\|T_i\|_p$.
:::

:::{prf:proof}
Let $p<\infty$. Then $\Phi_p(a)=(\sum_na_n^p)^{1/p}$ is a symmetric gauge function, and the same formula holds for its extension to all sequences in $[0,\infty]$. So (1), (2), and (5) are contained in
{prf:ref}`thm-gauge-operator-ideal`. For $p=\infty$, (1) and the claim on products in (2) hold by {prf:ref}`prop-compact-operators` and {prf:ref}`prop-compact-operator-ideal`. If $T$ is compact, then $T^*$ is
compact by {prf:ref}`prop-approximation-numbers-compact`(2), since $s_n(T^*)=s_n(T)$.

(3) Let $p<\infty$ and $T\in S_p(H,K)$. Then $s_n(T)\to0$, so $T$ is compact by {prf:ref}`prop-approximation-numbers-compact`(2). The inequality is the one between the norms of $\ell^p$ and
$\ell^q$ ({prf:ref}`ex-sequence-spaces`); for $q=\infty$ note that $\|T\|=s_1(T)$.

(4) Let $T\in S_p(H,K)$, and let $R_m$ be the sum of the terms with $n<m$ of its Schmidt decomposition ({prf:ref}`thm-schmidt-decomposition`). The singular values of $T-R_m$ are
$s_m(T),s_{m+1}(T),\dots$ So $\|T-R_m\|_p\to0$ for $m\to\infty$.
:::

For $p<\infty$, part (5) shows that $T$ belongs to $S_p(H,K)$ if $\liminf_i\|T_i\|_p$ is finite. For $p=\infty$ the inequality also holds, but this conclusion fails: the projections onto the spans of the
first $m$ unit vectors of $\ell^2$ are in $S_\infty(\ell^2)$, have norm $1$, and converge strongly to the identity, which is not compact.

:::{prf:proposition} Strongly convergent factors
:label: prop-schatten-strong-convergence

Let $1\leq p\leq\infty$ and $T\in S_p(H,K)$. Let $(A_i)$ and $(B_i)$ be nets in $B(K,K')$ and $B(H',H)$ with the same index set and with $\sup_i\|A_i\|<\infty$ and $\sup_i\|B_i\|<\infty$, and let $A\in B(K,K')$ and $B\in B(H',H)$.
If $A_iy\to Ay$ for every $y\in K$ and $B_i^*x\to B^*x$ for every $x\in H$, then $\|A_iTB_i-ATB\|_p\to0$. In particular, if $(P_i)$ and $(Q_i)$ are nets of orthogonal projections on $H$ and $K$ that converge strongly to the identity, then $\|Q_iTP_i-T\|_p\to0$.
:::

:::{prf:proof}
Let $C$ be a common bound for the norms of all $A_i$, $B_i$, $A$, and $B$. First let $T=\theta_{x,y}$ with $x\in K$ and $y\in H$. By {prf:ref}`prop-rank-one-operators`(3),
$$
A_iTB_i-ATB=\theta_{A_ix,B_i^*y}-\theta_{Ax,B^*y}=\theta_{A_ix-Ax,\,B_i^*y}+\theta_{Ax,\,B_i^*y-B^*y}.
$$
By {prf:ref}`thm-schatten-classes`(3) and {prf:ref}`prop-trace-norm`(4) the norm $\|\cdot\|_p$ of the right-hand side is at most
$\|A_ix-Ax\|\,C\|y\|+C\|x\|\,\|B_i^*y-B^*y\|$, which tends to $0$. By {prf:ref}`thm-schmidt-decomposition`(1) every operator of finite rank is a finite sum of such operators $\theta_{x,y}$, so the claim holds for operators of
finite rank. In general let $\varepsilon>0$, and let $R$ have finite rank with $\|T-R\|_p\leq\varepsilon$ ({prf:ref}`thm-schatten-classes`(4)). Then
$$
\begin{aligned}
\|A_iTB_i-ATB\|_p&\leq\|A_i(T-R)B_i\|_p+\|A_iRB_i-ARB\|_p+\|A(R-T)B\|_p\\
&\leq2C^2\varepsilon+\|A_iRB_i-ARB\|_p,
\end{aligned}
$$
and the last term tends to $0$.
:::

:::{prf:example} Projections and diagonal operators
:label: ex-schatten-classes

Let $1\leq p<\infty$.

1. Let $P\in B(H)$ be the orthogonal projection onto a closed subspace $M$. If $M$ is finite-dimensional, then $\|P\|_p=(\dim M)^{1/p}$, and otherwise $P\notin S_\infty(H)$. So the identity of $H$ is in $S_p(H)$ if
   and only if $H$ is finite-dimensional.
1. Let $d=(d_n)_{n\geq1}$ be a sequence in $\mathbb{F}$ with $|d_1|\geq|d_2|\geq\dots$, and let $D_d\in B(\ell^2)$, $D_dx=(d_nx_n)$. Then $\|D_d\|_p=(\sum_n|d_n|^p)^{1/p}$. So $D_d\in S_p(\ell^2)$ if
   and only if $d\in\ell^p$.
1. The diagonal operator with the entries $d_n=n^{-1/p}$ is in $S_q(\ell^2)$ for $q>p$, but not in $S_p(\ell^2)$. So the spaces $S_p(\ell^2)$ with $1\leq p\leq\infty$ are different from each other.
:::

:::{prf:proof}
(1) and (2) follow from {prf:ref}`ex-approximation-numbers-diagonal`; if $M$ is infinite-dimensional, then $s_n(P)=1$ for all $n$, and $P$ is not compact by
{prf:ref}`prop-approximation-numbers-compact`(2). In (3) the series $\sum_nn^{-q/p}$ converges if and only if $q>p$, and $D_d$ is compact since $d_n\to0$.
:::

:::{prf:definition} Logarithmic ideal
:label: def-logarithmic-ideal

For $T\in B(H,K)$ let
$$
\|T\|_{(1,\infty)}=\sup_{N\geq1}\frac{\|T\|_{(N)}}{\log(1+N)}\in[0,\infty].
$$
The *logarithmic ideal* $\mathcal{L}^{(1,\infty)}(H,K)$ is the set of operators $T\in B(H,K)$ with $\|T\|_{(1,\infty)}<\infty$. For $H=K$ we write $\mathcal{L}^{(1,\infty)}(H)$.
:::

:::{prf:proposition} Properties of the logarithmic ideal
:label: prop-logarithmic-ideal

1. $\mathcal{L}^{(1,\infty)}(H,K)$ is a linear space, and it is a Banach space with the norm $\|\cdot\|_{(1,\infty)}$. If $T\in\mathcal{L}^{(1,\infty)}(H,K)$, $R\in B(K,K')$, and
   $Q\in B(H',H)$, then $\|T^*\|_{(1,\infty)}=\|T\|_{(1,\infty)}$ and $\|RTQ\|_{(1,\infty)}\leq\|R\|\,\|T\|_{(1,\infty)}\,\|Q\|$.
1. $S_1(H,K)\subseteq\mathcal{L}^{(1,\infty)}(H,K)$, and $\|T\|_{(1,\infty)}\leq\|T\|_1/\log2$ for $T\in S_1(H,K)$. Every operator in $\mathcal{L}^{(1,\infty)}(H,K)$ is compact.
:::

:::{prf:proof}
(1) For $a\in c_{00}^+$ and $N\geq1$ let $\sigma_N(a)$ be the largest sum of $N$ terms of $a$ with different indices, and let
$\Phi(a)=\log2\cdot\sup_N\sigma_N(a)/\log(1+N)$. The functions $\sigma_N$ have the properties (1) to (3) of {prf:ref}`def-symmetric-gauge-function`, and so has $\Phi$. Moreover
$\Phi(1,0,0,\dots)=\sup_N\log2/\log(1+N)=1$. So $\Phi$ is a symmetric gauge function. For a decreasing sequence $a$ we have
$\Phi(a)=\log2\cdot\sup_N(a_1+\dots+a_N)/\log(1+N)$, and therefore $\|T\|_\Phi=\log2\cdot\|T\|_{(1,\infty)}$. The claims follow from {prf:ref}`thm-gauge-operator-ideal`(3) and (4).

(2) The first claim holds since $\|T\|_{(N)}\leq\|T\|_1$ and $\log(1+N)\geq\log2$. Let $T\in\mathcal{L}^{(1,\infty)}(H,K)$. The singular values decrease, so
$s_N(T)\leq\|T\|_{(N)}/N\leq\|T\|_{(1,\infty)}\log(1+N)/N\to0$. So $T$ is compact by {prf:ref}`prop-approximation-numbers-compact`(2).
:::

:::{prf:definition} Generalised limits
:label: def-generalised-limit

Let $\ell^\infty_{\mathbb{R}}$ be the space of bounded real sequences $(a_n)_{n\geq1}$. A *generalised limit* is a linear functional $\omega\colon\ell^\infty_{\mathbb{R}}\to\mathbb{R}$ with $\omega(a)\geq0$ for
$a\geq0$ and $\omega(a)=\lim_na_n$ for every convergent sequence $a$. For $k\geq1$ and $a\in\ell^\infty_{\mathbb{R}}$ let $D_ka$ be the sequence in which every term of $a$ is repeated $k$ times, that is,
$(D_ka)_n=a_{\lceil n/k\rceil}$. A generalised limit $\omega$ is *dilation invariant* if $\omega(D_ka)=\omega(a)$ for all $k\geq1$ and $a\in\ell^\infty_{\mathbb{R}}$.
:::

A generalised limit satisfies $|\omega(a)|\leq\sup_n|a_n|$ and $\omega(a)=\omega(b)$ if $a_n-b_n\to0$.

:::{prf:lemma} Existence of dilation-invariant generalised limits
:label: lem-dilation-invariant-limit

There is a dilation-invariant generalised limit.
:::

:::{prf:proof}
We have $D_kD_l=D_{kl}=D_lD_k$ for $k,l\geq1$. Let $\mathcal{C}$ be the set of convex combinations of the operators $D_k$ with $k\geq1$. Any two elements of $\mathcal{C}$ commute, and their product is in $\mathcal{C}$. Since every
term of $a$ is repeated in $D_ka$, we have $\limsup_n(D_ka)_n=\limsup_na_n$, and hence $\limsup_n(Ca)_n\leq\limsup_na_n$ for $C\in\mathcal{C}$. For $a\in\ell^\infty_{\mathbb{R}}$ let
$$
p(a)=\inf_{C\in\mathcal{C}}\limsup_{n\to\infty}(Ca)_n.
$$
Then $-\sup_n|a_n|\leq p(a)\leq\limsup_na_n$ and $p(ta)=tp(a)$ for $t>0$. For $C,C'\in\mathcal{C}$ and $a,b\in\ell^\infty_{\mathbb{R}}$,
$$
\begin{aligned}
p(a+b)&\leq\limsup_n(CC'(a+b))_n\leq\limsup_n(C'Ca)_n+\limsup_n(CC'b)_n\\
&\leq\limsup_n(Ca)_n+\limsup_n(C'b)_n.
\end{aligned}
$$
So $p(a+b)\leq p(a)+p(b)$, and $p$ is sublinear. By {prf:ref}`thm-hahn-banach-sublinear`, applied to the subspace $0$, there is a linear functional $\omega$ on $\ell^\infty_{\mathbb{R}}$ with $\omega\leq p$. Then
$\omega(a)\leq\limsup_na_n$ for all $a$. With $-a$ in place of $a$ this gives $\liminf_na_n\leq\omega(a)$. So $\omega$ is a generalised limit. Let $k\geq1$, $m\geq1$, and
$C=\frac1m\sum_{j=0}^{m-1}D_k^j$. Then
$$
\begin{aligned}
\omega(a-D_ka)&\leq p(a-D_ka)\leq\limsup_n(C(a-D_ka))_n\\
&=\limsup_n\tfrac1m(a-D_k^ma)_n\leq\tfrac2m\sup_n|a_n|.
\end{aligned}
$$
Let $m\to\infty$ to get $\omega(a-D_ka)\leq0$. With $-a$ in place of $a$ we get equality.
:::

:::{prf:definition} Dixmier trace of a positive operator
:label: def-dixmier-trace

Let $\omega$ be a dilation-invariant generalised limit, and let $T\in\mathcal{L}^{(1,\infty)}(H)$ be positive. The *Dixmier trace* of $T$ for $\omega$ is the number
$$
\operatorname{Tr}_\omega T=\omega\Bigl(\Bigl(\frac{\|T\|_{(N)}}{\log(1+N)}\Bigr)_{N\geq1}\Bigr)\geq0.
$$
:::

:::{prf:theorem} Dixmier trace
:label: thm-dixmier-trace

Let $H$ be a complex Hilbert space and $\omega$ a dilation-invariant generalised limit.

1. If $S,T\in\mathcal{L}^{(1,\infty)}(H)$ are positive, then $\operatorname{Tr}_\omega(S+T)=\operatorname{Tr}_\omega S+\operatorname{Tr}_\omega T$.
1. There is a unique linear functional on $\mathcal{L}^{(1,\infty)}(H)$ that takes the value $\operatorname{Tr}_\omega T$ at every positive $T$. It is also written $\operatorname{Tr}_\omega$ and called the Dixmier trace, and
   $|\operatorname{Tr}_\omega T|\leq\|T\|_{(1,\infty)}$ for $T\in\mathcal{L}^{(1,\infty)}(H)$.
1. $\operatorname{Tr}_\omega(AT)=\operatorname{Tr}_\omega(TA)$ for $T\in\mathcal{L}^{(1,\infty)}(H)$ and $A\in B(H)$.
1. $\operatorname{Tr}_\omega T=0$ for every $T\in S_1(H)$.
:::

:::{prf:proof}
(1) For positive $T\in\mathcal{L}^{(1,\infty)}(H)$ let $a_N(T)=\|T\|_{(N)}/\log(1+N)$ and $a(T)=(a_N(T))_N$. By {prf:ref}`cor-ky-fan-norms`(1), $a(S+T)\leq a(S)+a(T)$, and so
$\operatorname{Tr}_\omega(S+T)\leq\operatorname{Tr}_\omega S+\operatorname{Tr}_\omega T$. By {prf:ref}`cor-ky-fan-norms`(3), $\|S\|_{(N)}+\|T\|_{(N)}\leq\|S+T\|_{(2N)}$. Let $b=a(S+T)$ and
$b'=(b_{2N})_N$. Then
$$
a_N(S)+a_N(T)\leq\frac{\log(1+2N)}{\log(1+N)}\,b_{2N}.
$$
Here the quotient tends to $1$ and $b$ is bounded. So $\omega(a(S))+\omega(a(T))\leq\omega(b')=\omega(D_2b')$. The $n$-th term of $D_2b'$ is $b_n$ if $n$ is even, and $b_{n+1}$ if $n$ is odd. So it suffices to show that
$b_{N+1}-b_N\to0$, since then $\omega(D_2b')=\omega(b)$. With $R=S+T$ we have
$$
b_{N+1}-b_N=\frac{s_{N+1}(R)}{\log(2+N)}-b_N\,\frac{\log(2+N)-\log(1+N)}{\log(2+N)},
$$
and both terms tend to $0$.

(2) Let $\mathcal{L}=\mathcal{L}^{(1,\infty)}(H)$. Let $R\in\mathcal{L}$ be self-adjoint. It is compact, so $R=\sum_i\lambda_i\theta_{e_i,e_i}$ for an orthonormal basis $(e_i)$ and real numbers $\lambda_i$
({prf:ref}`cor-compact-self-adjoint-diagonalisation`). Let $R_+=\sum_i\max(\lambda_i,0)\theta_{e_i,e_i}$ and $R_-=\sum_i\max(-\lambda_i,0)\theta_{e_i,e_i}$. These operators are positive, $R=R_+-R_-$, and $\|R_\pm x\|\leq\|Rx\|$ for
$x\in H$. So $s_n(R_\pm)\leq s_n(R)$ by {prf:ref}`cor-singular-values-comparison`(1), and $R_\pm\in\mathcal{L}$ with $\|R_\pm\|_{(1,\infty)}\leq\|R\|_{(1,\infty)}$. If $R=A-B=A'-B'$ with positive
$A,B,A',B'\in\mathcal{L}$, then $A+B'=A'+B$, and by (1) $\operatorname{Tr}_\omega A-\operatorname{Tr}_\omega B=\operatorname{Tr}_\omega A'-\operatorname{Tr}_\omega B'$. So we can define $\operatorname{Tr}_\omega R$ as this number. Since
$\operatorname{Tr}_\omega(cA)=c\operatorname{Tr}_\omega A$ for $c\geq0$, this gives a real linear functional on the self-adjoint elements of $\mathcal{L}$. Every $T\in\mathcal{L}$ is $T=R+iR'$ with the self-adjoint operators $R=\frac12(T+T^*)$ and
$R'=\frac1{2i}(T-T^*)$, which are in $\mathcal{L}$ by {prf:ref}`prop-logarithmic-ideal`(1). Then $\operatorname{Tr}_\omega T=\operatorname{Tr}_\omega R+i\operatorname{Tr}_\omega R'$ is a linear functional on $\mathcal{L}$. It is the only possible extension, since the
positive operators in $\mathcal{L}$ span $\mathcal{L}$.

For positive $T\in\mathcal{L}$ we have $0\leq\operatorname{Tr}_\omega T\leq\sup_Na_N(T)=\|T\|_{(1,\infty)}$. For self-adjoint $R\in\mathcal{L}$ it follows that
$|\operatorname{Tr}_\omega R|\leq\max(\operatorname{Tr}_\omega R_+,\operatorname{Tr}_\omega R_-)\leq\|R\|_{(1,\infty)}$. For general $T$ choose $c\in\mathbb{C}$ with $|c|=1$ and $\operatorname{Tr}_\omega(cT)=|\operatorname{Tr}_\omega T|$, and let
$R=\frac12(cT+\overline cT^*)$. Then $|\operatorname{Tr}_\omega T|=\operatorname{Tr}_\omega R\leq\|R\|_{(1,\infty)}\leq\|T\|_{(1,\infty)}$.

(3) Let $U\in B(H)$ be unitary. If $T\in\mathcal{L}$ is positive, then $UTU^*$ is positive with the same singular values, so $\operatorname{Tr}_\omega(UTU^*)=\operatorname{Tr}_\omega T$. By linearity this holds for all
$T\in\mathcal{L}$. With $TU$ in place of $T$ we get $\operatorname{Tr}_\omega(UT)=\operatorname{Tr}_\omega(TU)$. By {prf:ref}`cor-four-unitaries`, $A$ is a linear combination of four unitary operators.

(4) If $T\in S_1(H)$ is positive, then $a_N(T)\leq\|T\|_1/\log(1+N)\to0$, and $\operatorname{Tr}_\omega T=0$. The decompositions in the proof of (2) show that the positive operators in $S_1(H)$ span $S_1(H)$, since $\|R_\pm\|_1\leq\|R\|_1$.
:::

:::{prf:example} A Dixmier trace
:label: ex-dixmier-trace

Let $T\in\mathcal{L}^{(1,\infty)}(H)$ be positive, and suppose that $\|T\|_{(N)}/\log(1+N)$ tends to a number $c$ for $N\to\infty$. Then $\operatorname{Tr}_\omega T=c$ for every dilation-invariant generalised limit $\omega$. In particular the diagonal operator $D$ on $\ell^2$ with
the entries $1,\frac12,\frac13,\dots$ is in $\mathcal{L}^{(1,\infty)}(\ell^2)$, it is not of trace class, and $\operatorname{Tr}_\omega D=1$ for every $\omega$.
:::

:::{prf:proof}
The first claim holds since $\omega$ extends the limit. The singular values of $D$ are $1/n$ ({prf:ref}`ex-approximation-numbers-diagonal`). Since
$\log(1+N)\leq\sum_{n\leq N}\frac1n\leq1+\log N$, the quotients $\|D\|_{(N)}/\log(1+N)$ tend to $1$. By {prf:ref}`ex-trace-class-operators`(2), $D$ is not of trace class.
:::

% history

Von Neumann showed that every unitarily invariant norm of matrices is a symmetric gauge function
of the singular values (Section 7 of {cite}`Stewart1993`). Ky Fan proved the triangle inequality
for the sums of the largest singular values in 1951, and also the dominance theorem for all
unitarily invariant norms of matrices (Section 3 of {cite}`Moslehian2012`). The Schatten classes,
also called Schatten–von Neumann classes, are named after Schatten, who worked with von Neumann
(1.21, p. 447 of {cite}`DiestelJarchowPietsch2001`). Weidmann treats the classes for all $p>0$ and
for operators between two Hilbert spaces (Section 7.1 of {cite}`Weidmann1980`).

Dixmier constructed his trace in a note of 1966. There a trace is a positive, additive, homogeneous,
and unitarily invariant function on the positive operators, with values in $[0,\infty]$. The normal
traces are the multiples of the usual one. The note answers in the negative an old question, whether
every trace is a multiple of the usual one on the set of the operators at which it is finite (p.
1107 of {cite}`Dixmier1966`). Dixmier takes an increasing sequence of positive numbers $a_n$ that
tends to $\infty$, such that the increments decrease and $a_{2n}/a_n$ tends to $1$, and the positive
compact operators $T$ on a separable Hilbert space for which the quotients $\|T\|_{(n)}/a_n$ are
bounded. The trace of $T$ is a generalised limit of these quotients. Apart from the properties of a
generalised limit he uses only that the limit does not change when every term of a sequence is
repeated twice, and his proof of the additivity is the one given here (pp. 1107–1108 of
{cite}`Dixmier1966`). The quotients by the logarithm were suggested to him by Aronszajn (note 3, p.
1108 of {cite}`Dixmier1966`). The trace became important through the work of Connes, who related it
to the residues of zeta functions and used it as an integral in non-commutative geometry (Section 1
of {cite}`CareySukochev2006`).

Dixmier obtained his generalised limit from a mean for the bounded functions on the real line that
is invariant under all maps $x\mapsto ax+b$ with $a\neq0$ (p. 1107 of {cite}`Dixmier1966`). Carey
and Sukochev write that he assumed invariance under dilations and translations; in the note this
is a property of the mean. They work, as this page does, with invariance under dilations alone, and
they prove the additivity and the trace property in this way (Section 5.1 of
{cite}`CareySukochev2006`).

% formalisation-note

The links on this page point to Tau Ceti, by the Tau Ceti contributors. The Schatten classes are in the directory `TauCeti/Analysis/OperatorIdeal/Family/Schatten`, symmetric gauge functions in
`TauCeti/Analysis/OperatorIdeal/SymmetricGauge`, and the Dixmier trace in `TauCeti/Analysis/OperatorIdeal/Family/DixmierTrace`. The norm $\|\cdot\|_p$ is called `schattenGauge` there and is defined for all operators, with values
in $[0,\infty]$. The singular values are numbered from $0$ in the code.
