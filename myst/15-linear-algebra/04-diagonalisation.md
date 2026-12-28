(sec-diagonalisation)=
# Diagonalisation and the Jordan–Chevalley decomposition

A linear map from a finite-dimensional vector space to itself is diagonalisable if the space has a basis of eigenvectors. Not every map has
such a basis, but over every perfect field, and in particular over the complex numbers, each map is in exactly one way the sum of a
semisimple and a nilpotent map that commute with each other. Over the complex numbers semisimple means diagonalisable. For the matrix with
rows $(3,1)$ and $(0,3)$, which is not diagonalisable, the two parts are three times the unit matrix and the matrix with rows $(0,1)$ and
$(0,0)$.

This page contains the decomposition of a space into kernels of coprime polynomials ({prf:ref}`prop-kernels-of-coprime-polynomials`);
generalised eigenspaces ({prf:ref}`def-generalised-eigenspace` and {prf:ref}`prop-generalised-eigenspaces`); diagonalisable and
triangularisable endomorphisms ({prf:ref}`def-diagonalisable-endomorphism`) and their characterisations by the characteristic and the
minimal polynomial ({prf:ref}`thm-triangularisable-endomorphisms` and {prf:ref}`thm-diagonalisable-endomorphisms`); families of commuting
endomorphisms ({prf:ref}`thm-commuting-endomorphisms`); semisimple endomorphisms ({prf:ref}`def-semisimple-endomorphism`,
{prf:ref}`thm-semisimple-endomorphisms`, and {prf:ref}`prop-commuting-semisimple-endomorphisms`); the
Jordan–Chevalley decomposition over a perfect field ({prf:ref}`thm-jordan-chevalley-decomposition`) and for triangularisable endomorphisms
({prf:ref}`prop-decomposition-triangularisable`); and examples ({prf:ref}`ex-jordan-chevalley-examples`).

**Conventions.** On this page $K$ is a field, $V$ is a vector space over $K$, and $f$ is an endomorphism of $V$. For a polynomial
$p\in K[t]$ the endomorphism $p(f)$, the characteristic polynomial $\chi_f$, the minimal polynomial $\mu_f$, and the eigenspaces
$E_\lambda(f)$ are as in {prf:ref}`def-characteristic-polynomial-endomorphism`, {prf:ref}`def-eigenvalue`,
and {prf:ref}`def-minimal-polynomial-endomorphism`. A subspace $U\subseteq V$ is *stable* under $f$ if $f(U)\subseteq U$; then $f|_U$ is an
endomorphism of $U$, and $f$ gives an endomorphism of $V/U$. If $p(f)=0$, then $p$ is also zero at these two endomorphisms. So their minimal
polynomials divide $\mu_f$ if $V$ has finite dimension ({prf:ref}`prop-minimal-polynomial-endomorphism`).

The space $V$ is the *direct sum* of subspaces $V_i$, for $i$ in a set $I$, if every $v\in V$ is in exactly one way a sum $\sum_iv_i$
with $v_i\in V_i$ and $v_i=0$ for all but finitely many $i$. A family of subspaces $V_i$ is *independent* if such a sum is zero only if
all $v_i$ are zero, that is, if the sum of the $V_i$ is direct. Polynomials $p,q\in K[t]$ are *coprime* if there are $a,b\in K[t]$ with
$ap+bq=1$. Every nonconstant polynomial is a product of irreducible polynomials, which are unique up to order and constant factors, and
polynomials without a common irreducible factor are coprime.

Perfect fields are defined in {prf:ref}`def-separable-extension`(2). Fields of characteristic $0$, algebraically closed fields, and
finite fields are perfect ({prf:ref}`thm-perfect-fields`(1) and (2)). If $K$ is perfect, then every irreducible polynomial $q\in K[t]$ is
separable, that is, coprime to its derivative $q'$ ({prf:ref}`prop-separable-polynomials`(1)).

:::{prf:proposition} Kernels of coprime polynomials
:label: prop-kernels-of-coprime-polynomials

Let $p=p_1\cdots p_k$, where $p_1,\dots,p_k\in K[t]$ are pairwise coprime. Then $\ker p(f)$ is the direct sum of the subspaces
$\ker p_1(f),\dots,\ker p_k(f)$. They are stable under every endomorphism of $V$ that commutes with $f$, and there are
$e_1,\dots,e_k\in K[t]$, which do not depend on $f$, such that $e_i(f)$ maps every $v\in\ker p(f)$ to its component in $\ker p_i(f)$.
:::

