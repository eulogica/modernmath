(sec-dimension-of-finitely-generated-algebras)=
# Dimension of finitely generated algebras

The dimension of a finitely generated algebra $A$ over a field $k$ is the largest number of elements of $A$ that satisfy no polynomial relation with
coefficients in $k$. If $A$ is an integral domain, this is the transcendence degree over $k$ of the field of fractions of $A$, and all maximal chains
of prime ideals of $A$ have this length. For example, the polynomial ring $k[X_1,\dots,X_n]$ has dimension $n$, and its quotient by a polynomial that
is not constant has dimension $n-1$.

This page contains the theorem on dimension and transcendence degree ({prf:ref}`thm-dimension-and-transcendence-degree`); the formula for the
height of a prime ideal ({prf:ref}`cor-height-in-finitely-generated-domains`) and catenary rings ({prf:ref}`def-catenary-ring` and
{prf:ref}`cor-finitely-generated-algebras-are-catenary`); the dimension in terms of algebraically independent generators
({prf:ref}`prop-dimension-and-algebraic-independence`); the dimension of localisations ({prf:ref}`prop-dimension-of-localisations`), of
quotients by finitely many elements ({prf:ref}`prop-dimension-of-quotients-of-affine-domains`) with the prime ideals of height one of a
polynomial ring ({prf:ref}`cor-dimension-of-hypersurfaces`), and of tensor products
({prf:ref}`prop-dimension-of-tensor-products`), with extensions of the base field ({prf:ref}`cor-dimension-and-base-field`) and
intersections ({prf:ref}`cor-dimension-of-intersections`); heights in integral extensions
({prf:ref}`prop-heights-in-integral-extensions`); generic freeness ({prf:ref}`thm-generic-freeness`) and the dimension of the general fibre
({prf:ref}`thm-dimension-of-the-general-fibre`); and examples ({prf:ref}`ex-chains-of-different-lengths`
and {prf:ref}`ex-two-by-three-matrices`).

