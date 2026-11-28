(sec-division-rings)=
# Division rings

A division ring is a non-zero ring in which every non-zero element is
invertible. The real quaternions are the first example. Wedderburn's little
theorem says that a finite division ring is commutative, and Frobenius's
theorem that the only algebraic division algebras over the real numbers are
$\mathbb{R}$, $\mathbb{C}$ and the quaternions. The Cartan–Brauer–Hua
theorem shows how rigid the multiplicative structure of a division ring is.

:::{prf:example} Quaternions
:label: ex-quaternions

The real quaternions form the $4$-dimensional $\mathbb{R}$-algebra
$\mathbb{H}=\mathbb{R}\oplus\mathbb{R}i\oplus\mathbb{R}j\oplus\mathbb{R}k$
with $i^2=j^2=-1$ and $ij=-ji=k$; its centre is $\mathbb{R}$. For
$\alpha=a+bi+cj+dk$ put $\bar\alpha=a-bi-cj-dk$; then
$\alpha\bar\alpha=\bar\alpha\alpha=a^2+b^2+c^2+d^2$, so every $\alpha\neq0$
is invertible and $\mathbb{H}$ is a division ring. The same construction
gives a division algebra over every field in which $-1$ is not a sum of two
squares, for instance the rational quaternions over $\mathbb{Q}$
(Example 1.1 of {cite}`Lam2001`).
:::

:::{prf:theorem} Wedderburn's little theorem
:label: thm-wedderburn-little

Every finite division ring is a field (Theorem 13.1 of {cite}`Lam2001`). Lam
attributes the theorem to Wedderburn (1905), and the proof below, which
replaces Wedderburn's appeal to a number-theoretic theorem of Birkhoff and
Vandiver by cyclotomic polynomials, to Witt (1931) (pp. 203–204 of {cite}`Lam2001`).
:::

:::{prf:proof}
Let $D$ be a finite division ring with centre $F$, $|F|=q$ and $n=\dim_FD$,
and suppose $n>1$. The class equation of the group $D^*$ of non-zero elements
reads
$$
q^n-1=q-1+\sum_a\frac{q^n-1}{q^{r(a)}-1},
$$
the sum over representatives $a$ of the conjugacy classes with more than one
element, where $r(a)=\dim_FC_D(a)$ for the centraliser $C_D(a)$ of $a$, a
proper divisor of $n$. The cyclotomic polynomial $\Phi_n$ divides
$(x^n-1)/(x^r-1)$ in $\mathbb{Z}[x]$ for every proper divisor $r$ of $n$, so
$\Phi_n(q)$ divides $q-1$. But $|\Phi_n(q)|=\prod_\zeta|q-\zeta|$ over the
primitive $n$-th roots of unity $\zeta$, and $|q-\zeta|>q-1\geq1$ for each of
them, a contradiction (Theorem 13.1 of {cite}`Lam2001`).
:::

:::{prf:corollary}
:label: cor-finite-subgroups-division

Every finite subring of a division ring is a field, and if $D$ is a division
ring of characteristic $p>0$, every finite subgroup of $D^*$ is cyclic
(Corollaries 13.2 and 13.3 of {cite}`Lam2001`). In characteristic zero the
quaternion group $\{\pm1,\pm i,\pm j,\pm k\}\subseteq\mathbb{H}^*$ shows that
this fails (p. 204 of {cite}`Lam2001`).
:::

:::{prf:proof}
A finite subring $R$ of a division ring is a domain, and left multiplication
by a non-zero element is injective, hence bijective on $R$; so $R$ is a
division ring, and a field by {prf:ref}`thm-wedderburn-little`. If $G$ is
a finite subgroup of $D^*$, the set of $\mathbb{F}_p$-linear combinations of
elements of $G$ is a finite subring, hence a field, and finite subgroups of
the multiplicative group of a field are cyclic
(Corollaries 13.2 and 13.3 of {cite}`Lam2001`).
:::

:::{prf:theorem} Jacobson
:label: thm-jacobson-algebraic

Let $D$ be a division algebra over a finite field $F$ in which every element
is algebraic over $F$. Then $D$ is commutative (Theorem 13.11 of {cite}`Lam2001`).
:::

:::{prf:proof}
For $d\in D$, $F[d]$ is a finite field, so $d^{p^n}=d$ for some $n$, where
$p$ is the characteristic. Lam derives from Herstein's lemma
(Lemma 13.8 of {cite}`Lam2001`) that a division ring in which every additive
commutator $ab-ba$ satisfies $(ab-ba)^{m}=ab-ba$ for some $m>1$ is a field
(Theorem 13.9 of {cite}`Lam2001`), and this applies here
(Theorem 13.11 of {cite}`Lam2001`).
:::