:::{prf:proof}
For $k=0$ both sides are $\{0\}$, so let $k\geq1$. If $g$ commutes with $f$ and $p_i(f)v=0$, then $p_i(f)g(v)=g(p_i(f)v)=0$. Let
$\hat p_i=\prod_{j\neq i}p_j$. No irreducible polynomial divides all of $\hat p_1,\dots,\hat p_k$, since it would divide
two of the $p_i$. So there are $a_i\in K[t]$ with $\sum_ia_i\hat p_i=1$, and we put $e_i=a_i\hat p_i$.

Let $v\in\ker p(f)$. Then $v=\sum_ie_i(f)v$, and $p_i(f)e_i(f)v=a_i(f)p(f)v=0$. So $v$ is the sum of the elements $e_i(f)v\in\ker p_i(f)$,
which are in $\ker p(f)$. Conversely let $v=\sum_jv_j$ with $v_j\in\ker p_j(f)$. For $i\neq j$ the polynomial $p_j$ divides $e_i$, so
$e_i(f)v_j=0$; hence also $v_j=\sum_ie_i(f)v_j=e_j(f)v_j$. This gives $e_i(f)v=v_i$. So the $v_i$ are determined by $v$.
:::

:::{prf:definition} Generalised eigenspaces
:label: def-generalised-eigenspace

Let $\lambda\in K$. The *generalised eigenspace* of $f$ for $\lambda$ is the subspace
$$
G_\lambda(f)=\{v\in V:(f-\lambda)^k(v)=0\text{ for some }k\geq1\}=\bigcup_{k\geq1}\ker(f-\lambda)^k .
$$
:::

:::{prf:proposition} Properties of generalised eigenspaces
:label: prop-generalised-eigenspaces

Let $\lambda\in K$.

1. We have $E_\lambda(f)\subseteq G_\lambda(f)$, and $G_\lambda(f)\neq\{0\}$ if and only if $\lambda$ is an eigenvalue of $f$. If an
   endomorphism $g$ of $V$ commutes with $f$, then $E_\lambda(f)$ and $G_\lambda(f)$ are stable under $g$.
1. The subspaces $G_\lambda(f)$, for $\lambda\in K$, are independent.
1. If $V$ has finite dimension $n$, then $G_\lambda(f)=\ker(f-\lambda)^n$, and the dimension of $G_\lambda(f)$ is the multiplicity of
   $\lambda$ as a zero of $\chi_f$.
:::

:::{prf:proof}
(1) If $v\neq0$ and $k\geq1$ is the smallest number with $(f-\lambda)^k(v)=0$, then $(f-\lambda)^{k-1}(v)$ is an eigenvector for $\lambda$.
The last statement holds because $g$ commutes with $(f-\lambda)^k$.

(2) Let $\lambda_1,\dots,\lambda_k$ be distinct and $v_1+\dots+v_k=0$ with $v_i\in G_{\lambda_i}(f)$. There is $m\geq1$ with
$(f-\lambda_i)^m(v_i)=0$ for all $i$. The polynomials $(t-\lambda_i)^m$ are pairwise coprime, so $v_i=0$ for all $i$ by
{prf:ref}`prop-kernels-of-coprime-polynomials`.

(3) Let $G=G_\lambda(f)$ and let $m$ be its dimension. By {prf:ref}`prop-nilpotent-endomorphisms` the restriction of $f-\lambda$ to
$G$ is nilpotent, its $m$-th power is zero, and its characteristic polynomial is $t^m$. As $m\leq n$, we get $G\subseteq\ker(f-\lambda)^n$,
and the other inclusion is clear. If we substitute $t-\lambda$ for $t$ in $\det(t-(f-\lambda)|_G)=t^m$, we get $\chi_{f|_G}=(t-\lambda)^m$.
Let $\bar f$ be the endomorphism of $V/G$ given by $f$. If $(f-\lambda)(v)\in G$, then $v\in G$. So $\lambda$ is not an eigenvalue of
$\bar f$, and $\chi_{\bar f}(\lambda)\neq0$ by {prf:ref}`thm-eigenvalues-as-zeros`. Since $\chi_f=(t-\lambda)^m\chi_{\bar f}$ by
{prf:ref}`prop-characteristic-polynomial`(4), the multiplicity is $m$.
:::

