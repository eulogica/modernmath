(sec-geck-construction)=
# Geck's construction of the Lie algebra of a root system

Geck's construction attaches to every reduced root system a semisimple Lie algebra that has this root system. The Lie algebra is generated
by explicit matrices $e_i$ and $f_i$ with non-negative integral entries, and no choice of signs is needed.

The rows and columns of the matrices are indexed by the roots and by the simple roots. For the root system $\{\alpha,-\alpha\}$ there are
three basis vectors $v_\alpha$, $u$, and $v_{-\alpha}$, and the matrices are

$$
e=\begin{pmatrix}0&2&0\\0&0&1\\0&0&0\end{pmatrix},\qquad
h=\begin{pmatrix}2&0&0\\0&0&0\\0&0&-2\end{pmatrix},\qquad
f=\begin{pmatrix}0&0&0\\1&0&0\\0&2&0\end{pmatrix}.
$$

They satisfy $[h,e]=2e$, $[h,f]=-2f$, and $[e,f]=h$, so they span a Lie algebra that is isomorphic to $\mathfrak{sl}_2(K)$. In general
there are three such matrices $e_i$, $h_i$, and $f_i$ for each simple root $\alpha_i$. The matrix $e_i$ moves a basis vector in the
direction of $\alpha_i$, the matrix $f_i$ moves it in the opposite direction, and $h_i$ is diagonal. The entries are read off from the
root strings. The main point is that $e_i$ and $f_j$ commute for $i\neq j$. This is a property of root strings, and the rest of the
construction follows from the relations between the generators.

This page contains the following statements.

* {prf:ref}`lem-root-strings-two-simple-roots`: root strings in the directions of two simple roots.
* {prf:ref}`def-geck-lie-algebra` and {prf:ref}`prop-geck-relations`: the matrices $e_i$, $f_i$, $h_i$, and $\omega$, the
  Lie algebra that they define, and their relations.

* {prf:ref}`prop-geck-module`: the decomposition of the space on which the matrices act into irreducible modules.
* {prf:ref}`def-lie-cartan-subalgebra`: Cartan subalgebras and roots of a Lie algebra.
* {prf:ref}`thm-lie-algebra-cartan-matrix-relations`: every Lie algebra of finite dimension with generators that satisfy these
  relations, where all $e_i$ are different from $0$, is semisimple, it has the given root system, and it is unique up to isomorphism.

* {prf:ref}`thm-lie-algebra-of-root-system`: the Lie algebra of a reduced root system, and its adjoint module.
* {prf:ref}`cor-geck-independence`: isomorphic root systems have isomorphic Lie algebras, for all choices of the bases.
* {prf:ref}`ex-geck-type-a`: the root systems of type $A_n$, and the Lie algebras $\mathfrak{sl}_{n+1}(K)$.