:::{prf:theorem} Frobenius's theorem
:label: thm-frobenius

Let $D$ be a division algebra over $\mathbb{R}$ in which every element is
algebraic over $\mathbb{R}$. Then $D$ is isomorphic, as an $\mathbb{R}$-algebra,
to $\mathbb{R}$, $\mathbb{C}$ or $\mathbb{H}$ (Theorem 13.12 of {cite}`Lam2001`).
Lam attributes the theorem to Frobenius (1877), and believes the proof below
to be due to R. Palais (pp. 208–209 of {cite}`Lam2001`). The theorem remains
valid over every real closed field $k$, a field with $\sqrt{-1}\notin k$ such
that $k(\sqrt{-1})$ is algebraically closed (p. 209 of {cite}`Lam2001`); these are
the real closed fields of {prf:ref}`def-real-closed`, by
{prf:ref}`thm-real-closed-characterisations`.
:::

:::{prf:proof}
Suppose $\dim_{\mathbb{R}}D\geq2$. An element outside $\mathbb{R}$ generates a
copy of $\mathbb{C}$; fix one, with $i^2=-1$, and view $D$ as a left
$\mathbb{C}$-vector space. Put $D^{\pm}=\{d\in D:di=\pm id\}$. Every $a\in D$
is $(2i)^{-1}(d^++d^-)$ with $d^\pm=ia\pm ai\in D^\pm$, so
$D=D^+\oplus D^-$. For $d\in D^+$, $\mathbb{C}[d]$ is an algebraic extension
of $\mathbb{C}$, so $D^+=\mathbb{C}$. If $D^-\neq0$, fix $z\neq0$ in $D^-$;
then $x\mapsto xz$ maps $D^-$ injectively into $D^+$, so
$\dim_{\mathbb{C}}D^-=1$ and $\dim_{\mathbb{R}}D=4$. Moreover $z^2\in D^+=
\mathbb{C}$, and $z^2\in\mathbb{R}+\mathbb{R}z$ as $z$ is algebraic over
$\mathbb{R}$; since $z\notin\mathbb{C}$, this gives $z^2\in\mathbb{R}$, and
$z^2<0$ since $z\notin\mathbb{R}$; so $j=z/\sqrt{-z^2}$ satisfies $j^2=-1$ and $ji=-ij$, and
$D=\mathbb{R}\oplus\mathbb{R}i\oplus\mathbb{R}j\oplus\mathbb{R}ij$ is a copy
of $\mathbb{H}$ (Theorem 13.12 of {cite}`Lam2001`).
:::

:::{prf:remark}
:label: rem-frobenius-analogues

Lam lists among the later results in the spirit of Frobenius's theorem the
Gel'fand–Mazur theorem on commutative Banach division algebras
(p. 209 of {cite}`Lam2001`); compare {prf:ref}`thm-simple-abelian`, by which
$\mathbb{C}$ is the only simple abelian unital Banach algebra. For an ordered
group $G$ and a division ring $F$, the formal power series over $F$ with
well-ordered supports in $G$ form a division ring
({prf:ref}`thm-malcev-neumann`), a construction that Lam also presents
(Section 14 of {cite}`Lam2001`).
:::

:::{prf:theorem} Cartan–Brauer–Hua theorem
:label: thm-cartan-brauer-hua

Let $K\subseteq D$ be division rings with $xKx^{-1}\subseteq K$ for every
$x\in D^*$. Then $K=D$ or $K$ is contained in the centre of $D$
(Theorem 13.17 of {cite}`Lam2001`). Lam attributes the theorem independently to
Cartan, Brauer and Hua (p. 211 of {cite}`Lam2001`).
:::

:::{prf:proof}
If $a,c\in D$ do not commute and $b=a-1$, then $b\neq0$ does not commute with
$c$, and
$$
a\bigl(a^{-1}ca-b^{-1}cb\bigr)=c-b^{-1}cb\neq0 .
$$
Suppose $K\neq D$, and let $a\in D\setminus K$ and $c\in K$. If $a$ and $c$
did not commute, then $a^{-1}ca$, $b^{-1}cb$ and $c$ would lie in $K$, and the
identity would give $a\in K$; so $a$ commutes with $c$. For $c'\in K^*$ the
elements $a$ and $ac'$ also lie outside $K$, so both commute with every $c\in
K$, and hence so does $c'=a^{-1}(ac')$. Thus every $c\in K$ commutes with all
of $D$ ((13.13), Proposition 13.7 and Theorem 13.17 of {cite}`Lam2001`).
:::