:::{prf:definition} Diagonalisable and triangularisable endomorphisms
:label: def-diagonalisable-endomorphism

Let $V$ have finite dimension. The endomorphism $f$ is *diagonalisable* if $V$ has a basis that consists of eigenvectors of $f$, that
is, a basis with respect to which the matrix of $f$ is a diagonal matrix. It is *triangularisable* if $V$ has a basis $b_1,\dots,b_n$
such that $f(b_j)$ is a linear combination of $b_1,\dots,b_j$ for every $j$, that is, a basis with respect to which the
matrix $(a_{ij})$ of $f$ is upper triangular: $a_{ij}=0$ for $i>j$. A matrix $A\in M_n(K)$ is diagonalisable or triangularisable if the
endomorphism $x\mapsto Ax$ of $K^n$ is. This means that there is an invertible matrix $P\in M_n(K)$ such that $P^{-1}AP$ is a diagonal or an
upper triangular matrix.
:::

:::{prf:theorem} Characterisation of triangularisable endomorphisms
:label: thm-triangularisable-endomorphisms

Let $V$ have finite dimension. The following are equivalent:

1. $f$ is triangularisable;
1. $\chi_f$ is a product of polynomials of degree $1$;
1. $\mu_f$ is a product of polynomials of degree $1$;
1. $V$ is the sum of the generalised eigenspaces of $f$.

In this case $V$ is the direct sum of the $G_\lambda(f)$, where $\lambda$ runs through the eigenvalues of $f$, and for every subspace $U$
that is stable under $f$ the endomorphisms of $U$ and of $V/U$ given by $f$ are triangularisable. If $K$ is algebraically closed, then every
endomorphism of $V$ is triangularisable.
:::

:::{prf:proof}
Here the constant polynomial $1$ is the empty product. (1) implies (2) by {prf:ref}`prop-characteristic-polynomial`(3). As $\chi_f$
and $\mu_f$ have the same irreducible factors ({prf:ref}`prop-minimal-polynomial-endomorphism`), (2) and (3) are equivalent. If
$\mu_f=\prod_i(t-\lambda_i)^{k_i}$ with distinct $\lambda_i$, then by {prf:ref}`prop-kernels-of-coprime-polynomials` the space
$V=\ker\mu_f(f)$ is the direct sum of the subspaces $\ker(f-\lambda_i)^{k_i}$; so (3) implies (4).

Let (4) hold. By {prf:ref}`prop-generalised-eigenspaces` $V$ is the direct sum of the spaces $G_\lambda(f)$ for the eigenvalues
$\lambda$, each of which is stable under $f$. For such $\lambda$ let $g$ be the restriction of $f-\lambda$ to $G_\lambda(f)$, and consider
the subspaces
$$
\{0\}\subseteq\ker g\subseteq\ker g^2\subseteq\dots\subseteq\ker g^n=G_\lambda(f),\qquad n=\dim V.
$$
By {prf:ref}`thm-existence-of-bases` there is a basis $b_1,\dots,b_m$ of $G_\lambda(f)$ such that each of these subspaces is spanned by
$b_1,\dots,b_j$ for some $j$. As $g$ maps $\ker g^k$ into $\ker g^{k-1}$, the element $g(b_j)$ is a linear combination of
$b_1,\dots,b_{j-1}$, and $f(b_j)=\lambda b_j+g(b_j)$. If we take these bases for all eigenvalues, one after the other, we get a basis of $V$
as in the definition. So (1) holds.

The minimal polynomials of $f|_U$ and of the endomorphism of $V/U$ divide $\mu_f$, so they satisfy (3). Over an algebraically closed field
(2) always holds.
:::

:::{prf:theorem} Characterisation of diagonalisable endomorphisms
:label: thm-diagonalisable-endomorphisms

Let $V$ have finite dimension. The following are equivalent:

1. $f$ is diagonalisable;
1. $V$ is the sum of the eigenspaces of $f$;
1. $\mu_f$ is a product of distinct polynomials $t-\lambda$ with $\lambda\in K$;
1. $\chi_f$ is a product of polynomials of degree $1$, and the dimension of $E_\lambda(f)$ is the multiplicity of $\lambda$ as a zero of
   $\chi_f$ for every eigenvalue $\lambda$ of $f$.