**Conventions.** $K$ is a field of characteristic $0$, which need not be algebraically closed, and integers are regarded as
elements of $K$. Root systems, coroots, and Cartan integers $\langle\beta,\alpha^\vee\rangle$ are those of the page Root systems and Weyl
groups ([](#sec-root-systems-weyl-groups)). A base is numbered as $\Delta=\{\alpha_1,\dots,\alpha_n\}$, and the Cartan matrix is
$(a_{ij})$ with $a_{ij}=\langle\alpha_i,\alpha_j^\vee\rangle$, as in {prf:ref}`def-root-system-cartan-matrix`. By
{prf:ref}`prop-root-system-cartan-matrix`(2) its determinant is a positive integer, so the matrix is invertible over $K$. The form
$B=B_\Phi$ is that of {prf:ref}`thm-root-system-canonical-form`. We use that $B(\alpha,\beta)$ is rational for roots $\alpha$ and
$\beta$, that $B(\alpha,\alpha)>0$, and that $\langle\beta,\alpha^\vee\rangle=2B(\beta,\alpha)/B(\alpha,\alpha)$. In particular
$\langle\beta,\alpha^\vee\rangle$ and $B(\beta,\alpha)$ have the same sign. The empty set is a root system in the space $0$, and it is
allowed everywhere. It is not irreducible, and its Lie algebra is $0$.

(sec-geck-root-strings)=
## Root strings and two simple roots

:::{prf:lemma} Root strings in the directions of two simple roots
:label: lem-root-strings-two-simple-roots

Let $\Phi$ be a reduced root system with a base $\Delta$. For two roots $\gamma$ and $\delta$ with $\delta\neq\pm\gamma$ let
$p_\gamma(\delta)$ and $q_\gamma(\delta)$ be the integers $\geq0$ such that $\delta+k\gamma$ is a root exactly for the integers $k$ with
$-q_\gamma(\delta)\leq k\leq p_\gamma(\delta)$. Let $\alpha$ and $\beta$ be different simple roots, and let $\delta$ be a root with
$\delta\neq-\alpha$ and $\delta\neq\beta$ such that $\delta+\alpha-\beta$ is a root.

1. The vectors $\delta+\alpha$ and $\delta-\beta$ are roots.
1. We have $\delta\neq\pm\alpha$, $\delta\neq\pm\beta$, $\delta-\beta\neq\pm\alpha$, and $\delta+\alpha\neq\pm\beta$, and

   $$
   \bigl(q_\alpha(\delta-\beta)+1\bigr)\bigl(p_\beta(\delta)+1\bigr)=\bigl(p_\beta(\delta+\alpha)+1\bigr)\bigl(q_\alpha(\delta)+1\bigr).
   $$
:::

:::{prf:proof}
Let $B$ be the form $B_\Phi$ of {prf:ref}`thm-root-system-canonical-form`, and let $\lambda=\delta+\alpha-\beta$.

(1) We show first that $\delta-\beta$ is a root. If $\langle\delta,\beta^\vee\rangle>0$, then this is {prf:ref}`cor-root-sums`(1),
because $\delta\neq\beta$. Let $\langle\delta,\beta^\vee\rangle\leq0$, so that $B(\delta,\beta)\leq0$. The vector
$\lambda-\delta=\alpha-\beta$ is not a root by {prf:ref}`prop-simple-roots`(1), and it is not $0$. So
$\langle\lambda,\delta^\vee\rangle\leq0$ by {prf:ref}`cor-root-sums`(1), and

$$
0\geq B(\lambda,\delta)=B(\delta,\delta)+B(\alpha,\delta)-B(\beta,\delta)\geq B(\delta,\delta)+B(\alpha,\delta).
$$

Hence $\langle\alpha,\delta^\vee\rangle\leq-2$. Then $\delta\neq\alpha$, and $\delta\neq-\alpha$ by assumption. So $\alpha$ and $\delta$
are not proportional, and {prf:ref}`thm-two-roots`(1) gives $\langle\delta,\alpha^\vee\rangle=-1$. Therefore
$\langle\lambda,\alpha^\vee\rangle=-1+2-\langle\beta,\alpha^\vee\rangle\geq1$ by {prf:ref}`prop-simple-roots`(1). Since
$\lambda\neq\alpha$, the vector $\lambda-\alpha=\delta-\beta$ is a root by {prf:ref}`cor-root-sums`(1).

The roots $\beta$, $\alpha$, and $-\delta$ satisfy the assumptions on $\alpha$, $\beta$, and $\delta$, because
$-\delta+\beta-\alpha=-\lambda$. So $-\delta-\alpha$ is a root, and $\delta+\alpha$ is a root.

(2) No root has a positive and a negative coefficient with respect to $\Delta$, and $2\alpha$ and $2\beta$ are not roots, because $\Phi$
is reduced. The equations $\delta=-\alpha$ and $\delta=\beta$ are excluded by assumption. If one of the other six equations were true,
then one of the four roots $\delta$, $\delta+\alpha$, $\delta-\beta$, and $\delta+\alpha-\beta$ would be one of $2\alpha$,
$\beta-\alpha$, and $-2\beta$. This is impossible.

The equation involves four root strings: those through $\delta$ and through $\delta-\beta$ in the direction of $\alpha$, and those through
$\delta$ and through $\delta+\alpha$ in the direction of $\beta$.

*First case: each of the four strings has at most three members.* Let $s=B(\delta,\alpha)$, $t=B(\delta,\beta)$, and
$u=B(\alpha,\beta)\leq0$. In the string through $\delta$ in the direction of $\alpha$ we have $p_\alpha(\delta)\geq1$ and
$p_\alpha(\delta)+q_\alpha(\delta)\leq2$, and $\langle\delta,\alpha^\vee\rangle=q_\alpha(\delta)-p_\alpha(\delta)$ by
{prf:ref}`prop-root-strings`(2). So $s\leq0$, and $q_\alpha(\delta)+1$ is $2$ if $s=0$ and $1$ if $s<0$. In the same way we find
from the other three strings, which contain the roots $\delta-\beta$ and $\lambda$, $\delta$ and $\delta-\beta$, and $\delta+\alpha$ and
$\lambda$, respectively, that $s-u\leq0$, $t\geq0$, and $t+u\geq0$, and that

$$
\begin{aligned}
q_\alpha(\delta-\beta)+1&=2\text{ if }s=u,\text{ and }1\text{ otherwise},\\
p_\beta(\delta)+1&=2\text{ if }t=0,\text{ and }1\text{ otherwise},\\
p_\beta(\delta+\alpha)+1&=2\text{ if }t=-u,\text{ and }1\text{ otherwise}.
\end{aligned}
$$

If $s=0$, then $u\geq0$, so $u=0$, and both sides of the equation in (2) are $4$ if $t=0$ and $2$ if $t\neq0$. If $t=0$, then $u\geq0$, so
$u=0$, and both sides are $4$ if $s=0$ and $2$ if $s\neq0$. Now let $s<0<t$. We have to show that $s=u$ if and only if $t=-u$. Suppose
that $s=u$ and $t\neq-u$. Then $t>-u>0$, so $\langle\delta,\beta^\vee\rangle>-\langle\alpha,\beta^\vee\rangle\geq1$. The string through
$\delta$ in the direction of $\beta$ gives $\langle\delta,\beta^\vee\rangle\leq2$. So $\langle\delta,\beta^\vee\rangle=2$ and
$\langle\alpha,\beta^\vee\rangle=-1$. By {prf:ref}`thm-two-roots`(1) we have $\langle\beta,\delta^\vee\rangle=1$, and hence
$B(\delta,\delta)=2B(\beta,\beta)$. It follows that

$$
\langle\alpha,\delta^\vee\rangle=\frac{2s}{B(\delta,\delta)}=\frac{2u}{2B(\beta,\beta)}=\frac12\langle\alpha,\beta^\vee\rangle=-\frac12,
$$

which is not an integer. This is a contradiction. Suppose that $s\neq u$ and $t=-u$. If we replace $\alpha$, $\beta$, and $\delta$ by
$\beta$, $\alpha$, and $-\delta$, then the four strings are replaced by their negatives, and $(s,t,u)$ is replaced by $(-t,-s,u)$. So this
is the case that we have excluded.

*Second case: one of the four strings has four members.* We show that this is impossible. Let $\gamma\in\{\alpha,\beta\}$ be the
direction of the string, and let $\varepsilon$ be its first member. So $\varepsilon+k\gamma$ is a root for $k=0,1,2,3$, and
$\langle\varepsilon,\gamma^\vee\rangle=-3$ by {prf:ref}`prop-root-strings`(2). By {prf:ref}`thm-two-roots`(1) we have
$\langle\gamma,\varepsilon^\vee\rangle=-1$. Let $c=B(\gamma,\gamma)$. Then $B(\varepsilon,\gamma)=-\frac32c$ and
$B(\varepsilon,\varepsilon)=3c$. Let $P$ be the plane that is spanned by $\gamma$ and $\varepsilon$.

We claim that every root $\eta$ that does not lie in $P$ is orthogonal to $P$, that is, $B(\eta,x)=0$ for all $x\in P$. The reflections
$s_\gamma$ and $s_\varepsilon$ map $P$ to itself, they preserve $B$, and they fix every vector that is orthogonal to $P$. Consider all
roots that arise from $\eta$ if these two reflections are applied repeatedly. None of them lies in $P$, and if one of them is orthogonal
to $P$, then all of them are equal to $\eta$. So it suffices to prove the claim for one of them. Let $x_0=5\gamma+3\varepsilon$. Then
$B(x_0,\gamma)=\frac12c>0$ and $B(x_0,\varepsilon)=\frac32c>0$. We replace $\eta$ by one of these roots for which $B(\eta,x_0)$ is
maximal. Since $B(s_\gamma(\eta),x_0)=B(\eta,x_0)-\langle\eta,\gamma^\vee\rangle B(\gamma,x_0)$, the integer
$\mu=\langle\eta,\gamma^\vee\rangle$ is $\geq0$. In the same way $\nu=\langle\eta,\varepsilon^\vee\rangle\geq0$. The vectors
$\sigma=\varepsilon+2\gamma$ and $\tau=s_\varepsilon(\varepsilon+3\gamma)=2\varepsilon+3\gamma$ are roots with $B(\sigma,\sigma)=c$ and
$B(\tau,\tau)=3c$. We have $B(\eta,\gamma)=\frac12\mu c$ and $B(\eta,\varepsilon)=\frac32\nu c$, and therefore

$$
\langle\eta,\sigma^\vee\rangle=2\mu+3\nu\qquad\text{and}\qquad\langle\eta,\tau^\vee\rangle=\mu+2\nu.
$$

By {prf:ref}`thm-two-roots`(1) the first number is at most $3$. So $(\mu,\nu)$ is $(0,0)$, $(1,0)$, or $(0,1)$. If it is $(1,0)$, then
$\langle\eta,\sigma^\vee\rangle=2$, so $\langle\sigma,\eta^\vee\rangle=1$ and $B(\eta,\eta)=2c$. Since $B(\eta,\tau)=\frac32c$, we get
$\langle\tau,\eta^\vee\rangle=\frac32$, a contradiction. If it is $(0,1)$, then $\langle\eta,\sigma^\vee\rangle=3$, so
$\langle\sigma,\eta^\vee\rangle=1$ and $B(\eta,\eta)=3c$. Since $B(\eta,\tau)=3c$, we get
$\langle\eta,\tau^\vee\rangle=\langle\tau,\eta^\vee\rangle=2$, which contradicts {prf:ref}`thm-two-roots`(1). So $\mu=\nu=0$, and the
claim is proved.

Let $\gamma'$ be the other one of the roots $\alpha$ and $\beta$, and let $\kappa$ be one of the four roots $\delta$, $\delta+\alpha$,
$\delta-\beta$, and $\lambda$ that lies in the string. Then $\kappa\in P$, and one of $\kappa+\gamma'$ and $\kappa-\gamma'$ is also one of
the four roots. Suppose that $\gamma'\notin P$. Then this root does not lie in $P$, so it is orthogonal to $P$, as $\gamma'$ is. So
$\kappa$ is orthogonal to $P$, which is impossible because $\kappa\in P$ and $B(\kappa,\kappa)>0$. Hence $\alpha$, $\beta$, and all four
roots lie in $P$. For every root $\eta\in P$ the reflection $s_\eta$ maps $P$ to itself, so $\Phi\cap P$ is a reduced root system in $P$.
Since $\Delta$ is a basis of the space of $\Phi$, the roots in $P$ are linear combinations of $\alpha$ and $\beta$ only, and so
$\{\alpha,\beta\}$ is a base of $\Phi\cap P$. This root system contains the ten roots
$\pm\gamma$ and $\pm(\varepsilon+k\gamma)$ with $0\leq k\leq3$. By {prf:ref}`ex-rank-two-root-systems` it is of type $G_2$, and with a
suitable numbering $\{\alpha,\beta\}=\{\alpha_1,\alpha_2\}$ its positive roots are

$$
\alpha_1,\ \alpha_2,\ \alpha_1+\alpha_2,\ 2\alpha_1+\alpha_2,\ 3\alpha_1+\alpha_2,\ 3\alpha_1+2\alpha_2.
$$

The four roots are $\delta$ and $\delta+\alpha$, and the same roots minus $\beta$. So there are two consecutive integers $y$ such that for
each of them $\Phi\cap P$ contains $x\alpha_1+y\alpha_2$ for two consecutive integers $x$. By the list of the positive roots, an integer
$y$ has this property only if $y=1$ or $y=-1$, and these two are not consecutive. This is a contradiction.
:::

(sec-geck-matrices)=
## The matrices and their relations

:::{prf:definition} Geck's matrices and their Lie algebra
:label: def-geck-lie-algebra

Let $\Phi$ be a reduced root system over a field $K$ of characteristic $0$ with the base $\Delta=\{\alpha_1,\dots,\alpha_n\}$ and the
Cartan matrix $(a_{ij})$, where $a_{ij}=\langle\alpha_i,\alpha_j^\vee\rangle$. For $1\leq i\leq n$ and $\beta\in\Phi$ with
$\beta\neq\pm\alpha_i$ let $p_i(\beta)$ and $q_i(\beta)$ be the integers $\geq0$ such that $\beta+k\alpha_i$ is a root exactly for the
integers $k$ with $-q_i(\beta)\leq k\leq p_i(\beta)$. Let $M$ be a vector space over $K$ with a basis that consists of the vectors
$u_1,\dots,u_n$ and $v_\beta$ for $\beta\in\Phi$, and let $v_\gamma=0$ if $\gamma$ is not a root. For $1\leq i\leq n$ we define
endomorphisms $e_i$, $f_i$, and $h_i$ of $M$ by

$$
\begin{aligned}
e_i(u_j)&=|a_{ij}|\,v_{\alpha_i},&e_i(v_{-\alpha_i})&=u_i,&e_i(v_{\alpha_i})&=0,&e_i(v_\beta)&=(q_i(\beta)+1)\,v_{\beta+\alpha_i},\\
f_i(u_j)&=|a_{ij}|\,v_{-\alpha_i},&f_i(v_{\alpha_i})&=u_i,&f_i(v_{-\alpha_i})&=0,&f_i(v_\beta)&=(p_i(\beta)+1)\,v_{\beta-\alpha_i}
\end{aligned}
$$

for $1\leq j\leq n$ and for all roots $\beta\neq\pm\alpha_i$, and by $h_i(u_j)=0$ and $h_i(v_\beta)=\langle\beta,\alpha_i^\vee\rangle
v_\beta$ for $1\leq j\leq n$ and all $\beta\in\Phi$. Let $\omega$ be the endomorphism of $M$ with $\omega(u_j)=u_j$ and
$\omega(v_\beta)=v_{-\beta}$. The Lie algebra $L(\Phi,\Delta)$ is the subalgebra of $\mathfrak{gl}(M)$ that is generated by $e_i$, $f_i$,
and $h_i$ for $1\leq i\leq n$.
:::

The dimension of $M$ is $n+|\Phi|$. The matrices of $e_i$ and $f_i$ with respect to the given basis have non-negative integral entries,
and they do not depend on $K$. The definition is suggested by the adjoint module of a semisimple Lie algebra:
{prf:ref}`thm-lie-algebra-of-root-system`(2) says that $M$ is isomorphic to it.

:::{prf:proposition} Relations between the generators
:label: prop-geck-relations

Let $\Phi$ be a reduced root system with the base $\{\alpha_1,\dots,\alpha_n\}$ and the Cartan matrix $(a_{ij})$, and let $e_i$, $f_i$,
$h_i$, and $\omega$ be the endomorphisms of {prf:ref}`def-geck-lie-algebra`.

1. We have $\omega^2=1$, $\omega e_i\omega=f_i$, $\omega f_i\omega=e_i$, and $\omega h_i\omega=-h_i$ for all $i$.
1. For all $i$ and $j$

   $$
   [h_i,h_j]=0,\qquad[h_j,e_i]=a_{ij}e_i,\qquad[h_j,f_i]=-a_{ij}f_i,\qquad[e_i,f_j]=\delta_{ij}h_i.
   $$
1. For every $i$ the endomorphisms $e_i$, $h_i$, and $f_i$ are linearly independent, and they span a subalgebra of $\mathfrak{gl}(M)$
   that is isomorphic to $\mathfrak{sl}_2(K)$, with $e_i$, $h_i$, and $f_i$ corresponding to the basis $e,h,f$ of
   {prf:ref}`ex-linear-lie-algebras`(2). Moreover $e_i^4=f_i^4=0$.
:::

:::{prf:proof}
(1) We have $\omega^2=1$, and $\omega h_i\omega=-h_i$ because $\langle-\beta,\alpha_i^\vee\rangle=-\langle\beta,\alpha_i^\vee\rangle$. We
compare $\omega e_i\omega$ and $f_i$. We have $\omega e_i\omega(u_j)=|a_{ij}|v_{-\alpha_i}$, $\omega
e_i\omega(v_{\alpha_i})=\omega(u_i)=u_i$, and $\omega e_i\omega(v_{-\alpha_i})=0$. For a root $\beta\neq\pm\alpha_i$ we have $\omega
e_i\omega(v_\beta)=(q_i(-\beta)+1)v_{\beta-\alpha_i}$, and $q_i(-\beta)=p_i(\beta)$, because the negatives of the roots $\beta+k\alpha_i$
are the roots $-\beta-k\alpha_i$. So $\omega e_i\omega=f_i$, and $\omega f_i\omega=e_i$ follows from $\omega^2=1$.

(2) The endomorphisms $h_i$ are diagonal with respect to the basis, so they commute. Let the weight of $v_\beta$ be $\beta$ and the weight
of $u_k$ be $0$. The endomorphism $h_j$ multiplies a basis vector of weight $\lambda$ by $\langle\lambda,\alpha_j^\vee\rangle$, and $e_i$
maps it to a multiple of a basis vector of weight $\lambda+\alpha_i$, or to $0$. So $h_je_i-e_ih_j=\langle\alpha_i,\alpha_j^\vee\rangle
e_i=a_{ij}e_i$. The relation for $f_i$ follows in the same way.

*The relation $[e_i,f_i]=h_i$.* We have $e_if_i(u_j)=|a_{ij}|u_i=f_ie_i(u_j)$. Since $a_{ii}=2$, we have
$e_if_i(v_{\alpha_i})=e_i(u_i)=2v_{\alpha_i}$ and $f_ie_i(v_{\alpha_i})=0$, and $e_if_i(v_{-\alpha_i})=0$ and
$f_ie_i(v_{-\alpha_i})=f_i(u_i)=2v_{-\alpha_i}$. Let $\beta\neq\pm\alpha_i$ be a root, and let $p=p_i(\beta)$ and $q=q_i(\beta)$. If
$q\geq1$, then $q_i(\beta-\alpha_i)+1=q$, so $e_if_i(v_\beta)=(p+1)q\,v_\beta$. This is also true for $q=0$, because then $\beta-\alpha_i$
is not a root. In the same way $f_ie_i(v_\beta)=(q+1)p\,v_\beta$. So $[e_i,f_i](v_\beta)=(q-p)v_\beta=\langle\beta,\alpha_i^\vee\rangle
v_\beta$ by {prf:ref}`prop-root-strings`(2).

*The relation $[e_i,f_j]=0$ for $i\neq j$.* The vector $\alpha_i-\alpha_j$ is not a root by {prf:ref}`prop-simple-roots`(1).
So $v_{\alpha_i-\alpha_j}=0$, and $e_if_j$ and $f_je_i$ are both $0$ on the vectors $u_k$, on $v_{\alpha_i}$, and on $v_{-\alpha_j}$.

Next we consider $v_{\alpha_j}$. We have $e_if_j(v_{\alpha_j})=e_i(u_j)=|a_{ij}|v_{\alpha_i}$. Since $\alpha_i-\alpha_j$ and
$\alpha_j-\alpha_i$ are not roots, $q_i(\alpha_j)=0$ and $q_j(\alpha_i)=0$, and
$p_j(\alpha_i)=-\langle\alpha_i,\alpha_j^\vee\rangle=|a_{ij}|$. If $a_{ij}=0$, then $\alpha_i+\alpha_j$ is not a root, so
$f_je_i(v_{\alpha_j})=0=e_if_j(v_{\alpha_j})$. If $a_{ij}\neq0$, then $\alpha_i+\alpha_j$ is a root with
$p_j(\alpha_i+\alpha_j)+1=p_j(\alpha_i)=|a_{ij}|$, and $f_je_i(v_{\alpha_j})=f_j(v_{\alpha_i+\alpha_j})=|a_{ij}|v_{\alpha_i}$. So
$[e_i,f_j](v_{\alpha_j})=0$ in both cases. With $i$ and $j$ interchanged, and by (1), we get

$$
[e_i,f_j](v_{-\alpha_i})=\omega[f_i,e_j]\omega(v_{-\alpha_i})=-\omega[e_j,f_i](v_{\alpha_i})=0.
$$

Finally, let $\beta$ be a root that is not one of $\pm\alpha_i$ and $\pm\alpha_j$. Then $e_if_j(v_\beta)$ and $f_je_i(v_\beta)$ are
multiples of $v_\gamma$ with $\gamma=\beta+\alpha_i-\alpha_j$. Here $\gamma\neq0$, because $\alpha_j-\alpha_i$ is not a root. If $\gamma$
is not a root, then both vectors are $0$. If $\gamma$ is a root, then we apply {prf:ref}`lem-root-strings-two-simple-roots` to the simple
roots $\alpha_i$ and $\alpha_j$ and to the root $\beta$, which take the places of $\alpha$, $\beta$, and $\delta$ there. It says that
$\beta+\alpha_i$ and $\beta-\alpha_j$ are roots, that $\beta-\alpha_j\neq\pm\alpha_i$ and $\beta+\alpha_i\neq\pm\alpha_j$, and that the
coefficients in

$$
\begin{aligned}
e_if_j(v_\beta)&=(p_j(\beta)+1)(q_i(\beta-\alpha_j)+1)v_\gamma,\\
f_je_i(v_\beta)&=(q_i(\beta)+1)(p_j(\beta+\alpha_i)+1)v_\gamma
\end{aligned}
$$

are equal.

(3) We have $e_i(v_{-\alpha_i})=u_i\neq0$, $h_i(v_{\alpha_i})=2v_{\alpha_i}\neq0$, and $f_i(v_{\alpha_i})=u_i\neq0$. By (2) the
endomorphisms $e_i$, $h_i$, and $f_i$ are eigenvectors of the map $x\mapsto[h_i,x]$ for the eigenvalues $2$, $0$, and $-2$, so they are
linearly independent by {prf:ref}`thm-independence-of-eigenvectors`. Since $[h_i,e_i]=2e_i$, $[h_i,f_i]=-2f_i$, and $[e_i,f_i]=h_i$,
the linear map with $e\mapsto e_i$, $h\mapsto h_i$, and $f\mapsto f_i$ is an isomorphism from $\mathfrak{sl}_2(K)$ onto the span. A root
string has at most four members by {prf:ref}`prop-root-strings`(3), so $e_i^4(v_\beta)=0$ for $\beta\neq\pm\alpha_i$. The
endomorphism $e_i$ maps $v_{-\alpha_i}$ to $u_i$, each $u_j$ to a multiple of $v_{\alpha_i}$, and $v_{\alpha_i}$ to $0$. So $e_i^4=0$, and
$f_i^4=\omega e_i^4\omega=0$.
:::

(sec-geck-module)=
## The module

:::{prf:proposition} Traces and irreducible submodules
:label: prop-geck-module

Let $\Phi$ be a reduced root system with the base $\Delta$, and let $\Phi_1,\dots,\Phi_r$ be its irreducible components. Regard the vector
space $M$ of {prf:ref}`def-geck-lie-algebra` as a module over the Lie algebra $L(\Phi,\Delta)\subseteq\mathfrak{gl}(M)$. For $1\leq
k\leq r$ let $M_k$ be the subspace of $M$ that is spanned by the vectors $v_\beta$ with $\beta\in\Phi_k$ and the vectors $u_i$ with
$\alpha_i\in\Phi_k$.

1. Every element of $L(\Phi,\Delta)$ has trace $0$.
1. Every $M_k$ is an irreducible submodule, and $M=M_1\oplus\dots\oplus M_r$. In particular $M$ is irreducible if and only if $\Phi$ is
   irreducible.
:::

:::{prf:proof}
(1) The endomorphisms $e_i=\frac12[h_i,e_i]$, $f_i=-\frac12[h_i,f_i]$, and $h_i=[e_i,f_i]$ are commutators by
{prf:ref}`prop-geck-relations`(2). So they have trace $0$ by {prf:ref}`prop-trace-of-a-product`. The endomorphisms of trace
$0$ form a subalgebra of $\mathfrak{gl}(M)$ by {prf:ref}`ex-linear-lie-algebras`(1).

(2) By {prf:ref}`thm-root-system-decomposition`(1) the space $V$ of $\Phi$ is the direct sum of the subspaces $V_k$ that are spanned by
the sets $\Phi_k$, and $\Phi\cap V_k=\Phi_k$. By the definition of $M_k$ the space $M$ is the direct sum of the subspaces $M_k$. Let
$\beta\in\Phi_k$ and $\alpha_i\in\Phi_l$. If $l=k$ and $\beta+\alpha_i$ is a root, then this root lies in $V_k$, and so in $\Phi_k$. If
$l\neq k$, then $\beta+\alpha_i$ lies in no $V_m$, and so it is not a root. Moreover $a_{ij}=0$ if $\alpha_i$ and $\alpha_j$ lie in
different components. So $e_i(M_k)\subseteq M_k$ for all $i$ and $k$. Since $\omega(M_k)=M_k$ and $f_i=\omega e_i\omega$, the same is true
for $f_i$, and also for $h_i$. The endomorphisms that map $M_k$ to itself form a subalgebra of $\mathfrak{gl}(M)$. So $M_k$ is a
submodule.

Let $N\neq0$ be a submodule of $M_k$. We show that $N=M_k$. Let $U$ be the span of $u_1,\dots,u_n$. As in the proof of
{prf:ref}`prop-geck-relations`, the endomorphism $h_j$ is multiplication by $\langle\beta,\alpha_j^\vee\rangle$ on $Kv_\beta$ and
by $0$ on $U$. If $\lambda=\sum_ix_i\alpha_i\in V$ satisfies $\langle\lambda,\alpha_j^\vee\rangle=\sum_ix_ia_{ij}=0$ for all $j$, then
$\lambda=0$, because the Cartan matrix is invertible. So for two different ones of the subspaces $U$ and $Kv_\beta$ there is a $j$ such
that $h_j$ has different eigenvalues on them, and every common eigenvector of $h_1,\dots,h_n$ lies in one of these subspaces. By
{prf:ref}`thm-diagonalisable-endomorphisms` the restrictions of $h_1,\dots,h_n$ to $N$ are diagonalisable, and by
{prf:ref}`thm-commuting-endomorphisms`(1) the space $N$ has a basis of common eigenvectors. So $N$ contains a vector $v_\beta$ or an
element $x\neq0$ of $U$.

*Step 1: $N$ contains a vector $v_\beta$.* Suppose that it does not, and let $x=\sum_ix_iu_i\neq0$ be an element of $N\cap U$. Then
$e_j(x)=\bigl(\sum_i|a_{ji}|x_i\bigr)v_{\alpha_j}$ lies in $N$, so $\sum_i|a_{ji}|x_i=0$ for all $j$. Hence the integral matrix
$(|a_{ji}|)$ is singular, and we may choose rational numbers $x_i$ that are not all $0$ and satisfy the same equations. By
{prf:ref}`prop-root-system-cartan-matrix`(2) there are rational numbers $d_i>0$ such that the matrix $(a_{ji}d_i)$ is symmetric and
positive definite. Let $x_i=d_iy_i$. Since $a_{jj}=2$ and $|a_{ji}|=-a_{ji}$ for $i\neq j$, we have

$$
2d_j|y_j|=\Bigl|\sum_{i\neq j}|a_{ji}|d_iy_i\Bigr|\leq-\sum_{i\neq j}a_{ji}d_i|y_i|,
$$

and so $\sum_ia_{ji}d_i|y_i|\leq0$ for all $j$. If we multiply this inequality by $|y_j|$ and take the sum over $j$, then we get
$\sum_{i,j}a_{ji}d_i|y_i||y_j|\leq0$. This contradicts the positive definiteness, because the numbers $|y_i|$ are not all $0$.

*Step 2: $N$ contains $v_{\alpha_i}$ for a simple root $\alpha_i\in\Phi_k$.* Let $v_\beta\in N$. Suppose first that $\beta$ is
positive. By {prf:ref}`prop-simple-roots`(3) there are simple roots $\alpha_{i_1},\dots,\alpha_{i_m}$ such that
$\gamma_l=\alpha_{i_1}+\dots+\alpha_{i_l}$ is a root for $1\leq l\leq m$ and $\gamma_m=\beta$. For $l\geq2$ the positive root $\gamma_l$
is not $\alpha_{i_l}$, because $\gamma_{l-1}\neq0$. So $f_{i_l}(v_{\gamma_l})$ is $v_{\gamma_{l-1}}$ times a positive integer, and this
integer is not $0$ in $K$. Hence $N$ contains $v_{\alpha_i}$ with $i=i_1$. If $\beta$ is negative, then the same argument with $-\beta$,
and with $e_i=\omega f_i\omega$ in place of $f_i$, shows that $v_{-\alpha_i}\in N$ for some $i$. Then $u_i=e_i(v_{-\alpha_i})$ and
$2v_{\alpha_i}=e_i(u_i)$ lie in $N$. Since $N\subseteq M_k$, we have $\alpha_i\in\Phi_k$.

*Step 3: $N=M_k$.* If $v_{\alpha_i}\in N$, then $u_i=f_i(v_{\alpha_i})$ and $2v_{-\alpha_i}=f_i(u_i)$ lie in $N$. If moreover
$a_{ij}\neq0$ for some $j\neq i$, then $a_{ji}\neq0$ by {prf:ref}`prop-root-system-cartan-matrix`(1), and
$e_j(u_i)=|a_{ji}|v_{\alpha_j}$ shows that $v_{\alpha_j}\in N$. By {prf:ref}`thm-root-system-decomposition`(4) the set
$\Delta\cap\Phi_k$ is a base of $\Phi_k$, and by {prf:ref}`prop-irreducible-root-system-criteria` the Dynkin diagram of $\Phi_k$ is
connected. So $N$ contains $v_{\alpha_j}$, $u_j$, and $v_{-\alpha_j}$ for all $\alpha_j\in\Phi_k$. Let $\beta\in\Phi_k$ be positive, and
let the roots $\gamma_l$ be as in Step 2. They lie in $\Phi_k$, because $\beta$ is a linear combination of $\Delta\cap\Phi_k$. For
$l\geq2$ we have $\gamma_{l-1}\neq\pm\alpha_{i_l}$, since $\gamma_{l-1}$ is positive and $2\alpha_{i_l}$ is not a root. So
$e_{i_l}(v_{\gamma_{l-1}})$ is $v_{\gamma_l}$ times a positive integer, and we get $v_\beta\in N$ by induction. With $f_i$ in place of
$e_i$ we get $v_{-\beta}\in N$. So $N=M_k$.

If $r=1$, then $M=M_1$ is irreducible. If $r=0$, then $M=0$, and if $r\geq2$, then $M_1$ is a submodule different from $0$ and $M$. In
both cases neither $M$ nor $\Phi$ is irreducible.
:::

If $K$ is algebraically closed and $\Phi$ is irreducible, then {prf:ref}`prop-irreducible-lie-criterion`(2) and
{prf:ref}`prop-geck-module` already show that $L(\Phi,\Delta)$ is semisimple. The next theorem gives this result for all fields of
characteristic $0$ and all reduced root systems, and it uses only the relations between the generators.

(sec-geck-cartan-matrix-relations)=
## Lie algebras with these relations

:::{prf:definition} Cartan subalgebras, root spaces, and roots
:label: def-lie-cartan-subalgebra

Let $L$ be a Lie algebra of finite dimension over a field $K$. A *Cartan subalgebra* of $L$ is a subalgebra $H$ that is a nilpotent
Lie algebra and is equal to its *normaliser* $\{x\in L:[x,h]\in H\text{ for all }h\in H\}$. Let $H$ be an abelian subalgebra of $L$.
For a linear form $\lambda\in H^*$ let

$$
L_\lambda=\{x\in L:[h,x]=\lambda(h)x\text{ for all }h\in H\}.
$$

A *root* of $L$ with respect to $H$ is a linear form $\lambda\neq0$ with $L_\lambda\neq0$, and $L_\lambda$ is then its *root
space*.
:::

For example, the diagonal matrices of trace $0$ form a Cartan subalgebra of $\mathfrak{sl}_n(K)$ for $n\geq2$, and the root spaces are the
lines $KE_{ij}$ with $i\neq j$. This is contained in {prf:ref}`ex-geck-type-a`. For C*-algebras the term Cartan subalgebra has another
meaning, that of {prf:ref}`def-cartan-subalgebra`.

:::{prf:theorem} Lie algebras with the relations of a Cartan matrix
:label: thm-lie-algebra-cartan-matrix-relations

Let $\Phi$ be a reduced root system in a vector space $V$ over a field $K$ of characteristic $0$, with the base
$\{\alpha_1,\dots,\alpha_n\}$ and the Cartan matrix $(a_{ij})$, where $a_{ij}=\langle\alpha_i,\alpha_j^\vee\rangle$. Let $L$ be a Lie
algebra of finite dimension over $K$ that is generated by elements $e_i$, $f_i$, and $h_i$ for $1\leq i\leq n$, such that $e_i\neq0$ and

$$
[h_i,h_j]=0,\qquad[h_j,e_i]=a_{ij}e_i,\qquad[h_j,f_i]=-a_{ij}f_i,\qquad[e_i,f_j]=\delta_{ij}h_i
$$

for all $i$ and $j$. Let $H$ be the span of $h_1,\dots,h_n$, which is an abelian subalgebra of $L$.

1. The elements $h_1,\dots,h_n$ are linearly independent. For every $\lambda\in V$ there is exactly one $\dot\lambda\in H^*$ with
   $\dot\lambda(h_j)=\langle\lambda,\alpha_j^\vee\rangle$ for all $j$, and $\lambda\mapsto\dot\lambda$ is an isomorphism $V\to H^*$ of vector
   spaces.
1. $H$ is a Cartan subalgebra of $L$. The roots of $L$ with respect to $H$ are the linear forms $\dot\alpha$ with $\alpha\in\Phi$, and
   all root spaces have dimension $1$. We have

   $$
   L=H\oplus\bigoplus_{\alpha\in\Phi}L_{\dot\alpha}\qquad\text{and}\qquad\dim L=n+|\Phi|.
   $$
1. For $\alpha\in\Phi$ the subspace $[L_{\dot\alpha},L_{-\dot\alpha}]$ of $H$ has dimension $1$, and it contains exactly one element
   $h_\alpha$ with $\dot\alpha(h_\alpha)=2$. We have $\dot\beta(h_\alpha)=\langle\beta,\alpha^\vee\rangle$ for all $\beta\in\Phi$, and
   $h_{\alpha_i}=h_i$. So the roots of $L$ with respect to $H$ form a root system in $H^*$ in which the coroot of $\dot\alpha$ is the map
   $\xi\mapsto\xi(h_\alpha)$, and $\lambda\mapsto\dot\lambda$ is an isomorphism from $\Phi$ to this root system.
1. $L$ is semisimple, and $\operatorname{rad}L=0$. If $\Phi_1,\dots,\Phi_r$ are the irreducible components of $\Phi$, then $L$ is the
   direct sum of $r$ simple ideals, and these are the subspaces that are spanned by $L_{\dot\alpha}$ and $h_\alpha$ for $\alpha\in\Phi_k$. In
   particular $L$ is simple if and only if $\Phi$ is irreducible.
1. Let $L'$ be another Lie algebra that has the same properties for the same root system and the same numbering of the base, with the
   generators $e_i'$, $f_i'$, and $h_i'$. There is exactly one homomorphism $L\to L'$ of Lie algebras with $e_i\mapsto e_i'$ and $f_i\mapsto
   f_i'$ for all $i$, and it is an isomorphism with $h_i\mapsto h_i'$.
:::

:::{prf:proof}
(1) Since $[e_i,f_i]=h_i$ and $[h_i,e_i]=2e_i\neq0$, the elements $h_i$ and $f_i$ are not $0$. Let $\sum_jc_jh_j=0$ with $c_j\in K$. Then
$0=[\sum_jc_jh_j,e_i]=\bigl(\sum_ja_{ij}c_j\bigr)e_i$ for all $i$. The Cartan matrix is invertible by
{prf:ref}`prop-root-system-cartan-matrix`(2), so all $c_j$ are $0$. So $h_1,\dots,h_n$ is a basis of $H$, and $\dot\lambda$ exists
and is unique. The map $\lambda\mapsto\dot\lambda$ is linear. If $\lambda=\sum_ix_i\alpha_i$ and $\dot\lambda=0$, then $\sum_ix_ia_{ij}=0$
for all $j$, and so $\lambda=0$. Since $\dim V=n=\dim H^*$, the map is an isomorphism.

(2) For $\lambda\in V$ we write $L_\lambda$ for $L_{\dot\lambda}$, and we call $\lambda$ a *weight* if $L_\lambda\neq0$. The
relations say that $h_i\in L_0$, $e_i\in L_{\alpha_i}$, and $f_i\in L_{-\alpha_i}$. By {prf:ref}`prop-lie-bracket-identities`(2) we
have $[L_\lambda,L_\mu]\subseteq L_{\lambda+\mu}$ for all $\lambda,\mu\in V$.

*Step 1: the sum of the subspaces $L_\lambda$ is direct.* Suppose that $x_1+\dots+x_m=0$ is a relation between non-zero elements
$x_k\in L_{\lambda_k}$ with different $\lambda_k$, and that $m\geq1$ is as small as possible. Then $m\geq2$, and there is $h\in H$ with
$\dot\lambda_1(h)\neq\dot\lambda_2(h)$. We apply the map $x\mapsto[h,x]-\dot\lambda_1(h)x$ to the relation. The result is a shorter
relation in which the term for $\lambda_2$ is not $0$. This is a contradiction.

*Step 2: a decomposition of $L$.* Let $N^+$ be the span of the brackets

$$
[e_{i_1},[e_{i_2},\dots,[e_{i_{m-1}},e_{i_m}]\dots]]\qquad(m\geq1),
$$

where the bracket is $e_{i_1}$ for $m=1$, and let $N^-$ be the span of the corresponding brackets of the elements $f_i$. We show that
$S=N^-+H+N^+$ is equal to $L$. The set of all $x\in L$ with $[x,S]\subseteq S$ is a subalgebra by
{prf:ref}`prop-lie-bracket-identities`(2). So it suffices to show that it contains the generators: then $[L,S]\subseteq S$, so $S$
is a subalgebra that contains the generators, and $S=L$. The brackets that span $N^+$ and $N^-$ lie in subspaces $L_\lambda$, so
$[h_j,S]\subseteq S$. We have $[e_j,N^+]\subseteq N^+$ and $[e_j,H]\subseteq Ke_j$. By induction on $m$ we show that $[e_j,y]\in H+N^-$
for every bracket $y$ of $m$ of the elements $f_i$. For $m=1$ this is the relation $[e_j,f_i]=\delta_{ij}h_i$. For $m\geq2$ we have
$y=[f_i,y']$ with a bracket $y'$ of $m-1$ elements, and

$$
[e_j,y]=[[e_j,f_i],y']+[f_i,[e_j,y']].
$$

The first term lies in $[H,y']\subseteq Ky'$. By the induction hypothesis the second term lies in $[f_i,H+N^-]\subseteq N^-$. So
$[e_j,S]\subseteq S$, and $[f_j,S]\subseteq S$ follows in the same way.

A bracket of the elements $e_{i_1},\dots,e_{i_m}$ lies in $L_\lambda$ with $\lambda=\alpha_{i_1}+\dots+\alpha_{i_m}\neq0$. So $L$ is the
direct sum of the subspaces $L_\lambda$, and each $L_\lambda$ is spanned by those of the elements $h_i$ and of the brackets that lie in
it. Hence $L_0=H$. If $\lambda\neq0$ is a weight, then the coefficients of $\lambda$ with respect to $\alpha_1,\dots,\alpha_n$ are
integers that are all $\geq0$ or all $\leq0$. Since $\alpha_1,\dots,\alpha_n$ are linearly independent and $[e_i,e_i]=[f_i,f_i]=0$, we
also get

$$
L_{\alpha_i}=Ke_i,\qquad L_{-\alpha_i}=Kf_i,\qquad L_{m\alpha_i}=L_{-m\alpha_i}=0\quad\text{for all integers }m\geq2.
$$

*Step 3: automorphisms of $L$.* Let $D$ be a derivation of $L$ that is nilpotent as an endomorphism. Induction on $k$ shows that
$D^k[x,y]=\sum_{j=0}^k\binom kj[D^jx,D^{k-j}y]$. So $\exp(D)=\sum_{k\geq0}\frac1{k!}D^k$ satisfies $\exp(D)[x,y]=[\exp(D)x,\exp(D)y]$.
Since $\exp(D)\exp(-D)=1$ by the binomial theorem, $\exp(D)$ is an automorphism of the Lie algebra $L$. For $x\in L$ let
$\operatorname{ad}x$ be the map $y\mapsto[x,y]$, as in {prf:ref}`prop-adjoint-representation`. The maps $\operatorname{ad}e_i$ and
$\operatorname{ad}f_i$ are derivations by {prf:ref}`prop-lie-derivations`(2). They map $L_\lambda$ to $L_{\lambda+\alpha_i}$ and to
$L_{\lambda-\alpha_i}$, respectively. Since $L$ has finite dimension, there are only finitely many weights, and so these maps are
nilpotent. Let

$$
\theta_i=\exp(\operatorname{ad}e_i)\exp(-\operatorname{ad}f_i)\exp(\operatorname{ad}e_i).
$$

We claim that $\theta_i(h)=h-\dot\alpha_i(h)h_i$ for all $h\in H$. Let $c=\dot\alpha_i(h)$, so that $[h,e_i]=ce_i$ and $[h,f_i]=-cf_i$.
The relations give

$$
\exp(\operatorname{ad}e_i)h=h-ce_i,\qquad\exp(-\operatorname{ad}f_i)h=h-cf_i,\qquad\exp(-\operatorname{ad}f_i)e_i=e_i+h_i-f_i.
$$

So $\exp(-\operatorname{ad}f_i)$ maps $h-ce_i$ to $h-cf_i-c(e_i+h_i-f_i)=(h-ch_i)-ce_i$. Since $\dot\alpha_i(h-ch_i)=c-2c=-c$, the map
$\exp(\operatorname{ad}e_i)$ takes this element to $(h-ch_i)+ce_i-ce_i=h-ch_i$, as claimed.

Let $s_i=s_{\alpha_i}$ be the reflection of $\alpha_i$. We claim that $\theta_i(L_\lambda)=L_{s_i(\lambda)}$ for $\lambda\in V$. The claim
on $H$ gives $\theta_i(\theta_i(h))=h$. So for $x\in L_\lambda$ and $h\in H$

$$
\begin{aligned}
[h,\theta_i(x)]&=\theta_i\bigl([\theta_i(h),x]\bigr)=\dot\lambda\bigl(h-\dot\alpha_i(h)h_i\bigr)\theta_i(x)\\
&=\bigl(\dot\lambda(h)-\langle\lambda,\alpha_i^\vee\rangle\dot\alpha_i(h)\bigr)\theta_i(x).
\end{aligned}
$$

The last factor is the value at $h$ of the linear form that belongs to $\lambda-\langle\lambda,\alpha_i^\vee\rangle\alpha_i=s_i(\lambda)$.
So $\theta_i(L_\lambda)\subseteq L_{s_i(\lambda)}$. The map $\theta_i$ is injective and $s_i^2=1$, so $\dim L_\lambda\leq\dim
L_{s_i(\lambda)}\leq\dim L_\lambda$, and equality holds. By {prf:ref}`thm-weyl-group-simple-reflections`(1) it follows that $\dim
L_{w(\lambda)}=\dim L_\lambda$ for all $w$ in the Weyl group $W$ of $\Phi$.

*Step 4: the weights.* Since $\Phi$ is reduced, every root of $\Phi$ is $w(\alpha_i)$ for some $w\in W$ and some $i$ by
{prf:ref}`thm-weyl-group-simple-reflections`(2). So $\dim L_\alpha=1$ for $\alpha\in\Phi$ by Steps 2 and 3. Conversely, let
$\lambda\neq0$ be a weight. We show that $\lambda\in\Phi$. All $w(\lambda)$ with $w\in W$ are weights different from $0$. We choose one of
them, $\mu$, such that the absolute value of the sum of its coefficients with respect to $\alpha_1,\dots,\alpha_n$ is minimal. By Step 2
we have $\mu=\epsilon\sum_jm_j\alpha_j$ with $\epsilon\in\{1,-1\}$ and integers $m_j\geq0$. By
{prf:ref}`thm-root-system-canonical-form`(2) the form $B$ satisfies

$$
0<B(\epsilon\mu,\epsilon\mu)=\sum_jm_jB(\epsilon\mu,\alpha_j).
$$

So there is an $i$ with $m_i>0$ and $B(\epsilon\mu,\alpha_i)>0$, and $c=\langle\epsilon\mu,\alpha_i^\vee\rangle$ is a positive integer.
The weight $s_i(\mu)=\epsilon\bigl(\sum_jm_j\alpha_j-c\alpha_i\bigr)$ has the same coefficients as $\mu$, except that $\epsilon m_i$ is
replaced by $\epsilon(m_i-c)$. If $m_j>0$ for some $j\neq i$, then $m_i-c\geq0$, because the coefficients of a weight do not have
different signs. Then the absolute value of the sum of the coefficients is smaller for $s_i(\mu)$ than for $\mu$, which is impossible. So
$\mu=\epsilon m_i\alpha_i$, and $m_i=1$ by Step 2. Hence $\mu\in\Phi$ and $\lambda\in\Phi$.

This proves the statements on the roots and on the decomposition of $L$. The Lie algebra $H$ is abelian, and so it is nilpotent. Let
$x=x_0+\sum_{\alpha\in\Phi}x_\alpha$ with $x_0\in H$ and $x_\alpha\in L_\alpha$ be an element of the normaliser of $H$. For $h\in H$ the
element $[h,x]=\sum_\alpha\dot\alpha(h)x_\alpha$ lies in $H$, so $\dot\alpha(h)x_\alpha=0$ for all $\alpha$ and $h$. Since
$\dot\alpha\neq0$, all $x_\alpha$ are $0$, and $x\in H$. So $H$ is a Cartan subalgebra.

(3) The simple coroots $\alpha_1^\vee,\dots,\alpha_n^\vee$ are a basis of $V^*$, because $\dim V^*=n$ and the matrix of the numbers
$\langle\alpha_i,\alpha_j^\vee\rangle$ is invertible. Let $\eta\colon V^*\to H$ be the linear map with $\eta(\alpha_j^\vee)=h_j$ for all
$j$. Then $\dot\lambda(\eta(\xi))=\langle\lambda,\xi\rangle$ for $\lambda\in V$ and $\xi\in V^*$, because this is true for
$\xi=\alpha_j^\vee$. For $\alpha\in\Phi$ let $h_\alpha=\eta(\alpha^\vee)$. So $h_{\alpha_i}=h_i$,
$\dot\beta(h_\alpha)=\langle\beta,\alpha^\vee\rangle$ for $\beta\in\Phi$, and $\dot\alpha(h_\alpha)=2$. By the formula for $\theta_i$ on
$H$ and by {prf:ref}`prop-root-system-coroots`(2),

$$
\theta_i(h_\alpha)=\eta(\alpha^\vee)-\langle\alpha_i,\alpha^\vee\rangle h_i
=\eta\bigl(\alpha^\vee-\langle\alpha_i,\alpha^\vee\rangle\alpha_i^\vee\bigr)=h_{s_i(\alpha)}.
$$

We have $[L_{\alpha_i},L_{-\alpha_i}]=K[e_i,f_i]=Kh_i$ by Step 2. If $[L_\alpha,L_{-\alpha}]=Kh_\alpha$ for a root $\alpha$, then we apply
$\theta_i$ and get $[L_{s_i(\alpha)},L_{-s_i(\alpha)}]=Kh_{s_i(\alpha)}$. Since every root arises from a simple root by repeated
application of simple reflections, $[L_\alpha,L_{-\alpha}]=Kh_\alpha$ for all $\alpha\in\Phi$. The element $h_\alpha$ is the only one of
this line at which $\dot\alpha$ is equal to $2$. The isomorphism $\lambda\mapsto\dot\lambda$ takes $\Phi$ to the set of the roots of $L$.
So this set is a root system in $H^*$, and by {prf:ref}`prop-root-system-coroots`(1) the coroot of $\dot\alpha$ is the linear form
$\dot\lambda\mapsto\langle\lambda,\alpha^\vee\rangle=\dot\lambda(h_\alpha)$.

(4) Let $V_k$ be the span of $\Phi_k$. By {prf:ref}`thm-root-system-decomposition`(1) the space $V$ is the direct sum of
$V_1,\dots,V_r$, and $\Phi\cap V_k=\Phi_k$. Let $I_k$ be the span of all $L_\alpha$ and $h_\alpha$ with $\alpha\in\Phi_k$. We show first
that $I_k$ is an ideal. Let $\alpha\in\Phi_k$ and $\beta\in\Phi$. We have $[L_\beta,h_\alpha]\subseteq\langle\beta,\alpha^\vee\rangle
L_\beta$, and this is $0$ if $\beta\notin\Phi_k$. If $\beta=-\alpha$, then $[L_\beta,L_\alpha]=Kh_\alpha$. If $\beta\neq-\alpha$, then
$[L_\beta,L_\alpha]\subseteq L_{\alpha+\beta}$, and this is $0$ if $\alpha+\beta$ is not a root. If $\alpha+\beta$ is a root, then
$\beta\in\Phi_k$, because otherwise $\alpha+\beta$ would lie in none of the subspaces $V_1,\dots,V_r$. So $\alpha+\beta\in\Phi\cap
V_k=\Phi_k$. Finally $[H,L_\alpha]\subseteq L_\alpha$ and $[H,h_\alpha]=0$. So $I_k$ is an ideal of $L$.

For $\alpha\in\Phi_k$ the coroot $\alpha^\vee$ is $0$ on $V_l$ for $l\neq k$. So the elements $h_\alpha$ with $\alpha\in\Phi_k$ lie in the
image $H_k$ under $\eta$ of the space of all $\xi\in V^*$ that are $0$ on all $V_l$ with $l\neq k$. Since $V^*$ is the direct sum of these
spaces and $\eta$ is bijective, $H=H_1\oplus\dots\oplus H_r$. Every $h_i$ lies in some $I_k$, so $L$ is the sum of the ideals $I_k$, and
by the decomposition in (2) the sum is direct.

Now let $J\neq0$ be an ideal of the Lie algebra $I_k$. By {prf:ref}`prop-lie-direct-sum`(2) it is an ideal of $L$. By (2) the
commuting maps $\operatorname{ad}h$ with $h\in H$ are diagonalisable, and so are their restrictions to $J$ by
{prf:ref}`thm-diagonalisable-endomorphisms`. By {prf:ref}`thm-commuting-endomorphisms`(1) the space $J$ has a basis of common
eigenvectors of these maps, and each of them lies in $H$ or in one of the lines $L_\alpha$. If $J$ contains an element $x\neq0$ of $H$,
then $\dot\alpha_i(x)\neq0$ for some $i$, because the linear forms $\dot\alpha_i$ span $H^*$, and $[x,e_i]=\dot\alpha_i(x)e_i$ shows that
$L_{\alpha_i}\subseteq J$. So in all cases $J$ contains $L_\alpha$ for some $\alpha\in\Phi$, and $\alpha\in\Phi_k$ because $J\subseteq
I_k$. Then $h_\alpha\in[L_\alpha,L_{-\alpha}]\subseteq J$. If $\beta\in\Phi_k$ and $\langle\beta,\alpha^\vee\rangle\neq0$, then
$L_\beta=[h_\alpha,L_\beta]\subseteq J$. By the definition of the components in {prf:ref}`thm-root-system-decomposition` any two roots
in $\Phi_k$ are joined by a chain of roots in which neighbours $\alpha$ and $\beta$ satisfy $\langle\beta,\alpha^\vee\rangle\neq0$. So $J$
contains $L_\beta$ and $h_\beta$ for all $\beta\in\Phi_k$, and $J=I_k$. The Lie algebra $I_k$ is not abelian, because
$[h_\alpha,L_\alpha]=L_\alpha\neq0$. So it is simple.

Hence $L$ is semisimple, and $\operatorname{rad}L=0$ by {prf:ref}`prop-semisimple-lie-ideals`(3). If $r=1$, then $L=I_1$ is simple.
If $r=0$, then $L=0$, and if $r\geq2$, then $I_1$ is an ideal different from $0$ and $L$. In these two cases $L$ is not simple.

(5) Let $\tilde e_i=(e_i,e_i')$, $\tilde f_i=(f_i,f_i')$, and $\tilde h_i=(h_i,h_i')$ in the direct sum $L\oplus L'$, and let $\tilde L$
be the subalgebra that they generate. It has finite dimension, $\tilde e_i\neq0$, and its generators satisfy the relations. So $\dim\tilde
L=n+|\Phi|$ by (2), and this is also the dimension of $L$ and of $L'$. The projections $\tilde L\to L$ and $\tilde L\to L'$ are
homomorphisms, and they are surjective because their images contain the generators. So both are isomorphisms. The composition of the
inverse of the first one with the second one is an isomorphism $L\to L'$ with $e_i\mapsto e_i'$, $f_i\mapsto f_i'$, and $h_i\mapsto h_i'$.
A homomorphism $g\colon L\to L'$ with $g(e_i)=e_i'$ and $g(f_i)=f_i'$ satisfies $g(h_i)=[e_i',f_i']=h_i'$, so it is determined on the
generators of $L$, and it is unique.
:::

By (3) the elements $h_i$ are the coroots of the simple roots, and so the matrix $(a_{ij})$ in the relations is the Cartan matrix of the
root system of $L$ with respect to the simple roots $\dot\alpha_1,\dots,\dot\alpha_n$.

(sec-geck-existence)=
## The Lie algebra of a root system

:::{prf:theorem} The Lie algebra of a reduced root system
:label: thm-lie-algebra-of-root-system

Let $\Phi$ be a reduced root system over a field $K$ of characteristic $0$ with the base $\Delta=\{\alpha_1,\dots,\alpha_n\}$. Let
$L=L(\Phi,\Delta)$ be the Lie algebra of {prf:ref}`def-geck-lie-algebra` with the generators $e_i$, $f_i$, and $h_i$, and let $M$ be
the $L$-module of that definition.

1. The Lie algebra $L$ and its generators satisfy the assumptions of {prf:ref}`thm-lie-algebra-cartan-matrix-relations`. So $L$ is
   semisimple of dimension $n+|\Phi|$, and $\operatorname{rad}L=0$. The span $H$ of $h_1,\dots,h_n$ is a Cartan subalgebra of $L$, and the
   roots of $L$ with respect to $H$ form a root system that is isomorphic to $\Phi$. The Lie algebra $L$ is simple if and only if $\Phi$ is
   irreducible.
1. The $L$-module $M$ is isomorphic to $L$ with the adjoint representation.

In particular every reduced root system over $K$ is isomorphic to the root system of a semisimple Lie algebra over $K$ with respect to a
Cartan subalgebra.
:::

:::{prf:proof}
(1) The dimension of $L$ is finite, because $L\subseteq\mathfrak{gl}(M)$. The other assumptions are contained in
{prf:ref}`prop-geck-relations`(2) and (3). Every root system has a base by {prf:ref}`thm-root-system-bases-exist`(3), so the
last statement of the theorem follows.

(2) Let $\Phi_1,\dots,\Phi_r$ be the irreducible components of $\Phi$. By {prf:ref}`prop-geck-module`(2) we have
$M=M_1\oplus\dots\oplus M_r$ with irreducible submodules $M_k$. By {prf:ref}`thm-lie-algebra-cartan-matrix-relations`(4) we have
$L=I_1\oplus\dots\oplus I_r$ with simple ideals $I_k$, where $I_k$ is spanned by the root spaces $L_{\dot\alpha}$ and the elements
$h_\alpha$ with $\alpha\in\Phi_k$. By {prf:ref}`prop-adjoint-representation`(1) a submodule of the $L$-module $I_k$ is an ideal of
$L$ that is contained in $I_k$, so the $L$-module $I_k$ is irreducible. We show that $M_k$ and $I_k$ are isomorphic. Then $M$ and $L$ are
isomorphic.

Let $\theta$ be a root in $\Phi_k$ of maximal height. It is positive, and $\theta+\alpha_i$ is not a root for any $i$. For if
$\alpha_i\in\Phi_k$, then a root $\theta+\alpha_i$ would lie in $\Phi_k$ and have a larger height, and if $\alpha_i\notin\Phi_k$, then
$\theta+\alpha_i$ lies in none of the subspaces that are spanned by $\Phi_1,\dots,\Phi_r$, and $\Phi$ is contained in their union by
{prf:ref}`thm-root-system-decomposition`(1). So $e_i(v_\theta)=0$ for all $i$. Let $x_\theta\neq0$ be an element of $L_{\dot\theta}$.
Then $[e_i,x_\theta]=0$ for all $i$, because $\dot\theta+\dot\alpha_i$ is neither $0$ nor a root of $L$. We consider the element
$z=(v_\theta,x_\theta)$ of the $L$-module $M_k\oplus I_k$. Let $N$ be the span of the elements $f_{i_1}\cdots f_{i_m}z$ with $m\geq0$. We
say that an element $x$ of a module has the weight $\lambda\in V$, where $V$ is the space of $\Phi$, if
$h_jx=\langle\lambda,\alpha_j^\vee\rangle x$ for all $j$. Since $[h_j,f_i]=-a_{ij}f_i$, the element $f_{i_1}\cdots f_{i_m}z$ has the
weight $\theta-\alpha_{i_1}-\dots-\alpha_{i_m}$. So $h_jN\subseteq N$, and also $f_jN\subseteq N$. By induction on $m$ we get
$e_jf_{i_1}\cdots f_{i_m}z\in N$: for $m=0$ we have $e_jz=0$, and for $m\geq1$ and $y=f_{i_2}\cdots f_{i_m}z$ we have
$e_jf_{i_1}y=f_{i_1}e_jy+\delta_{ji_1}h_jy\in N$. The elements of $L$ that map $N$ to itself form a subalgebra, so $N$ is a submodule.

Non-zero elements with different weights are linearly independent. This follows as in Step 1 of the proof of
{prf:ref}`thm-lie-algebra-cartan-matrix-relations`, because for different $\lambda$ and $\mu$ in $V$ there is a $j$ with
$\langle\lambda,\alpha_j^\vee\rangle\neq\langle\mu,\alpha_j^\vee\rangle$. So the elements of $N$ of weight $\theta$ are the multiples of
$z$. The projection $N\to M_k$ is a homomorphism of $L$-modules and it is not $0$. Since $M_k$ is irreducible, it is surjective. Its
kernel is $N\cap(0\oplus I_k)$. Since $I_k$ is irreducible, the kernel is $0$ or $0\oplus I_k$. In the second case $N$ contains
$(0,x_\theta)$, which has the weight $\theta$ and is not a multiple of $z$. So the kernel is $0$, and $N\cong M_k$. In the same way
$N\cong I_k$.
:::

The entries of the matrices of the generators are integers that depend only on $\Phi$ and $\Delta$. So the same matrices give the Lie
algebra of the root system over every field of characteristic $0$.

:::{prf:corollary} Independence of the choices
:label: cor-geck-independence

Let $\Phi$ and $\Phi'$ be reduced root systems over $K$ with the bases $\Delta$ and $\Delta'$, and let $g$ be an isomorphism from $\Phi$
to $\Phi'$.

1. Suppose that $g(\Delta)=\Delta'$, and let the bases be numbered such that $\Delta=\{\alpha_1,\dots,\alpha_n\}$ and
   $\Delta'=\{g(\alpha_1),\dots,g(\alpha_n)\}$. Let $e_i,f_i,h_i$ and $e_i',f_i',h_i'$ be the generators of $L(\Phi,\Delta)$ and
   $L(\Phi',\Delta')$, and let $u_i,v_\beta$ and $u_i',v_{\beta'}'$ be the bases of the spaces $M$ and $M'$ of
   {prf:ref}`def-geck-lie-algebra`. Let $G\colon M\to M'$ be the linear map with $G(u_i)=u_i'$ and $G(v_\beta)=v_{g(\beta)}'$. The map
   $x\mapsto GxG^{-1}$ is an isomorphism $L(\Phi,\Delta)\to L(\Phi',\Delta')$ with $e_i\mapsto e_i'$, $f_i\mapsto f_i'$, and $h_i\mapsto
   h_i'$.
1. In all cases the Lie algebras $L(\Phi,\Delta)$ and $L(\Phi',\Delta')$ are isomorphic. In particular $L(\Phi,\Delta)$ depends, up to
   isomorphism, only on $\Phi$ and not on $\Delta$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-root-system-coroots`(1) the isomorphism $g$ preserves the Cartan integers. Since $g$ is linear and
$g(\Phi)=\Phi'$, it maps root strings to root strings. So the coefficients in the definitions of $e_i$ and $e_i'$ are the same, and
$Ge_iG^{-1}=e_i'$. The same holds for $f_i$ and $h_i$. The map $x\mapsto GxG^{-1}$ is an isomorphism from $\mathfrak{gl}(M)$ to
$\mathfrak{gl}(M')$, and it takes the generators of the first subalgebra to those of the second.

(2) The set $g(\Delta)$ is a base of $\Phi'$. By {prf:ref}`thm-weyl-group-simple-reflections`(3) there is an element $w$ of the Weyl
group of $\Phi'$ with $w(g(\Delta))=\Delta'$. The map $w\circ g$ is an isomorphism from $\Phi$ to $\Phi'$ that takes $\Delta$ to
$\Delta'$. So (2) follows from (1). The last statement is the case $\Phi'=\Phi$ and $g=1$.
:::

For instance, by {prf:ref}`thm-cartan-matrix-determines-root-system`(3) every permutation of $\Delta$ that preserves the Cartan matrix
comes from an automorphism $g$ of $\Phi$ with $g(\Delta)=\Delta$. By (1) it gives an automorphism of the Lie algebra $L(\Phi,\Delta)$ that
permutes the generators.

(sec-geck-type-a)=
## Type A

:::{prf:example} Root systems of type A and matrices of trace zero
:label: ex-geck-type-a

Let $n\geq1$, let $\varepsilon_1,\dots,\varepsilon_{n+1}$ be the standard basis of $K^{n+1}$, and let $\Phi=A_n$ be the root system of all
$\varepsilon_i-\varepsilon_j$ with $i\neq j$. It is reduced, and the roots $\alpha_i=\varepsilon_i-\varepsilon_{i+1}$ with $1\leq i\leq n$
form a base $\Delta$. We have $a_{ii}=2$, $a_{ij}=-1$ if $|i-j|=1$, and $a_{ij}=0$ if $|i-j|\geq2$. Let $M$ and $L(\Phi,\Delta)$ be as in
{prf:ref}`def-geck-lie-algebra`, and let $E_{ij}$ be the matrix with entry $1$ in row $i$ and column $j$ and $0$ elsewhere.

1. All coefficients $p_i(\beta)+1$ and $q_i(\beta)+1$ that occur with a non-zero vector $v_{\beta-\alpha_i}$ or $v_{\beta+\alpha_i}$ in
   {prf:ref}`def-geck-lie-algebra` are $1$. For let $\beta=\varepsilon_a-\varepsilon_b\neq\pm\alpha_i$, and suppose that
   $\beta+\alpha_i$ is a root. Then $b=i$ or $a=i+1$, and in both cases $\beta-\alpha_i$ has a coefficient $\pm2$, so it is not a root and
   $q_i(\beta)=0$. For $p_i$ we apply this to $-\beta$. For example, for $n=2$ the endomorphism $e_1$ of the space $M$ of dimension $8$ is
   given by

   $$
   u_1\mapsto2v_{\alpha_1},\quad u_2\mapsto v_{\alpha_1},\quad v_{-\alpha_1}\mapsto u_1,\quad
   v_{\alpha_2}\mapsto v_{\alpha_1+\alpha_2},\quad v_{-\alpha_1-\alpha_2}\mapsto v_{-\alpha_2},
   $$

   and it maps $v_{\alpha_1}$, $v_{-\alpha_2}$, and $v_{\alpha_1+\alpha_2}$ to $0$.
1. There is exactly one isomorphism $\varphi\colon L(\Phi,\Delta)\to\mathfrak{sl}_{n+1}(K)$ of Lie algebras with

   $$
   \varphi(e_i)=E_{i,i+1},\qquad\varphi(f_i)=E_{i+1,i},\qquad\varphi(h_i)=E_{ii}-E_{i+1,i+1}.
   $$

   For this we apply {prf:ref}`thm-lie-algebra-cartan-matrix-relations`(5) to $L(\Phi,\Delta)$ and $\mathfrak{sl}_{n+1}(K)$. The formula
   for $[E_{ij},E_{kl}]$ in {prf:ref}`ex-linear-lie-algebras` gives $[E_{i,i+1},E_{j+1,j}]=\delta_{ij}(E_{ii}-E_{i+1,i+1})$ and
   $[E_{jj}-E_{j+1,j+1},E_{i,i+1}]=(2\delta_{ij}-\delta_{i,j+1}-\delta_{i+1,j})E_{i,i+1}=a_{ij}E_{i,i+1}$, and the relation for $E_{i+1,i}$
   follows if we take transposes. The matrices $E_{i,i+1}$ and $E_{i+1,i}$ generate $\mathfrak{sl}_{n+1}(K)$, because
   $E_{i,j+1}=[E_{ij},E_{j,j+1}]$ and $E_{j+1,i}=[E_{j+1,j},E_{ji}]$ for $i<j$, and because the matrices $E_{ii}-E_{i+1,i+1}$ span the space
   of the diagonal matrices of trace $0$. By {prf:ref}`thm-lie-algebra-cartan-matrix-relations` this space is a Cartan subalgebra of
   $\mathfrak{sl}_{n+1}(K)$, and the root space of $\varepsilon_i-\varepsilon_j$ is $KE_{ij}$.
1. If $L(\Phi,\Delta)$ acts on $\mathfrak{sl}_{n+1}(K)$ by $x\cdot y=[\varphi(x),y]$, then the linear map $\psi\colon
   M\to\mathfrak{sl}_{n+1}(K)$ with

   $$
   \psi(v_{\varepsilon_i-\varepsilon_j})=(-1)^jE_{ij}\quad(i\neq j)\qquad\text{and}\qquad\psi(u_i)=(-1)^i(E_{ii}-E_{i+1,i+1})
   $$

   is an isomorphism of modules, as in {prf:ref}`thm-lie-algebra-of-root-system`(2). It is bijective because it maps a basis to a basis.
   For $a\neq b$ we have

   $$
   [E_{i,i+1},(-1)^bE_{ab}]=(-1)^b(\delta_{a,i+1}E_{ib}-\delta_{b,i}E_{a,i+1}).
   $$

   This is $(-1)^bE_{ib}=\psi(v_{\varepsilon_i-\varepsilon_b})$ if $a=i+1$ and $b\neq i$, it is
   $(-1)^{i+1}E_{a,i+1}=\psi(v_{\varepsilon_a-\varepsilon_{i+1}})$ if $b=i$ and $a\neq i+1$, it is $\psi(u_i)$ if $a=i+1$ and $b=i$, and it
   is $0$ otherwise. By (1) it is $\psi(e_i(v_{\varepsilon_a-\varepsilon_b}))$ in all cases. Moreover

   $$
   [E_{i,i+1},\psi(u_j)]=-(-1)^ja_{ij}E_{i,i+1}=(-1)^{i+1}|a_{ij}|E_{i,i+1}=\psi(e_i(u_j)),
   $$

   since $i$ and $j$ have different parity if $a_{ij}=-1$. In the same way

   $$
   [E_{i+1,i},(-1)^bE_{ab}]=(-1)^b(\delta_{a,i}E_{i+1,b}-\delta_{b,i+1}E_{a,i})
   $$

   is $\psi(f_i(v_{\varepsilon_a-\varepsilon_b}))$, and $[E_{i+1,i},\psi(u_j)]=(-1)^ja_{ij}E_{i+1,i}=(-1)^i|a_{ij}|E_{i+1,i}=\psi(f_i(u_j))$.
   The elements $x$ of $L(\Phi,\Delta)$ with $\psi(x(m))=[\varphi(x),\psi(m)]$ for all $m\in M$ form a subalgebra. It contains $e_i$ and
   $f_i$, and hence $h_i=[e_i,f_i]$, so it is $L(\Phi,\Delta)$.
:::

% history

Geck published the construction in 2017 for irreducible root systems and Lie algebras over the complex numbers. He defines the
endomorphisms $e_i$, $f_i$, and $h_i$ (Section 3, p. 4 of {cite}`Geck2017`), verifies their relations (Lemmas 3.3 to 3.5, pp. 5–6 of {cite}`Geck2017`), and shows that the Lie algebra that they generate is simple and has the given root system (Theorem 4.6, p. 8 of {cite}`Geck2017`). He writes that he turns an argument of Lusztig around (p. 1 of {cite}`Geck2017`). According to Geck, Lusztig had shown in two
papers of 1990 that the adjoint module of a semisimple Lie algebra has a basis on which the generators act by these matrices, and Jantzen
verifies the relations in a book of 1996, but not with all details in the most difficult case (p. 4 of {cite}`Geck2017`). Lusztig states the
corresponding formulas for quantum groups in a later paper. He says there that the existence of the basis is proved in the first of the
two papers for the case that all roots are conjugate under the Weyl group, that it is stated in the second one in general, and he gives a
new proof with canonical bases (Theorem 0.6, p. 3 of {cite}`Lusztig2017`).

The existence of a semisimple Lie algebra for every root system was known long before. Tits gave a proof in 1966, for split Lie algebras
over an arbitrary field of characteristic $0$. He defines the bracket by means of signs, and he verifies the Jacobi identity
(pp. 21–23, and Théorème 1, p. 47 of {cite}`Tits1966`). He calls the result well known (p. 23 of {cite}`Tits1966`), and he writes that his
proof is probably longer and certainly less conceptual than that of Harish-Chandra and Jacobson, but in some respects more elementary
(p. 22 of {cite}`Tits1966`). He also states that a split Lie algebra with a given root system is unique up to isomorphism, and for the proof,
which he calls elementary and well known, he refers to the literature (no. 4.3.1, pp. 49–50 of {cite}`Tits1966`). According to Geck, the usual
proofs are the one with signs and a construction of Serre with a quotient of a free Lie algebra (p. 1 of {cite}`Geck2017`). Milne states the
existence theorem and the uniqueness theorem for split semisimple Lie algebras over fields of characteristic $0$, without complete proofs
(Theorems 8.60 and 8.61, p. 100 of {cite}`Milne2013`). The definition of a Cartan subalgebra is taken from his text (Definition 8.1, p. 78 of {cite}`Milne2013`).

{prf:ref}`lem-root-strings-two-simple-roots` and {prf:ref}`prop-geck-relations` and {prf:ref}`prop-geck-module` follow Geck
(Lemmas 2.5 and 2.6, pp. 3–4, and Sections 3 and 4, pp. 4–7 of {cite}`Geck2017`), with some changes that allow all reduced root systems. In the
proof that $M$ is irreducible Geck uses the classification of the Cartan matrices to see that the matrix $(|a_{ij}|)$ is invertible
(Lemma 4.2, p. 7 of {cite}`Geck2017`). Here this follows from the positive definiteness of the symmetrised Cartan matrix. Geck deduces that the
Lie algebra is semisimple from the irreducibility of $M$ (Proposition 4.3, p. 7 of {cite}`Geck2017`). He obtains the isomorphism between $M$
and the adjoint module from the theory of highest weights (Remark 4.9, p. 9 of {cite}`Geck2017`), and he describes it on the generators in a
lemma that he attributes to Lusztig. According to him, a paper of Rietsch contains essentially the same statement (Lemma 5.1, p. 10 of {cite}`Geck2017`). For type $A$ the isomorphism of {prf:ref}`ex-geck-type-a`(3) is the subject of an exercise in his course
(Exercise 2.7.12, p. 108 of {cite}`Geck2026`).

In the course, which is also restricted to the complex numbers, Geck treats all Lie algebras of finite dimension whose generators satisfy
the relations (Lemmas 3.3.1, 3.3.3, 3.3.4, and 3.3.6, and Proposition 3.3.8, pp. 137–142 of {cite}`Geck2026`), and he proves the existence
theorem again in this way (Theorem 3.3.13, p. 145 of {cite}`Geck2026`). The decomposition $L=N^-+H+N^+$ in the proof of
{prf:ref}`thm-lie-algebra-cartan-matrix-relations` is taken from there. He shows that there is exactly one isomorphism between two such
Lie algebras that respects the generators (Theorem 2.7.14, p. 109 of {cite}`Geck2026`), and for indecomposable Cartan matrices he restates this
as a universal property (Corollary 3.3.14, p. 146 of {cite}`Geck2026`). His proof uses the basis of Lusztig, and the proof given here compares
dimensions in a direct sum. Geck's course {cite:p}`Geck2026` and Milne's text {cite:p}`Milne2013` are lecture notes that have not been refereed.

% formalisation-note

Geck's construction is in the folder `Mathlib/LinearAlgebra/RootSystem/GeckConstruction` of Mathlib, in the files
`Basic.lean`, `Lemmas.lean`, `Relations.lean`, `Semisimple.lean`, and `Basis.lean`. Lie
algebras with generators that satisfy the relations of a Cartan matrix are in the files `Basic.lean`, `Base.lean`, and
`Prod.lean` of the folder `Mathlib/Algebra/Lie/Basis`. Cartan subalgebras are in
`Mathlib/Algebra/Lie/CartanSubalgebra.lean`. All these files are by Oliver Nash. In Mathlib the relation $[e_i,f_j]=0$ for
$i\neq j$ and all results that rest on it are proved for irreducible reduced root systems. The page treats all reduced root systems. That
$H$ is a Cartan subalgebra is proved there over every field of characteristic $0$, but the vanishing of the radical, the simplicity, and
the root system are proved only over algebraically closed fields. Two simple Lie algebras with the same Cartan matrix are shown to be
isomorphic with a subalgebra of their product, as in the proof of {prf:ref}`thm-lie-algebra-cartan-matrix-relations`(5). The
isomorphism between $M$ and the adjoint module was not found. Tau Ceti, by the Tau Ceti contributors, has further results on the Lie
algebras of the construction in the folder `TauCeti/LinearAlgebra/RootSystem`. The file
`GeckConstruction/Symmetry.lean` contains {prf:ref}`cor-geck-independence`(1), and the folder
`SimplyConnectedRootDatum/LieAlgebra` contains, for the Dynkin types, the dimension and the root system over $\mathbb{Q}$, and
the nondegeneracy of the Killing form over every commutative domain that contains $\mathbb{Q}$. The file
`TauCeti/Algebra/Lie/Presentation/Serre/Injective.lean` contains the isomorphism of
{prf:ref}`thm-lie-algebra-cartan-matrix-relations`(5) for Lie algebras with a nondegenerate Killing form. The isomorphism of
{prf:ref}`ex-geck-type-a`(2) over $\mathbb{Q}$ is in `TauCeti/Algebra/Lie/SpecialLinear/StandardCarrier/Serre.lean`.