**Conventions.** Rings on this page are commutative with $1$, and $k$ is a field. Algebras over a ring and finitely generated algebras
are those of [](#sec-nullstellensatz); the zero algebra is allowed. Finitely generated $k$-algebras are Noetherian
({prf:ref}`cor-noetherian-permanence`). Dimension, heights, and the lengths of chains of prime ideals are those of
{prf:ref}`def-ring-krull-dimension` and {prf:ref}`def-height-of-a-prime-ideal`; the dimension of the zero ring is $-\infty$. A chain of prime
ideals of a ring is *maximal* if it is not part of a longer chain. For an integral domain $A$ that contains $k$ we write
$\operatorname{trdeg}_k(A)$ for the transcendence degree over $k$ of its field of fractions ({prf:ref}`def-transcendence-degree` and
{prf:ref}`prop-transcendence-degree-of-domains`).

(sec-dimension-and-transcendence-degree)=
## Dimension and transcendence degree

:::{prf:theorem} Dimension and transcendence degree
:label: thm-dimension-and-transcendence-degree

Let $A$ be a finitely generated $k$-algebra that is an integral domain.

1. We have $\dim A=\operatorname{trdeg}_k(A)$, and this number is finite.
1. All maximal chains of prime ideals of $A$ have length $\dim A$, and every chain of prime ideals of $A$ is part of a maximal one.
1. For $n\geq0$ the polynomial ring $k[X_1,\dots,X_n]$ has dimension $n$.
:::

:::{prf:proof}
*Step 1: every chain is part of a maximal one.* Let $\mathfrak{p}_0\subsetneq\dots\subsetneq\mathfrak{p}_r$ be a chain of prime ideals. Let
$\mathfrak{m}$ be a maximal ideal that contains $\mathfrak{p}_r$. The ring $A$ is Noetherian, so $\mathfrak{m}$ has finite height by
{prf:ref}`thm-krull-height-theorem`, and the lengths of the chains that end at $\mathfrak{m}$ are bounded. Among the chains that end at
$\mathfrak{m}$ and contain the given one we take one of the greatest length. It is maximal.

*Step 2: hypersurfaces.* Let $P=k[Y_1,\dots,Y_d]$ be a polynomial ring and $\mathfrak{q}$ a prime ideal of $P$ of height one. We show that
$\operatorname{trdeg}_k(P/\mathfrak{q})=d-1$. The ring $P$ is a unique factorisation domain ({prf:ref}`thm-polynomial-rings-over-ufds`), so
$\mathfrak{q}=(f)$ for a polynomial $f$ by {prf:ref}`thm-ufd-height-one-primes`. It is not constant, and after a permutation of the variables
$Y_d$ occurs in $f$. Then $Y_d$ occurs in every nonzero multiple of $f$. So the classes $y_1,\dots,y_{d-1}$ of $Y_1,\dots,Y_{d-1}$ in
$P/\mathfrak{q}$ are algebraically independent. The class $y_d$ is a root of the polynomial $f(y_1,\dots,y_{d-1},Y)$, which is not $0$ because
$f\neq0$ and $y_1,\dots,y_{d-1}$ are algebraically independent. So $y_d$ is algebraic over $k(y_1,\dots,y_{d-1})$, and $\{y_1,\dots,y_{d-1}\}$
is a transcendence basis.

*Step 3: maximal chains.* We show by induction on $d=\operatorname{trdeg}_k(A)$ that every maximal chain
$\mathfrak{p}_0\subsetneq\dots\subsetneq\mathfrak{p}_m$ of prime ideals of $A$ has length $m=d$. By {prf:ref}`thm-noether-normalisation` there
are algebraically independent elements $y_1,\dots,y_n$ of $A$ such that $A$ is a finitely generated module over $P=k[y_1,\dots,y_n]$. So $A$ is
integral over $P$ ({prf:ref}`cor-integral-closure-is-a-ring`(1)), its field of fractions is algebraic over $k(y_1,\dots,y_n)$, and $n=d$.
Since the chain is maximal and $A$ is an integral domain, we have $\mathfrak{p}_0=0$, and $\mathfrak{p}_m$ is a maximal ideal.

If $d=0$, then $A$ is integral over the field $k$. So $A$ is a field by {prf:ref}`lem-integral-extensions-of-fields`, and $m=0$. Let $d>0$. Then
$P$ is not a field, so $A$ is not a field by the same lemma, and $m\geq1$. There is no prime ideal strictly between $0$ and $\mathfrak{p}_1$. We
claim that $\mathfrak{q}=\mathfrak{p}_1\cap P$ has height one. By {prf:ref}`thm-lying-over`(2) it is not $0$. Suppose that there is a prime
ideal $\mathfrak{q}'$ of $P$ with $0\neq\mathfrak{q}'\subsetneq\mathfrak{q}$. The ring $P$ is integrally closed by
{prf:ref}`prop-integrally-closed-domains`(1). So the going down theorem ({prf:ref}`thm-going-down`) gives a prime ideal
$\mathfrak{p}'\subseteq\mathfrak{p}_1$ of $A$ with $\mathfrak{p}'\cap P=\mathfrak{q}'$. Then $\mathfrak{p}'$ is neither $0$ nor $\mathfrak{p}_1$,
a contradiction.

By Step 2 we have $\operatorname{trdeg}_k(P/\mathfrak{q})=d-1$. The ring $A/\mathfrak{p}_1$ is integral over $P/\mathfrak{q}$
({prf:ref}`prop-integral-quotients-fractions`(1)), so $\operatorname{trdeg}_k(A/\mathfrak{p}_1)=d-1$. By
{prf:ref}`prop-prime-ideal-quotients`(4) the ideals $\mathfrak{p}_i/\mathfrak{p}_1$ with $1\leq i\leq m$ form a maximal chain of prime
ideals of $A/\mathfrak{p}_1$, and its length is $m-1$. By induction $m-1=d-1$.

(1) and (2) follow from Steps 1 and 3. (3) The field $k(X_1,\dots,X_n)$ has transcendence degree $n$ over $k$.
:::

:::{prf:corollary} Heights in finitely generated domains
:label: cor-height-in-finitely-generated-domains

Let $A$ be a finitely generated $k$-algebra that is an integral domain.

1. For every prime ideal $\mathfrak{p}$ of $A$ we have $\operatorname{ht}(\mathfrak{p})+\dim(A/\mathfrak{p})=\dim A$.
1. For prime ideals $\mathfrak{p}\subseteq\mathfrak{q}$ of $A$ we have
   $\operatorname{ht}(\mathfrak{q}/\mathfrak{p})=\operatorname{ht}(\mathfrak{q})-\operatorname{ht}(\mathfrak{p})=\dim(A/\mathfrak{p})-\dim(A/\mathfrak{q})$.
1. Every maximal ideal $\mathfrak{m}$ of $A$ has height $\dim A$, that is, $\dim A_{\mathfrak{m}}=\dim A$.
:::

:::{prf:proof}
(1) We join a chain of prime ideals of length $\operatorname{ht}(\mathfrak{p})$ that ends at $\mathfrak{p}$ and a chain of length
$\dim(A/\mathfrak{p})$ that begins at $\mathfrak{p}$. The chain that we obtain is maximal, because the length of each of the two parts is the
greatest possible. So its length is $\dim A$ by {prf:ref}`thm-dimension-and-transcendence-degree`(2).

(2) The ring $A/\mathfrak{p}$ is an integral domain, and $(A/\mathfrak{p})/(\mathfrak{q}/\mathfrak{p})\cong A/\mathfrak{q}$. So (1) gives
$\operatorname{ht}(\mathfrak{q}/\mathfrak{p})=\dim(A/\mathfrak{p})-\dim(A/\mathfrak{q})$. By (1) for $\mathfrak{p}$ and $\mathfrak{q}$ this is
$\operatorname{ht}(\mathfrak{q})-\operatorname{ht}(\mathfrak{p})$.

(3) The field $A/\mathfrak{m}$ has dimension $0$, so this is a case of (1).
:::

:::{prf:definition} Catenary rings
:label: def-catenary-ring

A chain $\mathfrak{p}_0\subsetneq\mathfrak{p}_1\subsetneq\dots\subsetneq\mathfrak{p}_n$ of prime ideals of a ring $R$ is *saturated* if
there is no prime ideal strictly between $\mathfrak{p}_{i-1}$ and $\mathfrak{p}_i$ for $i=1,\dots,n$. The ring $R$ is *catenary* if for all
prime ideals $\mathfrak{p}\subseteq\mathfrak{q}$ of $R$ there is a saturated chain from $\mathfrak{p}$ to $\mathfrak{q}$, and all these chains
have the same length.
:::

:::{prf:corollary} Algebras over a field are catenary
:label: cor-finitely-generated-algebras-are-catenary

Let $A$ be a finitely generated $k$-algebra.

1. The dimension of $A$ is the maximum of the numbers $\operatorname{trdeg}_k(A/\mathfrak{p})$, where $\mathfrak{p}$ runs through the finitely
   many minimal prime ideals of $A$. If $A\neq0$, it is finite.
1. The ring $A$ is catenary, and so is $S^{-1}A$ for every multiplicative set $S$ in $A$. For prime ideals $\mathfrak{p}\subseteq\mathfrak{q}$
   of $A$ the saturated chains from $\mathfrak{p}$ to $\mathfrak{q}$ have length $\dim(A/\mathfrak{p})-\dim(A/\mathfrak{q})$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-minimal-primes`(1) every chain of prime ideals of $A$ is part of a chain that begins at a minimal prime ideal, and
there are only finitely many of these by {prf:ref}`thm-finitely-many-minimal-primes`(2). So $\dim A$ is the maximum of the numbers
$\dim(A/\mathfrak{p})$, and the statement follows from {prf:ref}`thm-dimension-and-transcendence-degree`(1). For $A=0$ there are no minimal
prime ideals, and the maximum is $-\infty$.

(2) By {prf:ref}`cor-height-in-finitely-generated-domains`(1) the length of every chain from $\mathfrak{p}$ to $\mathfrak{q}$ is at most
$\operatorname{ht}(\mathfrak{q}/\mathfrak{p})<\infty$, so there is a saturated one. If
$\mathfrak{p}=\mathfrak{p}_0\subsetneq\dots\subsetneq\mathfrak{p}_n=\mathfrak{q}$ is saturated, then $\mathfrak{p}_i/\mathfrak{p}_{i-1}$ has
height one in the integral domain $A/\mathfrak{p}_{i-1}$, and $\dim(A/\mathfrak{p}_{i-1})-\dim(A/\mathfrak{p}_i)=1$ by the same corollary. The
sum over $i$ gives $n=\dim(A/\mathfrak{p})-\dim(A/\mathfrak{q})$. By {prf:ref}`thm-primes-of-a-localisation`(3) the prime ideals of $S^{-1}A$
correspond to the prime ideals of $A$ that are disjoint from $S$. With $\mathfrak{q}$ also all prime ideals that are contained in $\mathfrak{q}$
are disjoint from $S$. So the saturated chains in $S^{-1}A$ correspond to saturated chains in $A$.
:::

:::{prf:proposition} Dimension and algebraically independent elements
:label: prop-dimension-and-algebraic-independence

Let $A\neq0$ be a $k$-algebra that is generated by finitely many elements $a_1,\dots,a_n$.

1. If $u_1,\dots,u_r$ are algebraically independent elements of $A$ over $k$, then $r\leq\dim A$.
1. There are $\dim A$ elements among $a_1,\dots,a_n$ that are algebraically independent over $k$. In particular $\dim A\leq n$.
:::

:::{prf:proof}
Let $\mathfrak{p}_1,\dots,\mathfrak{p}_s$ be the minimal prime ideals of $A$.

(1) The ring $P=k[u_1,\dots,u_r]\subseteq A$ is an integral domain. Suppose that there is a nonzero element $f_i\in\mathfrak{p}_i\cap P$ for
every $i$. Then the element $f=f_1\cdots f_s$ of $P$ is not $0$, and it is in all minimal prime ideals. So it is nilpotent by
{prf:ref}`prop-minimal-primes`(2), which is impossible in $P$. Hence $\mathfrak{p}_i\cap P=0$ for some $i$. Then the classes of
$u_1,\dots,u_r$ in $A/\mathfrak{p}_i$ are algebraically independent, and $r\leq\operatorname{trdeg}_k(A/\mathfrak{p}_i)\leq\dim A$ by
{prf:ref}`cor-finitely-generated-algebras-are-catenary`(1).

(2) By the same corollary there is an $i$ with $\operatorname{trdeg}_k(A/\mathfrak{p}_i)=\dim A$. By
{prf:ref}`prop-transcendence-degree-of-domains`(1) there is a transcendence basis among the classes of $a_1,\dots,a_n$ in $A/\mathfrak{p}_i$.
Elements of $A$ whose classes in $A/\mathfrak{p}_i$ are algebraically independent are algebraically independent themselves.
:::

For $A=k[X_1,\dots,X_n]/I$ this says that $\dim A$ is the greatest number of elements of a subset $U$ of $\{X_1,\dots,X_n\}$ with $I\cap k[U]=0$.
If $I$ is generated by monomials, then $I\cap k[U]=0$ means that each of these monomials contains a variable that is not in $U$. For example,
$k[X,Y,Z]/(XZ,YZ)$ has dimension $2$, with $U=\{X,Y\}$.

(sec-dimension-of-derived-algebras)=
## Localisations, quotients, and tensor products

:::{prf:proposition} Dimension of localisations
:label: prop-dimension-of-localisations

Let $A$ be a finitely generated $k$-algebra.

1. If $A$ is an integral domain and $f\in A$ is not $0$, then $\dim A_f=\dim A$.
1. For $f\in A$ the dimension of $A_f$ is the maximum of the numbers $\dim(A/\mathfrak{p})$, where $\mathfrak{p}$ runs through the minimal prime
   ideals of $A$ with $f\notin\mathfrak{p}$.
1. For a prime ideal $\mathfrak{q}$ of $A$ the dimension of $A_{\mathfrak{q}}$ is the maximum of the numbers
   $\dim(A/\mathfrak{p})-\dim(A/\mathfrak{q})$, where $\mathfrak{p}$ runs through the minimal prime ideals of $A$ with
   $\mathfrak{p}\subseteq\mathfrak{q}$.
:::

:::{prf:proof}
(1) The ring $A_f=A[1/f]$ is a finitely generated $k$-algebra with the same field of fractions as $A$. So the statement follows from
{prf:ref}`thm-dimension-and-transcendence-degree`(1).

(2) By {prf:ref}`thm-primes-of-a-localisation` the minimal prime ideals of $A_f$ are the $\mathfrak{p}A_f$ for the minimal prime ideals
$\mathfrak{p}$ of $A$ with $f\notin\mathfrak{p}$, and $A_f/\mathfrak{p}A_f$ is the localisation of $A/\mathfrak{p}$ at the class of $f$. So the
statement follows from {prf:ref}`cor-finitely-generated-algebras-are-catenary`(1) and (1).

(3) The dimension of $A_{\mathfrak{q}}$ is $\operatorname{ht}(\mathfrak{q})$. A chain of greatest length that ends at $\mathfrak{q}$ begins at a
minimal prime ideal $\mathfrak{p}$ of $A$, and the greatest length of the chains from $\mathfrak{p}$ to $\mathfrak{q}$ is
$\operatorname{ht}(\mathfrak{q}/\mathfrak{p})=\dim(A/\mathfrak{p})-\dim(A/\mathfrak{q})$ by
{prf:ref}`cor-height-in-finitely-generated-domains`(1).
:::

:::{prf:proposition} Quotients by finitely many elements
:label: prop-dimension-of-quotients-of-affine-domains

Let $A$ be a finitely generated $k$-algebra that is an integral domain.

1. Let $f\in A$ be neither $0$ nor invertible. Then $\dim(A/\mathfrak{p})=\dim A-1$ for every prime ideal $\mathfrak{p}$ that is minimal over
   $(f)$. In particular $\dim(A/(f))=\dim A-1$.
1. Let $f_1,\dots,f_r\in A$. Then $\dim(A/\mathfrak{p})\geq\dim A-r$ for every prime ideal $\mathfrak{p}$ that is minimal over $(f_1,\dots,f_r)$.
:::

:::{prf:proof}
(1) The height of $\mathfrak{p}$ is at most $1$ by {prf:ref}`thm-krull-principal-ideal-theorem`, and it is not $0$ because $f\neq0$. So the
first statement follows from {prf:ref}`cor-height-in-finitely-generated-domains`(1). There are prime ideals that are minimal over $(f)$,
since $(f)\neq A$. They correspond to the minimal prime ideals of $A/(f)$, so the second statement follows from
{prf:ref}`cor-finitely-generated-algebras-are-catenary`(1).

(2) By {prf:ref}`thm-krull-height-theorem` the height of $\mathfrak{p}$ is at most $r$. Apply
{prf:ref}`cor-height-in-finitely-generated-domains`(1).
:::

:::{prf:corollary} Hypersurfaces
:label: cor-dimension-of-hypersurfaces

Let $n\geq1$ and $R=k[X_1,\dots,X_n]$.

1. A prime ideal $\mathfrak{p}$ of $R$ satisfies $\dim(R/\mathfrak{p})=n-1$ if and only if $\mathfrak{p}=(f)$ for an irreducible polynomial $f$.
1. If $f\in R$ is not constant, then $\dim(R/(f))=n-1$, and the prime ideals that are minimal over $(f)$ are the ideals $(g)$, where $g$ is an
   irreducible factor of $f$.
:::

:::{prf:proof}
(1) By {prf:ref}`cor-height-in-finitely-generated-domains`(1) and $\dim R=n$ the condition says that $\mathfrak{p}$ has height one. The ring
$R$ is a unique factorisation domain, so a prime ideal of height one is principal ({prf:ref}`thm-ufd-height-one-primes`), and its generator is
a prime element, hence irreducible. Conversely, an irreducible polynomial $f$ generates a prime ideal by {prf:ref}`thm-ufd-prime-elements`,
and $\dim(R/(f))=n-1$ by {prf:ref}`prop-dimension-of-quotients-of-affine-domains`(1).

(2) The first statement is {prf:ref}`prop-dimension-of-quotients-of-affine-domains`(1). A prime ideal that contains $f$ contains an irreducible
factor $g$ of $f$, and so it contains the prime ideal $(g)$. If $(g)\subseteq(g')$ for two irreducible factors, then $(g)=(g')$. So the minimal ones
are the ideals $(g)$.
:::

:::{prf:proposition} Dimension of tensor products
:label: prop-dimension-of-tensor-products

Let $A$ and $B$ be finitely generated $k$-algebras that are not $0$.

1. We have $\dim(A\otimes_kB)=\dim A+\dim B$.
1. If $A$ and $B$ are integral domains, then $\dim\bigl((A\otimes_kB)/\mathfrak{p}\bigr)=\dim A+\dim B$ for every minimal prime ideal
   $\mathfrak{p}$ of $A\otimes_kB$.
:::

:::{prf:proof}
By {prf:ref}`thm-noether-normalisation` there are polynomial rings $P=k[x_1,\dots,x_d]\subseteq A$ and $Q=k[y_1,\dots,y_e]\subseteq B$ over
which $A$ and $B$ are finitely generated modules. We have $d=\dim A$ and $e=\dim B$ by {prf:ref}`cor-integral-chains` and
{prf:ref}`thm-dimension-and-transcendence-degree`(3). The ring $R=P\otimes_kQ$ is a polynomial ring in $d+e$ variables
({prf:ref}`prop-tensor-products-of-standard-algebras`(1)). Tensor products over the field $k$ preserve injective maps
({prf:ref}`prop-flat-modules`(3)), so the maps $P\otimes_kQ\to A\otimes_kQ\to A\otimes_kB$ are injective, and $R$ is a subring of
$C=A\otimes_kB$. The products of the generators of $A$ and $B$ generate $C$ as an $R$-module. So $C$ is integral over $R$.

(1) By {prf:ref}`cor-integral-chains` we have $\dim C=\dim R=d+e$.

(2) We show first that $rc\neq0$ for all nonzero $r\in R$ and $c\in C$. Let $K$ and $L$ be the fields of fractions of $A$ and $B$. They contain
$E=k(x_1,\dots,x_d)$ and $F=k(y_1,\dots,y_e)$, and $C$ is a subring of $K\otimes_kL$. If $(u_i)$ is a basis of $K$ over $E$ and $(v_j)$ is a
basis of $L$ over $F$, then $K\otimes_kL$ is the direct sum of the subspaces $(E\otimes_kF)(u_i\otimes v_j)$, and these are isomorphic to
$E\otimes_kF$. The ring $E\otimes_kF$ is a ring of fractions of $P\otimes_kQ=R$, with the products $st$ of nonzero elements $s\in P$ and $t\in Q$
as denominators. So it is a subring of the field of fractions of $R$, and $r$ is not a zero divisor in it. This proves the claim.

Now let $\mathfrak{p}$ be a minimal prime ideal of $C$. The ring $C$ is Noetherian, so $\mathfrak{p}$ is associated to $C$
({prf:ref}`prop-minimal-primes-are-associated`), and its elements are zero divisors. Hence $\mathfrak{p}\cap R=0$, and $C/\mathfrak{p}$ is
integral over its subring $R$. By {prf:ref}`cor-integral-chains` we have $\dim(C/\mathfrak{p})=\dim R=d+e$.
:::

:::{prf:corollary} Extension of the base field
:label: cor-dimension-and-base-field

Let $A$ be a finitely generated $k$-algebra, and let $K$ be an extension field of $k$. Then $\dim(K\otimes_kA)=\dim A$. If $A$ is an integral
domain, then $\dim\bigl((K\otimes_kA)/\mathfrak{p}\bigr)=\dim A$ for every minimal prime ideal $\mathfrak{p}$ of $K\otimes_kA$.
:::

:::{prf:proof}
Let $A\neq0$, and let $P=k[x_1,\dots,x_d]\subseteq A$ be as in the proof of {prf:ref}`prop-dimension-of-tensor-products`. As in that
proof, the ring $K\otimes_kA$ is integral over its subring $R=K\otimes_kP$, which is the polynomial ring $K[x_1,\dots,x_d]$. So both have
dimension $d$. Let $A$ be an integral domain with field of fractions $L$. Then $L$ has a basis over $E=k(x_1,\dots,x_d)$, and so $K\otimes_kL$ is
a direct sum of copies of $K\otimes_kE$, which is a ring of fractions of $R$ and an integral domain. So no nonzero element of $R$ is a zero
divisor in $K\otimes_kL$, or in its subring $K\otimes_kA$. The ring $K\otimes_kA$ is Noetherian, because it is a finitely generated $K$-algebra,
and we conclude as in the proof of {prf:ref}`prop-dimension-of-tensor-products`(2).
:::

:::{prf:corollary} Dimension of intersections
:label: cor-dimension-of-intersections

Let $\mathfrak{p}_1$ and $\mathfrak{p}_2$ be prime ideals of $R=k[X_1,\dots,X_n]$, and let $\mathfrak{q}$ be a prime ideal that is minimal over
$\mathfrak{p}_1+\mathfrak{p}_2$. Then
$$
\dim(R/\mathfrak{q})\geq\dim(R/\mathfrak{p}_1)+\dim(R/\mathfrak{p}_2)-n.
$$
:::

:::{prf:proof}
Let $C=R/\mathfrak{p}_1\otimes_kR/\mathfrak{p}_2$. The homomorphism $C\to R/(\mathfrak{p}_1+\mathfrak{p}_2)$ with
$\bar g\otimes\bar h\mapsto\overline{gh}$ is surjective, and its kernel is generated by the $n$ elements
$\delta_i=\overline{X_i}\otimes1-1\otimes\overline{X_i}$. Indeed, modulo the elements $\delta_i$ every element of $C$ is the class of
$\bar g\otimes1$ for some $g\in R$, and the classes of $\bar g\otimes1$ with $g\in\mathfrak{p}_1$ or $g\in\mathfrak{p}_2$ are $0$. So
$\mathfrak{q}$ corresponds to a prime ideal $\mathfrak{q}'$ of $C$ that is minimal over $(\delta_1,\dots,\delta_n)$, and
$C/\mathfrak{q}'\cong R/\mathfrak{q}$. Let $\mathfrak{p}\subseteq\mathfrak{q}'$ be a minimal prime ideal of $C$. By
{prf:ref}`prop-dimension-of-tensor-products`(2) the integral domain $C/\mathfrak{p}$ has dimension
$\dim(R/\mathfrak{p}_1)+\dim(R/\mathfrak{p}_2)$. The prime ideal $\mathfrak{q}'/\mathfrak{p}$ is minimal over the ideal that is generated by the
classes of $\delta_1,\dots,\delta_n$. So the statement follows from {prf:ref}`prop-dimension-of-quotients-of-affine-domains`(2).
:::

In geometric terms, two irreducible closed subsets of the affine space of dimension $n$ of dimensions $r$ and $s$ are disjoint, or all components
of their intersection have dimension at least $r+s-n$. In other spaces this fails: the planes $x=y=0$ and $z=w=0$ in the hypersurface $xz-yw=0$
of dimension $3$ meet in one point.

(sec-integral-extensions-and-general-fibres)=
## Integral extensions and general fibres

If $B$ is a ring that is integral over a subring $A$, then $\dim B=\dim A$ by {prf:ref}`cor-integral-chains`. The heights of single prime
ideals can be different, for example if $B=k[X]\times k$ and $A$ is the image of $k[X]$ under $f\mapsto(f,f(0))$: the prime ideal $k[X]\times0$
of $B$ has height $0$, and it lies over the maximal ideal $(X)$ of $A\cong k[X]$.

:::{prf:proposition} Heights in integral extensions
:label: prop-heights-in-integral-extensions

Let $B$ be integral over its subring $A$, let $\mathfrak{q}$ be a prime ideal of $B$, and let $\mathfrak{p}=\mathfrak{q}\cap A$.

1. We have $\dim(B/\mathfrak{q})=\dim(A/\mathfrak{p})$ and $\operatorname{ht}(\mathfrak{q})\leq\operatorname{ht}(\mathfrak{p})$.
1. If $B$ is an integral domain and $A$ is integrally closed, then $\operatorname{ht}(\mathfrak{q})=\operatorname{ht}(\mathfrak{p})$.
1. If $B$ is an integral domain and $A$ is a finitely generated $k$-algebra, then
   $\operatorname{ht}(\mathfrak{q})=\operatorname{ht}(\mathfrak{p})$.
:::

:::{prf:proof}
(1) The ring $B/\mathfrak{q}$ is integral over $A/\mathfrak{p}$, so the first statement follows from {prf:ref}`cor-integral-chains`. By the
same corollary a chain of prime ideals of $B$ that ends at $\mathfrak{q}$ gives a chain of the same length in $A$, which ends at $\mathfrak{p}$.

(2) Let $\mathfrak{p}_0\subsetneq\dots\subsetneq\mathfrak{p}_r=\mathfrak{p}$ be a chain of prime ideals of $A$. Beginning with
$\mathfrak{q}_r=\mathfrak{q}$, we obtain from {prf:ref}`thm-going-down` prime ideals $\mathfrak{q}_{r-1},\dots,\mathfrak{q}_0$ of $B$ with
$\mathfrak{q}_{i-1}\subseteq\mathfrak{q}_i$ and $\mathfrak{q}_i\cap A=\mathfrak{p}_i$. So $\operatorname{ht}(\mathfrak{q})\geq r$.

(3) By {prf:ref}`thm-noether-normalisation` $A$ is integral over a polynomial ring $P\subseteq A$ over $k$, and then so is $B$. The ring $P$
is integrally closed. By (2) for $P\subseteq A$ and $P\subseteq B$ both $\operatorname{ht}(\mathfrak{p})$ and $\operatorname{ht}(\mathfrak{q})$
are equal to $\operatorname{ht}(\mathfrak{q}\cap P)$.
:::

Let $A$ be an integral domain with field of fractions $K$, and let $B$ be a finitely generated $A$-algebra. For a prime ideal $\mathfrak{p}$ of
$A$ let $\kappa(\mathfrak{p})$ be the field of fractions of $A/\mathfrak{p}$. The ring $\kappa(\mathfrak{p})\otimes_AB$ is the ring of the
*fibre* over $\mathfrak{p}$ of the map $\operatorname{Spec}B\to\operatorname{Spec}A$, and $K\otimes_AB$ is the ring of the *generic
fibre*. The next two theorems compare the fibres over a nonempty open subset of $\operatorname{Spec}A$ with the generic fibre.

:::{prf:theorem} Generic freeness
:label: thm-generic-freeness

Let $A$ be a Noetherian integral domain, let $B$ be a finitely generated $A$-algebra, and let $M$ be a finitely generated $B$-module. Then there
is a nonzero $a\in A$ such that $M_a$ is a free $A_a$-module.
:::

:::{prf:proof}
We note two facts. If $M_a$ is free over $A_a$, then $M_{ab}$ is free over $A_{ab}$ for every nonzero $b\in A$. If $0\to M'\to M\to M''\to0$ is
an exact sequence of $B$-modules, and the statement holds for $M'$ and $M''$, then it holds for $M$. Indeed, there is one $a$ for both, and the
sequence $0\to M'_a\to M_a\to M''_a\to0$ is exact. Since $M''_a$ is free, $M_a$ is isomorphic to $M'_a\oplus M''_a$.

Let $K$ be the field of fractions of $A$, and let $B_K=K\otimes_AB$. This is a finitely generated $K$-algebra, so its dimension is an integer or
$-\infty$. We use induction on $\dim B_K$, for all Noetherian integral domains $A$ at the same time. If $B_K=0$, then $a\cdot1=0$ in $B$ for a
nonzero $a\in A$, and $M_a=0$ is free. Now let $\dim B_K\geq0$, and suppose that the statement holds for all algebras of smaller dimension over
the field of fractions of the base ring, and for all finitely generated modules over them.

The ring $B$ is Noetherian, so $M$ has a finite filtration by submodules with quotients isomorphic to $B/\mathfrak{p}_i$ for prime ideals
$\mathfrak{p}_i$ ({prf:ref}`thm-prime-filtration`). By the second fact we may assume that $M=B/\mathfrak{p}$ for a prime ideal $\mathfrak{p}$.
We have $\dim(B/\mathfrak{p})_K\leq\dim B_K$. So we may replace $B$ by $B/\mathfrak{p}$, and assume that $B$ is an integral domain and $M=B$; if
the dimension of $B_K$ has become smaller, there is nothing to prove. In particular $B_K\neq0$, so $A\to B$ is injective, and $B_K$ is a ring of
fractions of $B$ and an integral domain.

By {prf:ref}`thm-noether-normalisation` there are elements $y_1,\dots,y_n$ of $B_K$ that are algebraically independent over $K$ and such that
$B_K$ is integral over $K[y_1,\dots,y_n]$. We may multiply them by nonzero elements of $A$, and so we assume $y_i\in B$. Each of finitely many
generators of the $A$-algebra $B$ is a root of a monic polynomial with coefficients in $K[y_1,\dots,y_n]$. Let $b\in A$ be a common denominator
of all elements of $K$ that occur in these polynomials. Then $B_b$ is a finitely generated module over $C=A_b[y_1,\dots,y_n]$, by
{prf:ref}`cor-integral-closure-is-a-ring`(1). The ring $C$ is a polynomial ring over $A_b$. By the first fact it is enough to prove the
statement for $A_b$ and $B_b$, so we may assume that $b=1$.

Let $z_1,\dots,z_m$ be a maximal family of elements of $B$ that are linearly independent over $C$; such a family exists, because the field of
fractions of $B$ has finite degree over that of $C$. They generate a free $C$-module $F\subseteq B$, and for every $z\in B$ there is a nonzero
$c\in C$ with $cz\in F$. Since $B$ is a finitely generated $C$-module, there is one nonzero $c\in C$ with $cB\subseteq F$. So $T=B/F$ is a
finitely generated module over $C'=C/(c)$. The ring $C'_K=K[y_1,\dots,y_n]/(c)$ is $0$, or its dimension is $n-1<n=\dim B_K$
({prf:ref}`prop-dimension-of-quotients-of-affine-domains`(1)). By induction there is a nonzero $a\in A$ such that $T_a$ is free over
$A_a$. The $A$-module $C$ is free, with the monomials in $y_1,\dots,y_n$ as a basis. So $F_a$ is free over $A_a$, and by the second fact so is
$B_a$.
:::

:::{prf:theorem} Dimension of the general fibre
:label: thm-dimension-of-the-general-fibre

Let $A$ be a Noetherian integral domain with field of fractions $K$, let $B$ be an integral domain that contains $A$ and is a finitely generated
$A$-algebra, and let $e$ be the transcendence degree over $K$ of the field of fractions of $B$.

1. We have $\dim(K\otimes_AB)=e$, and there is a nonzero $a\in A$ such that $\dim(\kappa(\mathfrak{p})\otimes_AB)=e$ for all prime ideals
   $\mathfrak{p}$ of $A$ with $a\notin\mathfrak{p}$. In particular these fibres are not empty.
1. If $A$ is a finitely generated $k$-algebra, then $e=\dim B-\dim A$.
:::

:::{prf:proof}
(1) The ring $K\otimes_AB$ is a ring of fractions of $B$, and it is a finitely generated $K$-algebra. So it is an integral domain with the same
field of fractions as $B$, and its dimension is $e$ by {prf:ref}`thm-dimension-and-transcendence-degree`(1). As in the proof of
{prf:ref}`thm-generic-freeness` there are $b\in A\setminus\{0\}$ and elements $y_1,\dots,y_e$ of $B$ that are algebraically independent over
$K$ such that $B_b$ is a finitely generated module over the polynomial ring $C=A_b[y_1,\dots,y_e]$. By {prf:ref}`thm-generic-freeness`,
applied to the ring $A_b$ and the $C$-module $B_b/C$, there is a nonzero $a\in A$, which we can take as a multiple of $b$, such that
$(B_b/C)_a=B_a/C_a$ is a free $A_a$-module.

Let $\mathfrak{p}$ be a prime ideal of $A$ with $a\notin\mathfrak{p}$. Then $\kappa=\kappa(\mathfrak{p})$ is an $A_a$-algebra, and
$\kappa\otimes_AB=\kappa\otimes_{A_a}B_a$. Since $B_a/C_a$ is free, $C_a$ is a direct summand of the $A_a$-module $B_a$. So the homomorphism
$\kappa\otimes_{A_a}C_a\to\kappa\otimes_{A_a}B_a$ is injective. The first ring is the polynomial ring $\kappa[y_1,\dots,y_e]$, and the second one
is a finitely generated module over it. By {prf:ref}`cor-integral-chains` both have dimension $e$.

(2) The algebra $B$ is also finitely generated over $k$. So the statement follows from {prf:ref}`thm-dimension-and-transcendence-degree`(1)
and the additivity of the transcendence degree ({prf:ref}`thm-transcendence-degree-in-towers`(2)).
:::

The dimension of special fibres can be greater. For example, let $A=k[X,Y]$ and $B=k[Y,Z]$, where $X$ acts on $B$ as $YZ$. Then $e=0$, and we can
take $a=Y$, because $B_Y=A_Y$. But for $\mathfrak{p}=(X,Y)$ the ring $\kappa(\mathfrak{p})\otimes_AB=B/(YZ,Y)\cong k[Z]$ has dimension $1$.

(sec-examples-of-dimensions)=
## Examples

:::{prf:example} Chains of different lengths
:label: ex-chains-of-different-lengths

1. Let $x,y,z$ be the classes of the variables in the ring $A=k[X,Y,Z]/(XZ,YZ)$. The minimal prime ideals of $A$ are $(z)$ and $(x,y)$, with
   $A/(z)\cong k[X,Y]$ and $A/(x,y)\cong k[Z]$. So $\dim A=2$. The chains
   $$
   (z)\subsetneq(x,z)\subsetneq(x,y,z)\quad\text{and}\quad(x,y)\subsetneq(x,y,z-1)
   $$
   are both maximal. The maximal ideal $\mathfrak{m}=(x,y,z-1)$ has height $1$, so $\dim A_{\mathfrak{m}}<\dim A$, and $\dim A_z=1$. So in
   {prf:ref}`thm-dimension-and-transcendence-degree`(2), {prf:ref}`cor-height-in-finitely-generated-domains`(3), and
   {prf:ref}`prop-dimension-of-localisations`(1) it is necessary to assume that $A$ is an integral domain.
1. Let $R$ be a discrete valuation ring with maximal ideal $(t)$, and let $A=R[X]$. The ideal $(tX-1)$ is maximal, because
   $A/(tX-1)\cong R[1/t]$ is the field of fractions of $R$. It has height $1$ by {prf:ref}`thm-krull-principal-ideal-theorem`. The chain
   $0\subsetneq(t)\subsetneq(t,X)$ shows that the maximal ideal $(t,X)$ has height at least $2$. So
   {prf:ref}`cor-height-in-finitely-generated-domains`(3) is false for finitely generated algebras over $R$. Also $\dim R[1/t]=0<\dim R=1$.
:::

:::{prf:example} Matrices of two rows and three columns with rank at most one
:label: ex-two-by-three-matrices

Let $R=k[X_{ij}:1\leq i\leq2,\ 1\leq j\leq3]$, and let $I$ be the ideal that is generated by the three minors
$$
\Delta_{jl}=X_{1j}X_{2l}-X_{1l}X_{2j},\qquad1\leq j<l\leq3,
$$
of the matrix $(X_{ij})$. Let $\varphi$ be the homomorphism of $k$-algebras from $R$ to the polynomial ring $k[S_1,S_2,T_1,T_2,T_3]$ with
$\varphi(X_{ij})=S_iT_j$. We show that $I$ is the kernel of $\varphi$. Clearly $\varphi(\Delta_{jl})=0$. If two monomials in the $X_{ij}$ have
the same image $S_1^aS_2^bT_1^{c_1}T_2^{c_2}T_3^{c_3}$, then both are products of $a$ variables of the first row and $b$ variables of the second
row, and the column $j$ occurs $c_j$ times in both. Modulo $I$ we may replace $X_{1j}X_{2l}$ by $X_{1l}X_{2j}$, that is, exchange the columns of
a variable of the first row and a variable of the second row. After finitely many exchanges the variables of the first row are the same in both
monomials, and then so are those of the second row. So the two monomials are congruent modulo $I$. Hence every $f\in\ker\varphi$ is congruent
modulo $I$ to a linear combination of monomials with different images, and the coefficients of this combination are $0$, since $\varphi(f)=0$. So
$f\in I$.

Therefore $R/I\cong k[S_iT_j]$ is an integral domain, and $I$ is a prime ideal. The field of fractions of $k[S_iT_j]$ is generated over $k$ by
$S_1T_1$, $S_1T_2$, $S_1T_3$, and $S_2T_1$, because $S_2T_j=S_2T_1\cdot S_1T_j/(S_1T_1)$. These four elements are algebraically independent,
since different monomials in them are different monomials in the variables $S_i$ and $T_j$. So $\dim(R/I)=4$, and $\operatorname{ht}(I)=6-4=2$.

The ideal $I$ cannot be generated by two elements. Indeed let $\mathfrak{n}=(X_{ij})$. The minors are linearly independent homogeneous
polynomials of degree $2$, and all nonzero homogeneous components of the elements of $\mathfrak{n}I$ have degree at least $3$. So the classes of
the three minors in the vector space $I/\mathfrak{n}I$ over $R/\mathfrak{n}=k$ are linearly independent. So a prime ideal of height $2$ in a
polynomial ring can need more than two generators, and in {prf:ref}`thm-krull-height-theorem` the inequality can be strict for every choice of
generators.
:::

% history

The page combines Noether's normalisation theorem with the going down theorem, whose histories are
on [](#sec-nullstellensatz) and [](#sec-integral-extensions). The proof that all maximal chains of
prime ideals have the same length follows the book of Greuel and Pfister, which applies a lemma on
maximal chains in finite extensions (Lemma 3.3.14, pp. 228–229, and Theorem 3.5.1, pp. 235–236 of
{cite}`GreuelPfister2008`). Matsumura proves the equality of dimension and transcendence degree
without normalisation (Theorem 5.6, pp. 34–35 of {cite}`Matsumura1986`). Atiyah and Macdonald show
with the normalisation lemma, and with the dimension theorem for local rings, that the local rings
at all points of an irreducible variety over an algebraically closed field have the dimension that
is defined by the transcendence degree (Theorem 11.25, pp. 124–125 of
{cite}`AtiyahMacdonald1969`).

According to the book of Matsumura, Nagata found the first Noetherian ring that is not catenary in
1956 (p. 31 of {cite}`Matsumura1986`). A Noetherian ring over which all finitely generated
algebras are catenary is called universally catenary, and Matsumura's book contains the inequality
of I. S. Cohen for heights in extensions of Noetherian integral domains and a theorem of Ratliff,
which characterises universally catenary rings by the corresponding equality (Theorems 15.5 and
15.6, pp. 118–120 of {cite}`Matsumura1986`).

The results on localisations and quotients by one element are in the book of Liu (Chapter 2,
Section 5 of {cite}`Liu2002`), those on tensor products and extensions of the base field in the
book of Görtz and Wedhorn (Propositions 5.37 and 5.38, pp. 134–135 of {cite}`GortzWedhorn2020`),
and those on hypersurfaces and intersections, over algebraically closed fields, in the book of
Hartshorne (Sections I.1 and I.7 of {cite}`Hartshorne1977`). Matsumura attributes a more general
form of the theorem on generic freeness to Hochster and Roberts (Theorem 24.1, pp. 185–186 of
{cite}`Matsumura1986`). The theorem on the dimension of the general fibre is in the book of
Shafarevich, together with the lower bound for the dimensions of the components of all fibres
(Theorem 1.25, pp. 75–76 of {cite}`Shafarevich2013`). The dimension of the varieties of matrices
of bounded rank is at the beginning of the book of Bruns and Vetter (Proposition 1.1, p. 5 of
{cite}`BrunsVetter1988`).

% formalisation-note

The formalisation links on this page point mostly to files by the Tau Ceti contributors in the directory `TauCeti/RingTheory`:
`FiniteType.lean`, `Integral.lean`, `Quotient.lean`, and `Equidimensional.lean` in `KrullDimension`, and `Ideal/Height.lean`, on
dimensions and heights; `UniversallyCatenary.lean`, `Catenary.lean`, and `CohenMacaulay/Catenary.lean`, on catenary rings; and
`Spectrum/Prime/GenericFreeness.lean`. The file `TauCeti/Order/Catenary.lean` is on catenary ordered sets,
`TauCeti/Topology/KrullDimension/ClosedCover.lean` on the dimension of a space and of its irreducible components, and
`TauCeti/AlgebraicGeometry/Fibers/TotalDimension.lean` on the dimensions of the fibres of morphisms of schemes.

The links to Mathlib point to files in the directory `Mathlib/RingTheory`: `KrullDimension/Polynomial.lean` (by Jingting Wang,
Sihan Su, Yi Song, and Christian Merten), `KrullDimension/Regular.lean` (by Nailin Guan and Yongle Hu), `Ideal/Height.lean` (by
Wanyi He, Jiedong Jiang, Jingting Wang, Andrew Yang, and Shouxin Zhang), `Ideal/KrullsHeightTheorem.lean` (by the same authors and
Christian Merten), `Ideal/UFD.lean` (by Yongle Hu), and `MvPolynomial/DeterminantalIdeal.lean` (by Jiabai Wang). In both libraries
the dimension of a ring is an element of $\mathbb{N}\cup\{\pm\infty\}$, and it is $-\infty$ for the zero ring. The statements on
the components of tensor products of two integral domains and on the dimension of intersections, and the constancy of the
dimension of the fibres on a nonempty open set, were not found in Mathlib or Tau Ceti at these commits.