In this case $f|_U$ is diagonalisable for every subspace $U$ that is stable under $f$. If $\dim V=n$ and $f$ has $n$ distinct eigenvalues,
then $f$ is diagonalisable.
:::

:::{prf:proof}
Let $\lambda_1,\dots,\lambda_k$ be the eigenvalues of $f$. By {prf:ref}`thm-independence-of-eigenvectors` the sum of the eigenspaces is
direct. So bases of the $E_{\lambda_i}(f)$ form together a basis of this sum, whose dimension is $d=\sum_i\dim E_{\lambda_i}(f)$. This shows
that (2) implies (1), and clearly (1) implies (2). Suppose that (1) and (2) hold. In a basis of eigenvectors
$\chi_f=\prod_i(t-\lambda_i)^{\dim E_{\lambda_i}(f)}$, so (4) holds. And $\prod_i(f-\lambda_i)$ is zero on every $E_{\lambda_i}(f)$, hence
on $V$, so $\mu_f$ divides $\prod_i(t-\lambda_i)$ and (3) holds.

(3) implies (2) by {prf:ref}`prop-kernels-of-coprime-polynomials`, since $V=\ker\mu_f(f)$. If (4) holds, then $d$ is the degree of
$\chi_f$, that is, $\dim V$, so (2) holds by {prf:ref}`prop-dimension-of-subspaces`. The minimal polynomial of $f|_U$
divides $\mu_f$ and satisfies (3) if $\mu_f$ does. In the last statement $d\geq n$, so (2) holds.
:::

:::{prf:theorem} Commuting families of endomorphisms
:label: thm-commuting-endomorphisms

Let $V$ have finite dimension and let $\mathcal F$ be a set of endomorphisms of $V$ that commute with each other.

1. If every element of $\mathcal F$ is diagonalisable, then $V$ has a basis whose elements are eigenvectors of every $f\in\mathcal F$.
1. If every element of $\mathcal F$ is triangularisable, then $V$ has a basis with respect to which the matrix of every $f\in\mathcal F$
   is upper triangular. If moreover $V\neq\{0\}$, then the elements of $\mathcal F$ have a common eigenvector.
:::

:::{prf:proof}
Both statements are proved by induction on $\dim V$, and are clear for $V=\{0\}$.

(1) If every $f\in\mathcal F$ is the multiplication by a scalar, every basis will do. Otherwise let $f\in\mathcal F$ be not of this form. By
{prf:ref}`thm-diagonalisable-endomorphisms` $V$ is the direct sum of the eigenspaces of $f$, which have smaller dimension
than $V$. They are stable under $\mathcal F$, since the elements of $\mathcal F$ commute with $f$, and the restrictions are diagonalisable
by the same theorem. By the induction hypothesis each eigenspace has a basis as required, and together these form
a basis of $V$.

(2) Let $V\neq\{0\}$. We first find a common eigenvector. If every $f\in\mathcal F$ is the multiplication by a scalar, every $v\neq0$ is
one. Otherwise let $f\in\mathcal F$ be not of this form. By {prf:ref}`thm-triangularisable-endomorphisms` it has an eigenvalue
$\lambda$. The eigenspace $E_\lambda(f)$ is stable under $\mathcal F$, different from $\{0\}$, and of smaller dimension than $V$, and the
restrictions to it are triangularisable. By the induction hypothesis it contains a common eigenvector. Now let
$b_1$ be a common eigenvector. The endomorphisms of $V/Kb_1$ given by the elements of $\mathcal F$ commute and are triangularisable. By the
induction hypothesis there are $b_2,\dots,b_n\in V$ whose classes form a basis of $V/Kb_1$ with the required property, and
$b_1,\dots,b_n$ is a basis of $V$ as required.
:::

:::{prf:definition} Semisimple endomorphism
:label: def-semisimple-endomorphism

The endomorphism $f$ is *semisimple* if for every subspace $U$ of $V$ that is stable under $f$ there is a subspace $W$ of $V$ that is
stable under $f$ such that $V$ is the direct sum of $U$ and $W$. In other words, the module over $K[t]$ with the underlying group $V$ and
the multiplication $p\cdot v=p(f)(v)$ is semisimple ({prf:ref}`def-semisimple-module`).
:::

:::{prf:theorem} Semisimple endomorphisms and the minimal polynomial
:label: thm-semisimple-endomorphisms

Let $V$ have finite dimension.

1. The endomorphism $f$ is semisimple if and only if $\mu_f$ is *squarefree*, that is, not divisible by the square of a nonconstant
   polynomial.
1. If $f$ is semisimple and $U$ is a subspace that is stable under $f$, then the endomorphisms of $U$ and of $V/U$ given by $f$ are semisimple.
1. The endomorphism $f$ is diagonalisable if and only if it is semisimple and triangularisable. In particular, over an algebraically
   closed field semisimple and diagonalisable mean the same.
1. If $f$ is semisimple and nilpotent, then $f=0$.
:::

:::{prf:proof}
(1) Let $\mu_f=q_1\cdots q_k$ with distinct irreducible monic polynomials $q_i$, and let $U$ be stable under $f$. By
{prf:ref}`prop-kernels-of-coprime-polynomials` $V$ is the direct sum of the spaces $V_i=\ker q_i(f)$, and the maps that send $v$ to
its components are polynomials in $f$. So they map $U$ into itself, and $U$ is the direct sum of the spaces $U\cap V_i$. The ring
$L_i=K[t]/(q_i)$ is a field ({prf:ref}`thm-adjoining-root`(1)), and $V_i$ is a vector space over $L_i$, where the class of $p$ acts as $p(f)$.
The subspaces of $V_i$ over $L_i$ are the subspaces over $K$ that are stable under $f$. By {prf:ref}`cor-linear-complements` the subspace
$U\cap V_i$ has a complement $W_i$ in the vector space $V_i$ over $L_i$, and the sum of the $W_i$ is a complement of $U$ that is stable under $f$.

Now let $f$ be semisimple and suppose that $\mu_f=q^2r$ with a nonconstant $q$. Let $U=\ker q(f)$ and let $W$ be a stable complement. If
$w\in W$, then $(qr)(f)w$ is in $U$, since $\mu_f(f)=0$, and in $W$, so it is $0$. As $(qr)(f)$ is also zero on $U$, we get $(qr)(f)=0$,
although the degree of $qr$ is smaller than that of $\mu_f$. This is a contradiction.

(2) This is a case of {prf:ref}`prop-semisimple-module`, for the module over $K[t]$ in {prf:ref}`def-semisimple-endomorphism`, and it
holds for spaces of any dimension. In finite dimension it also follows from (1), since the minimal polynomials of the two endomorphisms
divide $\mu_f$.

(3) By {prf:ref}`thm-diagonalisable-endomorphisms`
and {prf:ref}`thm-triangularisable-endomorphisms` the endomorphism $f$ is diagonalisable if and only if $\mu_f$ is a product of polynomials of
degree $1$ and squarefree. (4) If $f^k=0$, then $\mu_f$ divides $t^k$, and as it is squarefree, it divides $t$.
:::

:::{prf:proposition} Commuting semisimple endomorphisms
:label: prop-commuting-semisimple-endomorphisms

Let $K$ be perfect, let $V$ have finite dimension, and let $f$ and $g$ be semisimple endomorphisms of $V$ with $fg=gf$. Then $f+g$, $f-g$,
and $fg$ are semisimple, and so is every endomorphism $\sum_{i,j}c_{ij}f^ig^j$ with $c_{ij}\in K$.
:::

:::{prf:proof}
We may assume that $V\neq\{0\}$. Let $A$ be the commutative ring of all endomorphisms $\sum_{i,j}c_{ij}f^ig^j$. We show first that $0$ is
the only nilpotent element of $A$. Let $\mu_f=q_1\cdots q_k$ with distinct irreducible monic $q_i$
({prf:ref}`thm-semisimple-endomorphisms`). By the Chinese remainder theorem ({prf:ref}`thm-chinese-remainder`)
$K[s]/(\mu_f(s))$ is isomorphic to the product of the fields $L_i=K[s]/(q_i(s))$, so
$$
B=K[s,t]/(\mu_f(s),\mu_g(t))\cong\prod_{i=1}^kL_i[t]/(\mu_g(t)).
$$
No irreducible factor $q$ of $\mu_g$ in $K[t]$ divides $\mu_g'$: if $\mu_g=qr$, then $\mu_g'=q'r+qr'$, and $q$ divides neither $r$, as
$\mu_g$ is squarefree, nor $q'$, as $K$ is perfect. So there are $a,b\in K[t]$ with $a\mu_g+b\mu_g'=1$. The same equation holds in $L_i[t]$.
Hence $\mu_g$ is squarefree in $L_i[t]$, since a polynomial whose square divides $\mu_g$ divides $\mu_g'$ as well. By the Chinese remainder
theorem $L_i[t]/(\mu_g)$ is a finite product of fields. So $B$ is isomorphic to a product of fields $F_1\times\dots\times F_m$. An ideal of
this ring is the product of those $F_j$ in which one of its elements has a component $\neq0$, and $0$ in the other places. So every quotient
of $B$ is isomorphic to a finite product of fields, and $0$ is its only nilpotent element. The ring $A$ is a quotient of $B$, by the
homomorphism with $s\mapsto f$ and $t\mapsto g$.

Let $h\in A$ and suppose that $\mu_h=q^2r$ with a nonconstant $q$. Then $(qr)(h)^2=r(h)\mu_h(h)=0$, so $(qr)(h)$ is a nilpotent element of
$A$ and therefore $0$. This contradicts the minimality of the degree of $\mu_h$. So $h$ is semisimple by
{prf:ref}`thm-semisimple-endomorphisms`.
:::

:::{prf:theorem} Jordan–Chevalley decomposition
:label: thm-jordan-chevalley-decomposition

Let $K$ be a perfect field and let $f$ be an endomorphism of a finite-dimensional vector space $V$ over $K$. There are unique endomorphisms
$d$ and $n$ of $V$ such that $d$ is semisimple, $n$ is nilpotent, $dn=nd$, and
$$
f=d+n.
$$
There are $p,q\in K[t]$ with $d=p(f)$ and $n=q(f)$. In particular $d$ and $n$ commute with every endomorphism that commutes with $f$, and
every subspace that is stable under $f$ is stable under $d$ and $n$.
:::

:::{prf:proof}
*Existence.* Let $P$ be the product of the distinct irreducible monic factors of $\mu_f$. As in the proof of
{prf:ref}`prop-commuting-semisimple-endomorphisms`, $P$ is coprime to $P'$, because $K$ is perfect. Let $A=\{p(f):p\in K[t]\}$, a
commutative ring, and let $I$ be the ideal of $A$ generated by $P(f)$. If $k$ is at least as large as all exponents in the factorisation of
$\mu_f$, then $\mu_f$ divides $P^k$, so $P(f)^k=0$ and $I^k=0$. We use that the sum of a unit $u$ of $A$ and an element $x$ of $I$ is a
unit, since $u+x=u(1+u^{-1}x)$ and $(1+y)\sum_{i<k}(-y)^i=1$ for $y\in I$.

There are $a,b\in K[t]$ with $aP+bP'=1$. So $b(f)P'(f)$ is in $1+I$, and $P'(f)$ is a unit of $A$. For $x\in f+I$ we have
$P'(x)\in P'(f)+I$, so $P'(x)$ is a unit as well. We define a sequence in $f+I$ by
$$
x_0=f,\qquad x_{j+1}=x_j-P(x_j)P'(x_j)^{-1}.
$$
Then $x_{j+1}\in f+I$, since $P(x_j)\in P(f)+I=I$. We show that $P(x_j)\in I^{2^j}$. This is true for $j=0$. For $x,h\in A$ we have
$P(x+h)=P(x)+P'(x)h+h^2z$ with some $z\in A$. For $x=x_j$ and $h=-P(x_j)P'(x_j)^{-1}\in I^{2^j}$ this gives
$P(x_{j+1})=h^2z\in I^{2^{j+1}}$. If $2^j\geq k$, then $P(x_j)=0$. We put $d=x_j$ for such a $j$ and $n=f-d$. The minimal polynomial of $d$
divides $P$, which is squarefree, so $d$ is semisimple by {prf:ref}`thm-semisimple-endomorphisms`. And $n\in I$, so $n^k=0$. Both are in
$A$.

*Uniqueness.* Let $f=d_1+n_1$ be another decomposition with the same properties. Then $d_1$ and $n_1$ commute with $f$, and so with $d$
and $n$, which are polynomials in $f$. The endomorphism $d-d_1=n_1-n$ is semisimple by
{prf:ref}`prop-commuting-semisimple-endomorphisms` and nilpotent, since $n$ and $n_1$ are nilpotent and commute. So it is $0$ by
{prf:ref}`thm-semisimple-endomorphisms`(4).
:::

For an element of an arbitrary algebra over a field, compare {prf:ref}`cor-separable-and-nilpotent-parts`.

:::{prf:proposition} Decomposition of a triangularisable endomorphism
:label: prop-decomposition-triangularisable

Let $K$ be any field and let $f$ be a triangularisable endomorphism of a finite-dimensional vector space $V$ over $K$. Let $d$ be the
endomorphism of $V$ with $d(v)=\lambda v$ for all $\lambda\in K$ and $v\in G_\lambda(f)$. Then $d$ is diagonalisable, $n=f-d$ is nilpotent,
and $dn=nd$. If also $f=d_1+n_1$ with a diagonalisable $d_1$ and a nilpotent $n_1$ that commute, then $d_1=d$ and $n_1=n$. The
characteristic polynomials of $f$ and $d$ are equal.
:::

:::{prf:proof}
By {prf:ref}`thm-triangularisable-endomorphisms` $V$ is the direct sum of the spaces $G_\lambda(f)$, so $d$ exists and is diagonalisable.
On $G_\lambda(f)$, which is stable under $f$, the endomorphism $n$ is $f-\lambda$. So it commutes with $d$, and $n^{\dim V}=0$ by
{prf:ref}`prop-generalised-eigenspaces`(3). By the same proposition $\chi_f=\prod_\lambda(t-\lambda)^{\dim G_\lambda(f)}=\chi_d$.

Let $f=d_1+n_1$ be as in the statement. If $d_1(v)=\lambda v$, then $(f-\lambda)(v)=n_1(v)$, and $E_\lambda(d_1)$ is stable under $n_1$. So
$(f-\lambda)^k(v)=n_1^k(v)$ for all $k$, and $v\in G_\lambda(f)$. Hence $d(v)=\lambda v=d_1(v)$. As $V$ is the sum of the eigenspaces of
$d_1$, we get $d=d_1$ and $n=n_1$.
:::

:::{prf:example} Two matrices and an endomorphism without a decomposition
:label: ex-jordan-chevalley-examples

Let $a,b\in K$, where $K$ is any field. The matrix $A$ with rows $(a,1)$ and $(0,b)$ is upper triangular and has the characteristic polynomial
$(t-a)(t-b)$. By {prf:ref}`prop-decomposition-triangularisable` it is in exactly one way a sum $D+N$ of a diagonalisable matrix $D$
and a nilpotent matrix $N$ with $DN=ND$. If $a\neq b$, then $A$ is diagonalisable, so $D=A$ and $N=0$, and $D$ is not the diagonal matrix with the
entries $a$ and $b$. If $a=b$, then $A-a$ is nilpotent and not zero, so $D=a\,1_2$, and $A$ is not diagonalisable. If $K$ is perfect,
$D$ and $N$ are the parts in {prf:ref}`thm-jordan-chevalley-decomposition`, since diagonalisable endomorphisms are semisimple
({prf:ref}`thm-semisimple-endomorphisms`(3)).

In {prf:ref}`thm-jordan-chevalley-decomposition` the field must be perfect. Let $p$ be a prime number and let $K=\mathbb{F}_p(s)$ be the
field of rational functions in $s$ over the field with $p$ elements. The polynomial $q=t^p-s$ is irreducible in $K[t]$. For in an extension
of $K$ in which $q$ has a zero $r$ we have $q=(t-r)^p$; a monic factor $(t-r)^k$ with $0<k<p$ and coefficients in $K$ would give $kr\in K$
and $r\in K$, but $s$ is not a $p$-th power in $K$. Let $V=K[t]/(q^2)$ and let $f$ be the multiplication by $t$. Suppose that $f=d+n$ with a
semisimple $d$ and a nilpotent $n$ that commute. Then $d$ and $n$ commute with $f$, so $n$ is the multiplication by an element $x$, the
image of the class of $1$. As $x$ is nilpotent, it is a multiple of the class of $q$, and $n^2=0$. In characteristic $p$ this gives
$d^p=(f-n)^p=f^p-n^p=f^p$. So $q(d)=d^p-s=q(f)$, which is not zero, and $q(d)^2=0$. By
{prf:ref}`prop-minimal-polynomial-endomorphism` the minimal polynomial of $d$ divides $q^2$ and does not divide $q$, so it is $q^2$.
This contradicts {prf:ref}`thm-semisimple-endomorphisms`(1).
:::

For a self-adjoint operator on a finite-dimensional inner product space there is an orthonormal basis of eigenvectors
({prf:ref}`thm-finite-dimensional-spectral-theorem`), and for a commuting family of such operators there is a common one
({prf:ref}`thm-simultaneous-diagonalisation`).

% history

The normal form that bears the name of Jordan is in his treatise of 1870 on substitutions and
algebraic equations, for linear substitutions over a field with a prime number of elements (nos.
147–157, pp. 114–126 of {cite}`Jordan1870`). The decomposition of an endomorphism into a semisimple
and a nilpotent part ({prf:ref}`thm-jordan-chevalley-decomposition`) is a later and different
statement, which refers neither to a basis nor to the eigenvalues. It is Theorem 7 in the second
volume of Chevalley's book on Lie groups, which appeared in 1951; there it is stated over a perfect
field, with the uniqueness and with the two parts as polynomials in the given endomorphism.
Chevalley needed it for algebraic groups of matrices, and Borel used the multiplicative version in
his paper of 1956 on such groups. This history is described by Couty, Esterle, and Zarouf (Section 5
of {cite}`CoutyEsterleZarouf2011`), who also give the reasons for the name of the decomposition.

The proof of existence by an iteration as in Newton's method goes back to Chevalley as well
(Section 2, p. 7 of {cite}`CoutyEsterleZarouf2011`). In this proof the page follows the paper of
Couty, Esterle, and Zarouf {cite:p}`CoutyEsterleZarouf2011`, where the statement is for elements of
an arbitrary algebra that are zeros of a polynomial with separable irreducible factors. The
uniqueness is deduced there from the fact that two commuting elements that are zeros of separable
polynomials generate an algebra in which only $0$ is nilpotent, and this is also the way taken here.
The exercises of Chapter XIV of the book of Lang {cite:p}`Lang2002` contain the characterisations of
diagonalisable and triangularisable endomorphisms and the decomposition over algebraically closed
fields. The characterisations are also in Chapters 5 and 8 of the book of Axler {cite:p}`Axler2024`,
over the real and the complex numbers.
The decomposition of an endomorphism whose minimal polynomial is a product of linear factors is
also in the problems of the book of Knapp (Chapter V, Problems 12 to 14 of {cite}`Knapp2016a`),
which is freely available.

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra`, except for the kernels of coprime
polynomials, which are in `Mathlib/RingTheory/Polynomial/Basic.lean` (by Kenny Lau) and `Mathlib/Algebra/Module/Torsion`
(by Pierre-Alexandre Bazin), and a common eigenvector, which is in `Mathlib/Algebra/Lie/Weights` (by Oliver Nash). Generalised
eigenspaces are in `Eigenspace/Basic` and `Eigenspace/Triangularizable` (by Alexander Bentkamp), their dimension in
`Eigenspace/Zero` (by Johan Commelin), and the eigenspaces of diagonal matrices in `Eigenspace/Matrix` (by Jon Bannon
and Jireh Loreaux). Semisimple endomorphisms, commuting families, and the Jordan–Chevalley decomposition are in `Semisimple`,
`Eigenspace/Semisimple`, `Eigenspace/Pi`, and `JordanChevalley` (by Oliver Nash). Other statements were not found
in Mathlib, but they are in Tau Ceti, in the directory `TauCeti/LinearAlgebra`. The files in the folder
`Eigenspace/JointEigenvector`, on the common eigenspaces and eigenvectors of commuting families, are by Chris Birkbeck and the Tau
Ceti contributors, and the following ones by the Tau Ceti contributors: upper triangular matrices in
`Eigenspace/Triangularization.lean` and `Charpoly/Triangular.lean`; the conditions on the characteristic and the minimal
polynomial in `Charpoly/CoprimeFactor.lean`, `Eigenspace/Minpoly.lean`, `Eigenspace/Split.lean`, and
`Eigenspace/DiagonalBasis.lean`; matrices with distinct eigenvalues in `Matrix/Charpoly/Separable.lean`; the
semisimplicity of diagonalisable endomorphisms in `Eigenspace/Semisimple.lean`; the projections onto the kernels of two
coprime polynomials in `End/Aeval.lean`; and the stability of these kernels under commuting endomorphisms in
`Eigenspace/Commute.lean`. A definition of triangularisable and diagonalisable endomorphisms was not found in
Mathlib or in Tau Ceti; the linked theorems are stated with a basis or with the condition that the generalised eigenspaces or the
eigenspaces span the space.
