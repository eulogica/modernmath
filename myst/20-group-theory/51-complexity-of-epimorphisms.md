(sec-complexity-of-epimorphisms)=
# The complexity of epimorphisms onto virtually abelian groups


That a finitely presented group maps onto a virtually abelian group given by explicit extension data can be certified by data of polynomial
length, and to decide whether it does is NP-complete, already when the target is a fixed finite nonabelian simple group.

For example, let $\Gamma$ be a graph with the vertices $1,\dots,n$, and let $H=\mathbb{Z}^n\times\mathbb{Z}/3\mathbb{Z}$, written
additively, with the basis $e_1,\dots,e_n$ of $\mathbb{Z}^n$ and the generator $t$ of $\mathbb{Z}/3\mathbb{Z}$. The homomorphisms
$\psi\colon H\to H$ with $\psi(3e_i)=3e_i$ for all $i$ and $\psi(t)=t$ are the maps with $\psi(e_i)=e_i+c_it$ for a vector
$c\in(\mathbb{Z}/3\mathbb{Z})^n$, and all of them are automorphisms. Such a map satisfies $\psi(e_i-e_j)\neq e_i-e_j$ for every edge $ij$ of
$\Gamma$ if and only if $c$ is a colouring of $\Gamma$ with three colours. So it is NP-hard to decide whether there is an automorphism with
prescribed values and inequations. That there is one can be certified by data of polynomial length, for all groups given by explicit
extension data ({prf:ref}`thm-isomorphism-virtually-abelian-np`).

This page contains, as its main results, the NP-completeness of the epimorphism problem for targets given by explicit extension data
({prf:ref}`thm-epimorphism-np-complete`), with an elementary certificate for targets whose centre has finite index
({prf:ref}`thm-epimorphism-centre-np`); the same for epimorphisms and solutions of equations with conditions
({prf:ref}`thm-equations-generating-np`), for images of bounded index ({prf:ref}`thm-bounded-index-np`), and for isomorphisms and embeddings
({prf:ref}`thm-isomorphism-virtually-abelian-np`); the computation of the least index of an image and of an embedding with an oracle for
$\mathsf{NP}$ ({prf:ref}`thm-least-index-oracle`); the completeness of the largest Hirsch rank of an image and of the least index for the
classes $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$ and $\mathsf{FP}^{\mathsf{NP}}$ ({prf:ref}`thm-rank-index-complete`); and instances with
conditions in which every solution has a coordinate with exponentially many digits ({prf:ref}`thm-epimorphism-height`).

It also contains the NP-hardness of the epimorphism problem for a fixed finite nonabelian simple target, which is given without proof
({prf:ref}`thm-epimorphism-simple-group-complete`); the explicit groups and the conditions on homomorphisms
({prf:ref}`def-explicit-conditions`); computations with explicit extension data ({prf:ref}`lem-explicit-computations`), presentations of
explicit groups ({prf:ref}`lem-explicit-presentation`), and the lattice of a homomorphism onto a finite group in polynomial time
({prf:ref}`lem-kernel-lattice-polynomial`); the NP-completeness of the clique problem ({prf:ref}`lem-clique-threshold`); the reduction of
the epimorphism problem to surjections of lattices ({prf:ref}`prop-epimorphism-np-reduction`); certificates for images of large Hirsch rank
({prf:ref}`prop-image-rank-np`); the largest Hirsch rank over a fixed projection in polynomial time
({prf:ref}`prop-largest-rank-polynomial`); and conditions given by cosets of subgroups of finite index
({prf:ref}`prop-finite-index-membership`), and the transfer of conditions to a subgroup of finite index
({prf:ref}`lem-conditions-in-subgroups`).

**Conventions.** Computations are those of the page on nondeterministic polynomial time ([](#sec-nondeterministic-polynomial-time)): data
are encoded as in {prf:ref}`def-data-encoding`; the classes $\mathsf{P}$ and $\mathsf{NP}$, reductions, and NP-hard and NP-complete sets are
those of {prf:ref}`def-np-problem` and {prf:ref}`def-polynomial-time-reduction`; the classes $\mathsf{FP}^{\mathsf{NP}}$ and
$\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$ are those of {prf:ref}`def-oracle-classes`; and metric reductions are those of
{prf:ref}`def-metric-reduction`. “Polynomial” means bounded by a polynomial in the size of the input. A finite group is given by its
multiplication table ({prf:ref}`def-problem-for-presentations`(2)), the matrix of its products, so its order is at most the size of an input
that contains it. Groups are written multiplicatively, the elements of $\mathbb{Z}^r$ are columns, and $e_1,\dots,e_r$ is the standard basis
of $\mathbb{Z}^r$. $Q$-lattices and $Q$-maps are those of {prf:ref}`def-lattice-over-finite-group`, and for a function $b\colon Q\to A$ with
values in a $\mathbb{Z}Q$-module, $\delta^1b$ is its coboundary, as in {prf:ref}`def-group-homology`. A certificate is a datum; a verifier
reads the word that it receives as a datum ({prf:ref}`lem-polynomial-time-closure`(5)) and rejects words that are not data of the required
form. The sets of instances of the problems below are sets of data whose membership is decided in polynomial time, by
{prf:ref}`lem-explicit-computations`(1) and the definitions. So if $L$ is one of these problems and belongs to $\mathsf{NP}$, then the set
of the words $\langle x\rangle$ with $x\in L$ belongs to $\mathsf{NP}$ as a decision problem on $\Sigma^*$ with the identity as encoding;
these sets serve as oracles, and two of them are combined into one oracle by replacing $\langle x\rangle$ with $\langle(1,x)\rangle$ and
with $\langle(2,x)\rangle$, respectively.

(sec-explicit-groups-and-conditions)=
## Explicit groups and conditions

:::{prf:definition} Explicit groups and conditions on homomorphisms
:label: def-explicit-conditions

1. A finite presentation $\mathcal{P}=(n;r_1,\dots,r_k)$ as in {prf:ref}`def-problem-for-presentations`(1) is identified with the datum
   $((1,2,\dots,n),r_1,\dots,r_k)$, in which a word $x_{i_1}^{\epsilon_1}\cdots x_{i_l}^{\epsilon_l}$ with $\epsilon_j\in\{1,-1\}$ is the
   sequence $(\epsilon_1i_1,\dots,\epsilon_li_l)$. The first entry lists the generators, so $n$ is at most the size of $\mathcal{P}$, also
   if some generators do not occur in the relators.
1. *Explicit extension data* of rank $r\geq0$ consist of a multiplication table $Q$ on $\{1,\dots,m\}$, of matrices $\rho(q)\in
   M_r(\mathbb{Z})$, and of vectors $\beta(q,t)\in\mathbb{Z}^r$ for $q,t\in Q$, such that $(Q,\rho,\beta)$ are extension data in the sense
   of {prf:ref}`def-extension-data`. They are the datum

   $$
     \mathcal{D}=(Q,r,\rho(1),\dots,\rho(m),\beta(1,1),\beta(1,2),\dots,\beta(m,m)).
   $$

   The group of $\mathcal{D}$ is $H(\mathcal{D})=\mathbb{Z}^r\times_\beta Q$, with the projection $\pi(a,q)=q$, and $A=\mathbb{Z}^r$ is
   identified with the normal subgroup $\mathbb{Z}^r\times\{1\}$. An element $(a,q)$ of $H(\mathcal{D})$ is the datum $(a,q)$.
1. Let $H=H(\mathcal{D})$. A mixed word over $H$ in the variables $z_1,\dots,z_k$ ({prf:ref}`def-equations-over-group`) is the sequence of
   its letters, in which $z_j$, $z_j^{-1}$, and an element $(a,q)$ of $H$ are written $(1,j)$, $(-1,j)$, and $(0,a,q)$. A word in the
   generators of a finite presentation with $n$ generators is regarded as a mixed word in $z_1,\dots,z_n$ that contains no element of $H$.
1. Let $\mathcal{W}$ be a decision problem in $\mathsf{P}$ whose instances are the pairs $(\omega,R)$ of a datum $\omega$ and a matrix $R$
   with integral entries. For a tuple $h\in H^k$ with the entries $h_j=(y_j,\sigma_j)$ let $y(h)\in\mathbb{Z}^{rk}$ be the column with the
   blocks $y_1,\dots,y_k$, and for an integer $u\geq1$ let $R_u(h)\in M_{r+1,k}(\mathbb{Z})$ be the matrix whose $j$-th column consists of
   the residues in $\{0,\dots,u-1\}$ of the entries of $y_j$, followed by the number $\sigma_j\in\{1,\dots,m\}$. A *system of conditions* on
   $k$-tuples, for $\mathcal{W}$, is a tuple $\mathcal{S}=(V,V',\Omega,\mathcal{C})$ of four finite lists, each of which may be empty: of
   mixed words $v$ in $z_1,\dots,z_k$, the *equations* $v=1$; of mixed words $v'$, the *inequations* $v'\neq1$; of pairs $(u,\omega)$ of an
   integer $u\geq1$ and a datum, the *residue conditions*; and of arithmetic circuits $C$ in $rk$ variables, the *polynomial conditions*. A
   tuple $h\in H^k$ *satisfies* $\mathcal{S}$ if $v(h)=1$ for $v\in V$, $v'(h)\neq1$ for $v'\in V'$, $(\omega,R_u(h))\in\mathcal{W}$ for
   $(u,\omega)\in\Omega$, and $P_C(y(h))\neq0$ for $C\in\mathcal{C}$.
1. Let $\mathcal{P}$ have $n$ generators. A *system of conditions for homomorphisms* $G(\mathcal{P})\to H$ is a system of conditions on
   $n$-tuples. A homomorphism $\psi\colon G(\mathcal{P})\to H$ *satisfies* it if $h_\psi=(\psi(x_1),\dots,\psi(x_n))$ does, and we put
   $y(\psi)=y(h_\psi)$ and $R_u(\psi)=R_u(h_\psi)$. The system consists of *word conditions* if each of its equations and inequations is a
   mixed word $wg^{-1}$ in which $w$ is a word in the generators and $g\in H$; such an equation says that $\psi(w)=g$, and such an
   inequation that $\psi(w)\neq g$.
:::

The empty system, in which all four lists are empty, is satisfied by every tuple. Since the last row of $R_u(h)$ records the second
components of the entries of $h$, residue conditions can prescribe these components; they also express tests in finite quotients and
conditions on cosets of subgroups of finite index ({prf:ref}`prop-finite-index-membership`). An equation $\psi(w_1)=\psi(w_2)$ between two
words is the word condition $\psi(w_1w_2^{-1})=1$.

:::{prf:lemma} Computations with explicit extension data
:label: lem-explicit-computations

Let $\mathcal{D}$ be explicit extension data of rank $r$ with the group $H=\mathbb{Z}^r\times_\beta Q$, let $m=|Q|$, and let $c\geq1$ be an
integer such that all entries of the matrices $\rho(q)$ and of the vectors $\beta(q,t)$ have absolute value at most $c$.

1. The set of the explicit extension data belongs to $\mathsf{P}$ as a set of data.
1. The map that sends $(\mathcal{D},v,h)$, for a mixed word $v$ over $H$ in $k$ variables and $h\in H^k$, to the value $v(h)$ is computable
   in polynomial time. If the entries of the first components of $h_1,\dots,h_k$ and of the elements of $H$ that occur in $v$ have absolute
   value at most $c$, then the entries of the first component of $v(h)$ have absolute value at most $3r^2c^3|v|$, where $|v|$ is the number
   of letters of $v$.
1. There is a map computable in polynomial time that sends a finite sequence of vectors $b_1,\dots,b_N\in\mathbb{Z}^d$, with $N\geq1$ and
   $d\geq0$, to a tuple $(\ell,Y,Z,\tau)$ of an integer $\ell\geq0$, matrices $Y\in M_{\ell,d}(\mathbb{Z})$ and $Z\in
   M_{d,\ell}(\mathbb{Z})$, and $\tau\in\{0,1\}$, such that, with $S$ the subgroup generated by $b_1,\dots,b_N$: $YZ$ is the identity
   matrix, $\{v\in\mathbb{Z}^d:Yv=0\}=S^{\mathrm{sat}}$, $\ell=d-\operatorname{rank}S$, and $\tau=1$ if and only if $S=S^{\mathrm{sat}}$. In
   particular $v\mapsto Yv$ is a surjective homomorphism from $\mathbb{Z}^d$ onto $\mathbb{Z}^\ell$ with the kernel $S^{\mathrm{sat}}$.
1. Let $h_j=(y_j,\sigma_j)\in H$ for $1\leq j\leq k$, with $k\geq0$, and let $S$ be the subgroup of $H$ that they generate. The following
   are computed from $(\mathcal{D},h_1,\dots,h_k)$ in polynomial time: the subgroup $P=\pi(S)$ of $Q$, which is generated by
   $\sigma_1,\dots,\sigma_k$; for every $p\in P$ a word $s(p)$ in $z_1,\dots,z_k$, without inverses of variables and with at most $|P|-1$
   letters, whose value at $(\sigma_1,\dots,\sigma_k)$ is $p$, such that $s(1)$ is empty and every initial segment of $s(p)$ is $s(p')$ for
   some $p'\in P$; the vectors $x(p)$ with $(x(p),p)=s(p)(h)$; and the vectors

   $$
     g_{p,j}=x(p)+\rho(p)y_j+\beta(p,\sigma_j)-x(p\sigma_j)\qquad(p\in P,\ 1\leq j\leq k).
   $$

   The value of the mixed word $s(p)z_js(p\sigma_j)^{-1}$ at $h$ is $(g_{p,j},1)$, and the vectors $g_{p,j}$ generate the group $S\cap A$.
   The Hirsch rank $h(S)$ is the rank of the matrix with the columns $g_{p,j}$; the subgroup $S$ has finite index if and only if $h(S)=r$,
   and then $[H:S]=[Q:P]\cdot[A:S\cap A]$ is computed in polynomial time. Whether a given element of $H$ lies in $S$ is decided in
   polynomial time.
1. Let $\sigma\in Q^k$, and let $L=\mathbb{Z}^r\oplus(\mathbb{Z}Q)^k$ and $\varepsilon_1,\dots,\varepsilon_k$ be as in
   {prf:ref}`lem-formal-coordinates-of-words`, with the basis of $L$ that consists of $e_1,\dots,e_r$ and of the elements $q\varepsilon_i$
   for $1\leq i\leq k$ and $q\in Q$. Let $\rho_L(p)$ be the matrix of the action of $p\in Q$ on $L$, which is $\rho(p)$ on $\mathbb{Z}^r$
   and maps $q\varepsilon_i$ to $(pq)\varepsilon_i$. Then $(Q,\rho_L,\beta)$, with $\beta$ regarded as a function with values in $L$, are
   explicit extension data of rank $r+mk$ whose group is $L\times_\beta Q$, and they are computed from $(\mathcal{D},\sigma)$ in polynomial
   time. For a mixed word $v$ over $H$ in $k$ variables, the element $(\xi_v,q_v)$ of {prf:ref}`lem-formal-coordinates-of-words` is computed
   from $(\mathcal{D},\sigma,v)$ in polynomial time. For $\xi\in L$ let $\xi_A\in\mathbb{Z}^r$ be its component in $\mathbb{Z}^r$, let
   $\xi_{i,q}$ be its coordinate at $q\varepsilon_i$, and let $\Lambda(\xi)\in M_{r,rk}(\mathbb{Z})$ be the matrix whose $i$-th block of $r$
   columns is $\sum_{q\in Q}\xi_{i,q}\rho(q)$. Then for every $h\in H^k$ whose entries have the second components $\sigma_1,\dots,\sigma_k$
   we have $F_h(\xi)=\xi_A+\Lambda(\xi)y(h)$ and $v(h)=\bigl((\xi_v)_A+\Lambda(\xi_v)y(h),\,q_v\bigr)$.
:::

:::{prf:proof}
(1) A datum of the form of {prf:ref}`def-explicit-conditions`(2) is explicit extension data if and only if the table is a multiplication
table (associativity in $m^3$ instances, $1$ is the identity, every element has an inverse), $\rho(1)$ is the identity matrix,
$\rho(q)\rho(t)=\rho(qt)$ for all $q,t$, and $\beta$ satisfies the $2m+m^3$ equations of {prf:ref}`def-extension-data`. If
$\rho(q)\rho(t)=\rho(qt)$ and $\rho(1)=1$, then $\rho(q)\rho(q^{-1})=1$, so $\rho(q)\in\operatorname{GL}_r(\mathbb{Z})$ and $\rho$ is a
homomorphism. These are polynomially many tests of integer arithmetic, each in polynomial time ({prf:ref}`prop-modular-polynomial-time`(5)).

(2) The value is computed letter by letter: start with $(0,1)$ and multiply on the right by $h_j$, by $h_j^{-1}$, or by the element of $H$
in the letter, with $(x,q)(y,t)=(x+\rho(q)y+\beta(q,t),qt)$ and $(y,t)^{-1}=(-\rho(t^{-1})(y+\beta(t,t^{-1})),t^{-1})$
({prf:ref}`lem-group-of-a-cocycle`(1)). For $r=0$ there is nothing to show. Let $r\geq1$. The factor $(y',t)$ of each step has entries of
absolute value at most $\max(c,rc\cdot2c)=2rc^2$, so a step adds to the first component a vector $\rho(q)y'+\beta(q,t)$ whose entries have
absolute value at most $r\cdot c\cdot2rc^2+c\leq3r^2c^3$. After $|v|$ steps the bound $3r^2c^3|v|$ holds, and the numbers that occur have
size polynomial in that of the input, so the computation takes polynomial time.

(3) Let $G\in M_{d,N}(\mathbb{Z})$ have the columns $b_j$. {prf:ref}`prop-modular-polynomial-time`(8), applied to the transposed matrix
$G^{\mathsf T}$ and the vector $0$, gives a matrix $W\in M_{d,\ell}(\mathbb{Z})$, $\ell=d-\operatorname{rank}G$, whose columns form a basis
of $S^\perp=\{u\in\mathbb{Z}^d:u^{\mathsf T}b_j=0\text{ for all }j\}$; put $Y=W^{\mathsf T}$. The group $S^\perp$ is the kernel of $u\mapsto
G^{\mathsf T}u$, a homomorphism to a torsion-free group, so it is saturated ({prf:ref}`lem-saturated-sublattices`(5)), and
$\mathbb{Z}^d=S^\perp\oplus T$ for a subgroup $T$ ({prf:ref}`lem-saturated-sublattices`(2)). Adding to $W$ the columns of a basis of $T$
gives an invertible integral matrix, whose transpose is invertible too and has $Y$ as its first $\ell$ rows. Hence $v\mapsto Yv$ is
surjective. Let $U_{\mathbb{Q}}\subseteq\mathbb{Q}^d$ be the space of the rational solutions of $G^{\mathsf T}u=0$; it is the orthogonal
complement of $\mathbb{Q}S$ for the standard bilinear form, and $\mathbb{Q}S^\perp=U_{\mathbb{Q}}$ by
{prf:ref}`lem-saturated-sublattices`(4), since $S^\perp=\mathbb{Z}^d\cap U_{\mathbb{Q}}$. So $Yv=0$ if and only if $v$ is orthogonal to
$U_{\mathbb{Q}}$, that is, $v\in\mathbb{Q}S$, and for $v\in\mathbb{Z}^d$ this means $v\in S^{\mathrm{sat}}$
({prf:ref}`lem-saturated-sublattices`(3)). The columns of $Z$ are integral solutions of $Yx=e_c$ for $c=1,\dots,\ell$, which exist by the
surjectivity and are found by {prf:ref}`prop-modular-polynomial-time`(8). A basis of $S^{\mathrm{sat}}=\{v:Yv=0\}$ is found in the same way
(it is the standard basis if $\ell=0$), and $\tau=1$ if and only if each of its vectors $w$ satisfies $Gx=w$ for some $x\in\mathbb{Z}^N$,
which is decided by {prf:ref}`prop-modular-polynomial-time`(8). All of this takes polynomial time.

(4) Starting from $P_0=\{1\}$ and $s(1)$ empty, the elements of $Q$ are visited in the order of a breadth-first search: when $p$ is visited,
every $p\sigma_j$ that has not been reached is reached, with $s(p\sigma_j)=s(p)z_j$. The reached elements form the set of the products of
the $\sigma_j$, which is the subgroup $P$ generated by them, because $Q$ is finite and so $\sigma_j^{-1}$ is a positive power of $\sigma_j$.
Every word $s(p)$ has as many letters as there are steps of the search before $p$ is reached, at most $|P|-1$, its initial segments are
words $s(p')$, and its value at $(\sigma_1,\dots,\sigma_k)$ is $p$. The vectors $x(p)$ are computed by (2), with entries of absolute value
at most $3r^2c'^3m$, where $c'$ is the largest of $c$ and of the absolute values of the entries of the $y_j$. We have $(x(p),p)\in S$,
$x(1)=0$, and $P=\pi(S)$, since $S$ is generated by the $h_j$. By {prf:ref}`prop-subgroup-coordinates`(5) and (1) the vectors $g_{p,j}$
generate $S\cap A$, and

$$
(a,q)\in S\iff q\in P\text{ and }a-x(q)\in S\cap A.
$$

The value of $s(p)z_js(p\sigma_j)^{-1}$ at $h$ is $(x(p),p)(y_j,\sigma_j)(x(p\sigma_j),p\sigma_j)^{-1}$. Here
$(x(p),p)(y_j,\sigma_j)=(z,p\sigma_j)$ with $z=x(p)+\rho(p)y_j+\beta(p,\sigma_j)$, and $(z,q)=(z-x',1)(x',q)$ for $q=p\sigma_j$ and
$x'=x(q)$, since $\beta(1,q)=0$. So the value is $(z-x',1)=(g_{p,j},1)$.

The group $H$ is finitely generated and virtually abelian ({prf:ref}`prop-groups-of-extension-data`(1)), and its subgroup $A$ is free
abelian of rank $r$ and has the finite index $m$. By {prf:ref}`prop-hirsch-rank`(1) and {prf:ref}`def-hirsch-rank`,
$h(S)=\operatorname{rank}(S\cap A)$ and $h(H)=r$, and by {prf:ref}`prop-hirsch-rank`(2) $S$ has finite index if and only if $h(S)=r$. The
rank of the matrix $\Gamma$ with the columns $g_{p,j}$ is computed by {prf:ref}`prop-modular-polynomial-time`(6). If it is $r$, then
$[H:S]=[Q:P]\cdot[A:S\cap A]$ by {prf:ref}`prop-subgroup-coordinates`(3) and (1), and $[A:S\cap A]=1$ if $r=0$. If $r\geq1$,
{prf:ref}`thm-kannan-bachem`(1) gives $U$ with $\det U=\pm1$ and a lower triangular $T$ with positive diagonal and $\Gamma U=(T\;0)$; then
$S\cap A=T\mathbb{Z}^r$, and $[\mathbb{Z}^r:T\mathbb{Z}^r]=\det T$ by {prf:ref}`prop-integral-linear-systems`(3), applied to $T$, whose only
$r$-minor is $\det T$. Membership is the displayed test, in which $a-x(q)\in S\cap A$ always holds if $r=0$, and otherwise is the
solvability of $\Gamma x=a-x(q)$ over $\mathbb{Z}$ ({prf:ref}`prop-modular-polynomial-time`(8)). The sizes of all these objects are
polynomial, so the computations take polynomial time.

(5) The matrices $\rho_L(p)$ are block diagonal, with the block $\rho(p)$ and $k$ permutation matrices of size $m$, and $\rho_L$ is a
homomorphism. The identities of a normalised $2$-cocycle hold for $\beta$ with values in $L$, because $\mathbb{Z}^r$ is a submodule of $L$.
So these are explicit extension data, of size polynomial in that of $(\mathcal{D},\sigma)$, and $(\xi_v,q_v)$ is the value of $v$ at the
tuple of the elements $(\varepsilon_i,\sigma_i)$ of $L\times_\beta Q$, in which an element $(a,q)$ of $H$ is the element $(a,q)$ of
$L\times_\beta Q$ with $a\in\mathbb{Z}^r \subseteq L$; it is computed by (2). The homomorphism $F_h$ of
{prf:ref}`lem-formal-coordinates-of-words`(1) is the identity on $\mathbb{Z}^r$ and maps $q\varepsilon_i$ to
$qF_h(\varepsilon_i)=\rho(q)y_i$. Hence $F_h(\xi)=\xi_A+\sum_{i,q}\xi_{i,q}\rho(q)y_i=\xi_A+\Lambda(\xi)y(h)$, and the formula for $v(h)$ is
{prf:ref}`lem-formal-coordinates-of-words`(1).
:::

The presentation of a group of extension data in {prf:ref}`cor-presentation-from-cocycle` contains the powers $a^v$, whose length is the sum
of the absolute values of the entries of $v$. Generators for the powers $a_i^{2^b}$ give a presentation of polynomial size.

:::{prf:lemma} Presentations of explicit groups
:label: lem-explicit-presentation

Let $\mathcal{D}$ be explicit extension data of rank $r$ with the group $H$ and the table $Q=\{1,\dots,m\}$, and let $N\geq1$ be an integer
such that all entries of the matrices $\rho(q)$ and of the vectors $\beta(q,t)$ have absolute value less than $2^N$; such an $N$ is called
*admissible* for $\mathcal{D}$. For an integer $c$ with $|c|<2^{N+1}$ and $1\leq i\leq r$ let $\langle c\rangle_i$ be the word
$a_{i,b_1}^{\epsilon}\cdots a_{i,b_l}^{\epsilon}$, where $\epsilon$ is the sign of $c$ and $b_1<\dots<b_l$ are the positions of the digits
$1$ of $|c|$ in base $2$ (the empty word if $c=0$), and for $v\in\mathbb{Z}^r$ with entries of absolute value less than $2^{N+1}$ let
$\langle v\rangle=\langle v_1\rangle_1\cdots\langle v_r\rangle_r$. Let $\mathcal{P}_N(\mathcal{D})$ be the finite presentation with the
generators $a_{1,0},\dots,a_{1,N},a_{2,0},\dots,a_{r,N},t_1,\dots, t_m$, in this order, and the relators

$$
\begin{aligned}
&a_{i,b}^2a_{i,b+1}^{-1}&&(1\leq i\leq r,\ 0\leq b<N),\\
&a_{i,0}a_{j,0}a_{i,0}^{-1}a_{j,0}^{-1}&&(1\leq i<j\leq r),\\
&t_qa_{i,0}t_q^{-1}\langle\rho(q)e_i\rangle^{-1}&&(q\in Q,\ 1\leq i\leq r),\\
&t_qt_{q'}t_{qq'}^{-1}\langle\beta(q,q')\rangle^{-1}&&(q,q'\in Q).
\end{aligned}
$$

1. There is an isomorphism $\theta\colon G(\mathcal{P}_N(\mathcal{D}))\to H$ with $\theta(a_{i,b})=(2^be_i,1)$ and $\theta(t_q)=(0,q)$.
1. The presentation $\mathcal{P}_N(\mathcal{D})$ is computed from $\mathcal{D}$ and $N$ in time polynomial in
   $|\langle\mathcal{D}\rangle|+N$, and the least admissible $N$ is at most $|\langle\mathcal{D}\rangle|$. For $(a,q)\in H$ whose first
   component has entries of absolute value less than $2^{N+1}$, the word $\langle a\rangle t_q$ represents $\theta^{-1}(a,q)$, and it has at
   most $r(N+1)+1$ letters.
:::

:::{prf:proof}
(1) In $H$ we have $(x,1)(y,1)=(x+y,1)$, $(x,1)(0,q)=(x,q)$, and $(0,q)(x,1)=(\rho(q)x,q)$, because $\beta$ is normalised. So the elements
$(2^be_i,1)$ satisfy the first two kinds of relators, and the element of $H$ that a word $\langle v\rangle$ maps to is $(v,1)$. Further
$(0,q)(e_i,1)(0,q)^{-1}=(\rho(q)e_i,q)(0,q)^{-1}=(\rho(q)e_i,1)$ and $(0,q)(0,q')=(\beta(q,q'),qq')=(\beta(q,q'),1)(0,qq')$. So all relators
are mapped to $1$, and $\theta$ is a homomorphism by {prf:ref}`thm-von-dyck`.

By {prf:ref}`cor-presentation-from-cocycle`, $H$ has a presentation with generators $a_i$ and $t_q$ that are mapped to $(e_i,1)$ and
$(0,q)$, and with the relations $a_ia_j=a_ja_i$, $t_qa_it_q^{-1}=a^{qe_i}$, and $t_qt_{q'}=a^{\beta(q,q')}t_{qq'}$, where
$a^v=a_1^{v_1}\cdots a_r^{v_r}$. In $G(\mathcal{P}_N(\mathcal{D}))$ the first relators give $a_{i,b}=a_{i,0}^{2^b}$ by induction on $b$, so
$\langle c\rangle_i=a_{i,0}^c$, and the word $\langle v\rangle$ represents $a_{1,0}^{v_1}\cdots a_{r,0}^{v_r}$. Hence the elements $a_{i,0}$
and $t_q$ of $G(\mathcal{P}_N(\mathcal{D}))$ satisfy the relations of that presentation, and {prf:ref}`thm-von-dyck` gives a homomorphism
$\psi\colon H\to G(\mathcal{P}_N(\mathcal{D}))$ with $\psi(e_i,1)=a_{i,0}$ and $\psi(0,q)=t_q$. The homomorphism $\theta\circ\psi$ fixes the
generators $(e_i,1)$ and $(0,q)$ of $H$, so it is the identity. The image of $\psi$ contains $a_{i,0}$, the powers $a_{i,b}=a_{i,0}^{2^b}$,
and $t_q$, so $\psi$ is surjective. Since $\theta\circ\psi$ is injective, $\psi$ is injective, hence an isomorphism, and $\theta=\psi^{-1}$.

(2) The presentation has $r(N+1)+m$ generators and at most $rN+r^2+rm+m^2$ relators, each with at most $4+r(N+1)$ letters, and its letters
are integers of absolute value at most $r(N+1)+m$; the binary digits of the entries of $\rho(q)$ and $\beta(q,q')$ are read off from
$\mathcal{D}$. An entry $x$ of $\mathcal{D}$ has the size $1+\ell(|x|)$, so $|x|<2^{|\langle\mathcal{D}\rangle|}$. The word $\langle
a\rangle t_q$ represents $\theta^{-1}((a,1)(0,q))=\theta^{-1}(a,q)$ by the computation in (1), and it has at most $r(N+1)+1$ letters.
:::

:::{prf:lemma} The lattice of a homomorphism in polynomial time
:label: lem-kernel-lattice-polynomial

Let $\mathcal{P}=(n;r_1,\dots,r_k)$ be a finite presentation with $G=G(\mathcal{P})$, let $Q$ be a multiplication table, and let $\sigma\in
Q^n$ be such that $x_i\mapsto\sigma_i$ defines a homomorphism $\varphi\colon G\to Q$. Let $P=\varphi(G)$ and $K=\ker\varphi$. Let $s(p)$,
for $p\in P$, be the words of {prf:ref}`lem-explicit-computations`(4) for the explicit extension data of rank $0$ of $Q$ and the elements
$\sigma_1,\dots,\sigma_n$, read as words in $x_1,\dots,x_n$, and let $M$, $\kappa\colon K\to M$, $\alpha$, and $\Phi$ be those that
{prf:ref}`prop-kernel-lattice` assigns to the surjective homomorphism $\varphi\colon G\to P$ and to the elements represented by the words
$s(p)$.

1. The group $K$ is generated by the elements $k_{p,i}$ that are represented by the words $s(p)x_is(p\sigma_i)^{-1}$, for $p\in P$ and
   $1\leq i\leq n$.
1. There are an integer $\ell\geq0$ and an isomorphism $\lambda\colon M\to\mathbb{Z}^\ell$ of abelian groups such that the following are
   computed from $(\mathcal{P},Q,\sigma)$ in polynomial time: $\ell$; the matrices $\rho_M(p)$ by which the elements $p\in P$ act on $M$
   with respect to the basis $\lambda^{-1}(e_1),\dots,\lambda^{-1}(e_\ell)$; and the vectors $\lambda(\alpha(p,p'))$ for $p,p'\in P$.
   Moreover, for a word $w$ in $x_1,\dots,x_n$ that represents $g\in G$, the element $\varphi(g)$ and the vector
   $\lambda(\kappa(gs(\varphi(g))^{-1}))$, which with $\varphi(g)$ gives $\Phi(g)$, are computed from $(\mathcal{P},Q,\sigma,w)$ in
   polynomial time.
1. Whether the abelian group $K_{\mathrm{ab}}=K/K'$ is torsion-free is decided from $(\mathcal{P},Q,\sigma)$ in polynomial time.
:::

:::{prf:proof}
Let $F_n$ be the free group on $x_1,\dots,x_n$ with the homomorphism $\pi\colon F_n\to G$, and let $L_\varphi=\pi^{-1}(K)$. Two elements
$g,g'$ of $F_n$ lie in the same coset of $L_\varphi$ if and only if $\varphi(\pi(g))=\varphi(\pi(g'))$. So the set $T$ of the words $s(p)$
contains exactly one word from each coset, it contains the empty word, and it is closed under initial segments: it is a Schreier transversal
of $L_\varphi$ ({prf:ref}`def-schreier-transversal`), and $\overline w=s(\varphi(\pi(w)))$ for every word $w$. The words $s(p)$ are computed
by {prf:ref}`lem-explicit-computations`(4) and have at most $|P|-1$ letters. Let $Y$ be the set of the symbols $y_{p,i}=y_{s(p),x_i}$, with
$|Y|=|P|n$; then $\sigma_Y(y_{p,i})$ is represented by $s(p)x_is(p\sigma_i)^{-1}$, where $\sigma_Y$ is the homomorphism of
{prf:ref}`def-schreier-transversal`(3). For $t\in T$ and a word $w$ the rewritten word $\tau_t(w)$ is computed letter by letter: the words
$t_j$ of {prf:ref}`def-schreier-transversal`(2) are $s(p_j)$, where $p_j$ is the image in $Q$ of the word $t$ followed by the first $j$
letters of $w$, so $\tau_t(w)$ has as many letters as $w$ and is computed in polynomial time.

(1) By {prf:ref}`thm-reidemeister-schreier`(1), $K$ has the presentation

$$
K=\bigl\langle Y\bigm|\tau_1(t)\ (t\in T),\ \tau_t(r_j)\ (t\in T,\ 1\leq j\leq k)\bigr\rangle
$$

with the homomorphism $\pi\circ\sigma_Y$, and if a word $w$ represents an element of $K$, then $\tau_1(w)$ represents it in this
presentation. In particular $K$ is generated by the elements $\pi\sigma_Y(y_{p,i})=k_{p,i}$.

(2) For a word $v$ in $Y$ let $\operatorname{e}(v)\in\mathbb{Z}^Y$ be the vector of the exponent sums of the letters, and let
$B\subseteq\mathbb{Z}^Y$ be the subgroup generated by the vectors $\operatorname{e}(\tau_1(t))$ and $\operatorname{e}(\tau_t(r_j))$. Let
$R_Y$ be the normal subgroup of the free group $F(Y)$ generated by the relators of the presentation in (1), so that $\pi\sigma_Y$ induces an
isomorphism $F(Y)/R_Y\cong K$. The homomorphism $\operatorname{e}\colon F(Y)\to\mathbb{Z}^Y$ is surjective with the kernel $F(Y)'$, and it
maps conjugate elements to the same vector. Hence $\operatorname{e}(R_Y)\subseteq B$, and $\operatorname{e}^{-1}(B)=F(Y)'R_Y$: if
$\operatorname{e}(g)=\sum_jc_j\operatorname{e}(\varrho_j)$ for relators $\varrho_j$, then $g\prod_j\varrho_j^{-c_j}\in F(Y)'$. So
$\operatorname{e}$ induces an isomorphism from $F(Y)/F(Y)'R_Y$, which is $K_{\mathrm{ab}}$ by the isomorphism $F(Y)/R_Y\cong K$, onto
$\mathbb{Z}^Y/B$. Thus the class of $k\in K$ in $K_{\mathrm{ab}}$ corresponds to $\operatorname{e}(v)+B$ for every word $v$ in $Y$ with
$\pi\sigma_Y(v)=k$, in particular for $v=\tau_1(w)$ if the word $w$ in $x_1,\dots,x_n$ represents $k$. The torsion subgroup of
$\mathbb{Z}^Y/B$ is $B^{\mathrm{sat}}/B$ ({prf:ref}`lem-saturated-sublattices`(3)).

Let $(\ell,Y_B,Z_B,\tau)$ be the tuple that {prf:ref}`lem-explicit-computations`(3) computes from the generators of $B$. Since
$\{v:Y_Bv=0\}=B^{\mathrm{sat}}$ and $Y_B$ is surjective, there is exactly one isomorphism $\lambda\colon M\to\mathbb{Z}^\ell$ with
$\lambda(\kappa(k))=Y_B\operatorname{e}(v)$ whenever $\pi\sigma_Y(v)=k$. Let $p\in P$. For $y\in Y$ let $C_p\in M_{|Y|}(\mathbb{Z})$ have
the column $\operatorname{e}(\tau_1(s(p)w_ys(p)^{-1}))$ at $y$, where $w_y$ is the word $s(p')x_is(p'\sigma_i)^{-1}$ for $y=y_{p',i}$. By
{prf:ref}`prop-kernel-lattice`(1), $p\,\kappa(k)=\kappa(s(p)ks(p)^{-1})$, so the action of $p$ maps
$\lambda^{-1}(Y_Be_y)=\kappa(\pi\sigma_Y(y))$ to $\lambda^{-1}(Y_BC_pe_y)$. Hence $\rho_M(p)Y_B=Y_BC_p$, and $\rho_M(p)=Y_BC_pZ_B$ since
$Y_BZ_B=1$. Similarly

$$
\lambda(\alpha(p,p'))=Y_B\operatorname{e}\bigl(\tau_1(s(p)s(p')s(pp')^{-1})\bigr)
$$

and

$$
\lambda\bigl(\kappa(gs(\varphi(g))^{-1})\bigr)=Y_B\operatorname{e}\bigl(\tau_1(ws(\varphi(g))^{-1})\bigr),
$$

where $\varphi(g)$ is the image of $w$ in $Q$. The words that are rewritten have at most $4|P|$ letters, or as many as a relator or as $w$
plus $|P|$; there are $|P|(k+1)$ generators of $B$ and $|P|^2n$ columns of the matrices $C_p$. So all these objects are computed in
polynomial time.

(3) The group $K_{\mathrm{ab}}\cong\mathbb{Z}^Y/B$ is torsion-free if and only if $B=B^{\mathrm{sat}}$, that is, $\tau=1$.
:::

(sec-epimorphisms-onto-explicit-groups)=
## Epimorphisms onto explicit groups

That the epimorphism problem is NP-hard comes from finite nonabelian simple targets. The following theorem is given here without proof.

:::{prf:theorem} NP-hardness of epimorphisms onto a fixed finite simple group
:label: thm-epimorphism-simple-group-complete

Let $G_0$ be a finite nonabelian simple group, let $X$ be a set with an encoding over a finite alphabet, and let $E\subseteq X$ be a
decision problem in $\mathsf{NP}$. There is a map $x\mapsto\mathcal{P}(x)$ from $X$ to the finite presentations, computable in polynomial
time, such that for every $x\in X$ every homomorphism $G(\mathcal{P}(x))\to G_0$ other than the trivial one is surjective, and such that
$x\in E$ if and only if there is a nontrivial homomorphism $G(\mathcal{P}(x))\to G_0$.
:::

In its source the theorem is stated for sets of words, and the presentations are those of the fundamental groups of triangulated homology
$3$-spheres, given by their triangulations: deciding whether there is a nontrivial homomorphism to $G_0$ is NP-complete under reductions in
polynomial time, even under the promise that every nontrivial homomorphism is surjective, and the reductions produce instances that satisfy
the promise. A finite presentation of the fundamental group of a finite simplicial complex, with a generator for every edge, a relator for
every triangle, and relators that make the edges of a spanning tree trivial, is computed from the triangulation in polynomial time; this
gives the form stated here, and an encoded set is reduced to a set of words by its encoding, as explained after {prf:ref}`thm-cook-levin`.
Since a surjective homomorphism onto $G_0\neq1$ is not trivial, $x\in E$ if and only if there is a surjective homomorphism
$G(\mathcal{P}(x))\to G_0$. The alternating group $A_5$ is a finite nonabelian simple group ({prf:ref}`thm-alternating-group-simple`).

:::{prf:theorem} Certificates for epimorphisms onto groups whose centre has finite index
:label: thm-epimorphism-centre-np

Let $\mathcal{D}$ be explicit extension data with the group $H(\mathcal{D})=\mathbb{Z}^r\times_\beta Q$.

1. The centre of $H(\mathcal{D})$ has finite index if and only if $\rho(q)$ is the identity matrix for every $q\in Q$.
1. Let $\mathrm{EPI}_{\mathrm{c}}$ be the decision problem whose instances are the pairs $(\mathcal{P},\mathcal{D})$ of a finite
   presentation and explicit extension data such that $\rho(q)$ is the identity matrix for every $q$, and whose positive instances are those
   for which there is a surjective homomorphism $G(\mathcal{P})\to H(\mathcal{D})$. Then $\mathrm{EPI}_{\mathrm{c}}$ belongs to
   $\mathsf{NP}$, with certificates that consist of the images $\sigma_1,\dots,\sigma_n\in Q$ of the generators under a surjective
   homomorphism $\varphi\colon G(\mathcal{P})\to Q$ and of a matrix $T$ with entries in $\{0,\dots,|Q|-1\}$ as in
   {prf:ref}`cor-epimorphism-finite-index-centre`(1); they are verified by the integral linear algebra of
   {prf:ref}`lem-explicit-computations` and {prf:ref}`lem-kernel-lattice-polynomial`.
1. The problem $\mathrm{EPI}_{\mathrm{c}}$ is NP-complete. For every finite nonabelian simple group $G_0$ and explicit extension data
   $\mathcal{D}_0$ of rank $0$ whose group is isomorphic to $G_0$, the set of the finite presentations $\mathcal{P}$ with
   $(\mathcal{P},\mathcal{D}_0)\in\mathrm{EPI}_{\mathrm{c}}$ is NP-hard.
:::

:::{prf:proof}
(1) Let $H=H(\mathcal{D})$ and $A=\mathbb{Z}^r\times\{1\}$. If all $\rho(q)$ are the identity, then $(x,p)(a,1)=(x+a,p)=(a,1)(x,p)$ for all
$(x,p)\in H$ and $a\in\mathbb{Z}^r$, because $\beta$ is normalised; so $A$ is central, and it has the finite index $|Q|$. Conversely, let
the centre $Z$ have finite index $d$. Then $Z\cap A$ has index at most $d$ in $A$, so $d!\,a$ lies in $Z\cap A$ for every
$a\in\mathbb{Z}^r$, because the quotient $A/(Z\cap A)$ is a finite group of order dividing $d!$. For $z\in Z\cap A$ and $q\in Q$ we have
$(\rho(q)z,q)=(0,q)(z,1)=(z,1)(0,q)=(z,q)$. So $d!\,\rho(q)a=d!\,a$, hence $\rho(q)a=a$ for all $a$.

(2) Let $(\mathcal{P},\mathcal{D})$ be an instance, with $n$ generators, $m=|Q|$, rank $r$, and $A=\mathbb{Z}^r$. The verifier receives a
datum $(\sigma,T)$. It checks that $\sigma\in Q^n$, that every relator of $\mathcal{P}$ has the value $1$ at $\sigma$ in $Q$, so that
$x_i\mapsto\sigma_i$ defines a homomorphism $\varphi\colon G(\mathcal{P})\to Q$, and that $\varphi$ is surjective, that is, the subgroup $P$
of {prf:ref}`lem-explicit-computations`(4) is $Q$. If $r=0$, it accepts. Otherwise it computes by
{prf:ref}`lem-kernel-lattice-polynomial`(2) the rank $\ell$ of $M$, the matrices $\rho_M(q)$, and the vectors $\lambda(\alpha(q,t))$, and by
{prf:ref}`lem-explicit-computations`(3), applied to the vector $0$ of $\mathbb{Z}^\ell$ and the vectors $\rho_M(q)e_i-e_i$ with $q\in Q$ and
$1\leq i\leq\ell$, a tuple $(n_L,Y,Z,\tau)$. It checks that $r\leq n_L$, that $T\in M_{r,n_L}(\mathbb{Z})$ has entries in $\{0,\dots,m-1\}$,
and then:

- (a) if $r=n_L$, that $\det T\equiv\pm1\pmod m$; if $r<n_L$, that $T$ has rank $r$ modulo $p$ for every prime number $p$ that divides $m$;
- (b) that there are vectors $b(q)\in\mathbb{Z}^r$, for $q\in Q$, with

  $$
    TY\lambda(\alpha(q,t))-\beta(q,t)=b(t)-b(qt)+b(q)\qquad(q,t\in Q).
  $$

The prime divisors of $m$ are found by trial division, since $m$ is at most the size of the input, and the ranks, the determinant, and the
solvability of the system in (b) are decided by {prf:ref}`prop-modular-polynomial-time`(6) and (8). The numbers $m$, $n$, and $r$ are at
most the size of the input, and $n_L\leq\ell\leq mn$, so the certificate has polynomial length and the verifier works in polynomial time.

Correctness. The subgroup $S$ of $M$ generated by the elements $qx-x$ corresponds under $\lambda$ to the subgroup generated by the vectors
$\rho_M(q)e_i-e_i$, since $qx-x$ is additive in $x$. So $v\mapsto Yv$ induces an isomorphism from $L=M/S^{\mathrm{sat}}$ onto
$\mathbb{Z}^{n_L}$, and with the bases that $\lambda$ and this isomorphism define, the homomorphism $g_T\circ\eta$ of
{prf:ref}`cor-epimorphism-finite-index-centre`(1) has the matrix $TY$. The class $(g_T\circ\eta)_*[\alpha]$ is the class of
$(g_T\circ\eta)\circ\alpha$ ({prf:ref}`prop-group-homology-functoriality`), and the coboundaries of degree $2$ are the functions $\delta^1b$
({prf:ref}`def-group-homology`), which for the trivial action on $A$ are $(q,t)\mapsto b(t)-b(qt)+b(q)$. So (b) above is condition (b) of
the corollary for $T_0=T$, and (a) is condition (a). By {prf:ref}`cor-epimorphism-finite-index-centre`(1), the verifier accepts some
certificate with the first component $\sigma$ if and only if there is a surjective homomorphism $\psi$ with $\pi\circ\psi=\varphi$; for
$r=0$ this holds since $\psi=\varphi$ will do. Every surjective homomorphism $\psi\colon G(\mathcal{P})\to H(\mathcal{D})$ has a surjective
projection $\pi\circ\psi$. So the instance is positive if and only if some certificate is accepted.

(3) Let $G_0$ and $\mathcal{D}_0$ be as stated; the matrices $\rho(q)$ of $\mathcal{D}_0$ are empty, so $(\mathcal{P},\mathcal{D}_0)$ is an
instance for every $\mathcal{P}$, and $H(\mathcal{D}_0)\cong G_0$. Let $E\subseteq X$ belong to $\mathsf{NP}$, and let
$x\mapsto\mathcal{P}(x)$ be the map of {prf:ref}`thm-epimorphism-simple-group-complete`. Then $x\in E$ if and only if there is a surjective
homomorphism $G(\mathcal{P}(x))\to G_0$, as noted after that theorem. So $x\mapsto\mathcal{P}(x)$ is a reduction of $E$ to the set of the
presentations $\mathcal{P}$ with $(\mathcal{P},\mathcal{D}_0)\in\mathrm{EPI}_{\mathrm{c}}$, and $x\mapsto(\mathcal{P}(x),\mathcal{D}_0)$ is
a reduction of $E$ to $\mathrm{EPI}_{\mathrm{c}}$. With (2) and $G_0=A_5$ ({prf:ref}`thm-alternating-group-simple`) this shows that
$\mathrm{EPI}_{\mathrm{c}}$ is NP-complete.
:::

For a general target the condition on the classes in $H^2(Q;A)$ depends on the residue of a lattice map modulo $|Q|$, and the lattice map
itself need not be small. Certificates for the surjective lattice maps with a residue condition ({prf:ref}`prop-lattice-surjection-np`) give
the general case.

:::{prf:proposition} Reduction to surjections of lattices
:label: prop-epimorphism-np-reduction

There are a decision problem $\mathcal{W}_{\mathrm{coh}}$ in $\mathsf{P}$, whose instances are pairs of a datum and a matrix with integral
entries, and a map computable in polynomial time with the following property. It assigns to every triple $(\mathcal{P},\mathcal{D},\sigma)$
of a finite presentation $\mathcal{P}$ with $n$ generators, explicit extension data $\mathcal{D}$ with the group $H=\mathbb{Z}^r\times_\beta
Q$ and the projection $\pi$, and $\sigma\in Q^n$ such that $x_i\mapsto\sigma_i$ defines a surjective homomorphism $\varphi\colon
G(\mathcal{P})\to Q$ an instance $x=(Q,M,A,u,\omega)$ of the problem (S) of {prf:ref}`def-surjection-problems` for
$\mathcal{W}_{\mathrm{coh}}$, with $A=\mathbb{Z}^r$ and $u=|Q|$, such that there is a surjective homomorphism $\psi\colon G(\mathcal{P})\to
H$ with $\pi\circ\psi=\varphi$ if and only if $x$ is positive.
:::

:::{prf:proof}
Let $m=|Q|$. By {prf:ref}`lem-kernel-lattice-polynomial`(2) we compute $\ell$, the matrices $\rho_M(q)$, and the vectors
$\alpha'(q,t)=\lambda(\alpha(q,t))$, so that $\lambda$ identifies the $Q$-lattice $M$ of {prf:ref}`prop-lifting-epimorphisms` with
$\mathbb{Z}^\ell$ and the matrices $\rho_M(q)$ and the cocycle $\alpha$ with $\alpha'$. A $Q$-map $f\colon M\to A$ is then a matrix $A_f\in
M_{r,\ell}(\mathbb{Z})$ with $A_f\rho_M(q)=\rho(q)A_f$ for all $q$. Put $x=(Q,\rho_M,\rho,m,\omega)$ with
$\omega=(Q,\rho_M,\rho,\alpha',\beta,m)$. Let $\mathcal{W}_{\mathrm{coh}}$ be the set of the pairs $(\omega,R)$ in which $\omega$ has this
form, for some multiplication table $Q$ of order $m$, matrices $\rho_M(q)\in M_\ell(\mathbb{Z})$ and $\rho(q)\in M_r(\mathbb{Z})$, and
vectors $\alpha'(q,t)\in\mathbb{Z}^\ell$ and $\beta(q,t)\in\mathbb{Z}^r$, and $R\in M_{r,\ell}(\mathbb{Z})$, such that the linear system

$$
\begin{gathered}
(R+mX)\rho_M(q)=\rho(q)(R+mX),\\
(R+mX)\alpha'(q,t)-\beta(q,t)=b(q)+\rho(q)b(t)-b(qt)\qquad(q,t\in Q)
\end{gathered}
$$

in the unknowns $X\in M_{r,\ell}(\mathbb{Z})$ and $b(q)\in\mathbb{Z}^r$ for $q\in Q$ has an integral solution. This is decided in polynomial
time by {prf:ref}`prop-modular-polynomial-time`(8); if the system has no equations, because $r=0$, it is solvable. So
$\mathcal{W}_{\mathrm{coh}}$ belongs to $\mathsf{P}$, and $x$ is computed in polynomial time.

Let $\psi$ be a surjective homomorphism with $\pi\circ\psi=\varphi$, and let $(f,b)$ be its pair ({prf:ref}`prop-lifting-epimorphisms`(1));
$f$ is surjective by {prf:ref}`prop-lifting-epimorphisms`(2). With $R=R_m(f)$ and $X=(A_f-R)/m$ the pair $(X,b)$ solves the system, so $f$
is a solution of $x$. Conversely, let $f$ be a solution of $x$, so that $f$ is a surjective $Q$-map and the system for $R=R_m(f)$ has a
solution $(X,b)$. The matrix $R+mX$ is that of a $Q$-map $f'\colon M\to A$, and $f-f'$ takes values in $mA$, because $A_f-R$ and $mX$ have
entries in $m\mathbb{Z}$. The second equations say that $f'\circ\alpha-\beta=\delta^1b$, so $f'_*[\alpha]=[\beta]$
({prf:ref}`prop-group-homology-functoriality` and {prf:ref}`def-group-homology`). By {prf:ref}`lem-congruent-maps-cohomology`,
$f_*[\alpha]=f'_*[\alpha]=[\beta]$, and by {prf:ref}`prop-lifting-epimorphisms`(3) there is a surjective homomorphism $\psi$ with
$\pi\circ\psi=\varphi$.
:::

:::{prf:theorem} NP-completeness of the epimorphism problem
:label: thm-epimorphism-np-complete

Let $\mathrm{EPI}$ be the decision problem whose instances are the pairs $(\mathcal{P},\mathcal{D})$ of a finite presentation and explicit
extension data, and whose positive instances are those for which there is a surjective homomorphism $G(\mathcal{P})\to H(\mathcal{D})$. Then
$\mathrm{EPI}$ is NP-complete.
:::

:::{prf:proof}
Let $R_S$ and $q_S$ be a verifier and a polynomial for the problem (S) for $\mathcal{W}_{\mathrm{coh}}$, which belongs to $\mathsf{NP}$ by
{prf:ref}`prop-lattice-surjection-np`. A certificate for $(\mathcal{P},\mathcal{D})$ is a pair $(\sigma,w)$. The verifier checks, as in the
proof of {prf:ref}`thm-epimorphism-centre-np`(2), that $\sigma$ defines a surjective homomorphism $\varphi\colon G(\mathcal{P})\to Q$,
computes the instance $x$ of {prf:ref}`prop-epimorphism-np-reduction`, and accepts if and only if $(x,w)\in R_S$. This takes polynomial time
({prf:ref}`lem-polynomial-time-closure`). The size of $x$ is bounded by a polynomial in that of $(\mathcal{P},\mathcal{D})$, so the
certificates of length at most $q_S(|x|)$ for $x$ give certificates of polynomial length. By {prf:ref}`prop-lifting-epimorphisms`, there is
a surjective homomorphism $G(\mathcal{P})\to H(\mathcal{D})$ if and only if there is a surjective $\varphi\colon G(\mathcal{P})\to Q$ with a
surjective lift, and by {prf:ref}`prop-epimorphism-np-reduction` this holds if and only if some $\sigma$ gives a positive instance $x$. So
$\mathrm{EPI}$ belongs to $\mathsf{NP}$. Every instance of the problem $\mathrm{EPI}_{\mathrm{c}}$ of {prf:ref}`thm-epimorphism-centre-np`
is an instance of $\mathrm{EPI}$, and it is positive for both problems or for neither, so the inclusion is a reduction, and $\mathrm{EPI}$
is NP-hard by {prf:ref}`thm-epimorphism-centre-np`(3) and {prf:ref}`prop-polynomial-time-reduction-properties`(4).
:::

(sec-conditions-and-isomorphisms)=
## Conditions, subgroups of bounded index, and isomorphisms

:::{prf:theorem} Generating solutions of equations with conditions
:label: thm-equations-generating-np

Let $\mathcal{W}$ be a decision problem in $\mathsf{P}$ whose instances are pairs of a datum and a matrix with integral entries.

1. Let $\mathrm{GEN}_{\mathcal{W}}$ be the decision problem whose instances are the tuples $(\mathcal{D},k,w_1,\dots,w_t,\mathcal{S})$ of
   explicit extension data $\mathcal{D}$ with the group $H$, an integer $k\geq0$, which is written as the list $(1,\dots,k)$, so that $k$ is
   at most the size of the instance, mixed words $w_1,\dots,w_t$ over $H$ in $z_1,\dots,z_k$ with $t\geq0$, and a system $\mathcal{S}$ of
   conditions on $k$-tuples for $\mathcal{W}$, and whose positive instances are those for which some $h\in H^k$ satisfies $\mathcal{S}$ and
   $w_1(h),\dots,w_t(h)$ generate $H$. Then $\mathrm{GEN}_{\mathcal{W}}$ belongs to $\mathsf{NP}$.
1. The instances of the decision problem $\mathrm{EPI}_{\mathcal{W}}$ are the triples $(\mathcal{P},\mathcal{D},\mathcal{S})$ of a finite
   presentation, explicit extension data, and a system of conditions for homomorphisms $G(\mathcal{P})\to H(\mathcal{D})$ for $\mathcal{W}$,
   and its positive instances are those for which there is a surjective homomorphism $G(\mathcal{P})\to H(\mathcal{D})$ that satisfies
   $\mathcal{S}$. Then $\mathrm{EPI}_{\mathcal{W}}$ is NP-complete.
:::

:::{prf:proof}
(1) Let $(\mathcal{D},k,w_1,\dots,w_t,\mathcal{S})$ be an instance with $H=\mathbb{Z}^r\times_\beta Q$, $m=|Q|$, $A=\mathbb{Z}^r$, and
$\mathcal{S}=(V,V',\Omega,\mathcal{C})$, where $\Omega=((u_1,\omega_1),\dots,(u_c,\omega_c))$ with $c\geq0$. Let $\sigma\in Q^k$. Let $L$,
the elements $\varepsilon_i$, the matrices $\rho_L(q)$, and the elements $(\xi_v,q_v)$ of $L\times_\beta Q$ be those of
{prf:ref}`lem-explicit-computations`(5), computed for the words $v$ in $V$, in $V'$, and among $w_1,\dots,w_t$. In the basis of $L$ we list
$e_1,\dots,e_r$ first and then, for $i=1,\dots,k$, the elements $q\varepsilon_i$ for $q=1,\dots,m$; so $\varepsilon_j$ is the basis vector
with the number $c_j=r+(j-1)m+1$. Call $\sigma$ *admissible* if the elements $q_{w_1},\dots,q_{w_t}$ generate $Q$ and $q_v=1$ for every
$v\in V$. For admissible $\sigma$ let $g_{p,j}\in L$, for $p\in Q$ and $1\leq j\leq t$, be the vectors that
{prf:ref}`lem-explicit-computations`(4) computes for the explicit extension data of $L\times_\beta Q$ and the elements
$(\xi_{w_j},q_{w_j})$, let $V'_1$ be the set of the $v'\in V'$ with $q_{v'}=1$, and let $u=u_1\cdots u_c$, with $u=1$ if $c=0$. Let
$x_\sigma$ be the instance

$$
x_\sigma=\bigl(Q,L,A,(g_{p,j})_{p,j},\ (e_1,\dots,e_r,(\xi_v)_{v\in V}),\ (e_1,\dots,e_r,(0)_{v\in V}),\ u,\ \omega_\sigma\bigr)
$$

with $\omega_\sigma=(m,r,k,\sigma,\Omega)$, of the problem (G) of {prf:ref}`def-surjection-problems`, in which the second list consists of
the vectors $s$ of (G) and the third one of their prescribed values in $A$; here $L$ and $A$ are given by the matrices $\rho_L(q)$ and
$\rho(q)$. Let $\mathcal{W}_G$ be the set of the pairs $(\omega',R)$ in which $\omega'=(m,r,k,\sigma,\Omega)$ has this form and $R\in
M_{r,r+mk}(\mathbb{Z})$ is such that $(\omega_l,R_l)\in\mathcal{W}$ for $l=1,\dots,c$, where $R_l\in M_{r+1,k}(\mathbb{Z})$ is the matrix
whose $j$-th column consists of the residues modulo $u_l$ of the entries of the column of $R$ with the number $c_j$, followed by $\sigma_j$.
It belongs to $\mathsf{P}$ and depends only on $\mathcal{W}$. Finally, let $C_\sigma$ be the arithmetic circuit in the $r(r+mk)$ entries
$X_{ab}$ of a matrix $X\in M_{r,r+mk}$ that computes the product of the polynomials $P_C(Y)$ for $C\in\mathcal{C}$, where
$Y\in\mathbb{Z}^{rk}$ consists of the blocks $(X_{1c_j},\dots,X_{rc_j})$ for $j=1,\dots,k$, and of the polynomials
$\sum_{a=1}^r\bigl(\sum_bX_{ab}(\xi_{v'})_b\bigr)^2$ for $v'\in V'_1$; it is the constant $1$ if there are no factors. Then $x_\sigma$,
$C_\sigma$, and the admissibility of $\sigma$ are computed from the instance and $\sigma$ in polynomial time, by
{prf:ref}`lem-explicit-computations` and {prf:ref}`lem-polynomial-time-closure`.

We claim: if $\sigma$ is admissible, then $h\mapsto F_h$ is a bijection from the set of the tuples $h\in H^k$ with the second components
$\sigma_1,\dots,\sigma_k$ that satisfy $\mathcal{S}$ and for which $w_1(h),\dots,w_t(h)$ generate $H$ onto the set of the solutions $F$ of
$x_\sigma$ with $P_{C_\sigma}(A_F)\neq0$; and if $\sigma$ is not admissible, no tuple with these second components has these properties.
Indeed, a $Q$-map $F\colon L\to A$ is a homomorphism of $\mathbb{Z}Q$-modules, and it is the identity on $A$ if and only if $F(e_c)=e_c$ for
$c=1,\dots,r$. So by {prf:ref}`lem-formal-coordinates-of-words`(1) the maps $F_h$ are exactly the $Q$-maps with these values, $h\mapsto F_h$
is injective, the column of $A_{F_h}$ with the number $c_j$ is $y_j$, and $v(h)=(F_h(\xi_v),q_v)$ for every mixed word $v$. Hence $v(h)=1$
for $v\in V$ if and only if $q_v=1$ and $F_h(\xi_v)=0$; for $v'\in V'$ we have $v'(h)\neq1$ if and only if $q_{v'}\neq1$ or
$F_h(\xi_{v'})\neq0$, that is, the factor of $v'$ in $C_\sigma$ is not $0$ at $A_{F_h}$; $R_{u_l}(h)$ is the matrix $R_l$ formed from
$R=R_u(F_h)$, because $u_l$ divides $u$; and $y(h)$ is the vector $Y$ formed from $A_{F_h}$. By
{prf:ref}`lem-formal-coordinates-of-words`(2) and (3), the elements $w_j(h)$ generate $H$ if and only if the $q_{w_j}$ generate $Q$ and
$F_h(M)=A$, where $M$ is the subgroup generated by the vectors $g_{p,j}$, which is a $\mathbb{Z}Q$-submodule of $L$ when the $q_{w_j}$
generate $Q$; then $M$ is also the sublattice generated by the vectors $qg_{p,j}$. Since a product of rational numbers is not $0$ if and
only if each factor is not $0$, the claim follows.

By {prf:ref}`prop-surjection-polynomial-np`(1), applied to the problem (G) for $\mathcal{W}_G$ and with no auxiliary variables, there are a
verifier $R_G$ and a polynomial $q_G$ for the problem $(G)_C$ of the pairs $(x,C)$. A certificate for the instance is a pair $(\sigma,w)$;
the verifier checks that $\sigma\in Q^k$ is admissible, computes $(x_\sigma,C_\sigma)$, and accepts if and only if
$((x_\sigma,C_\sigma),w)\in R_G$. By the claim it accepts some certificate if and only if the instance is positive, and since
$(x_\sigma,C_\sigma)$ has polynomial size, the certificates of length at most $q_G(|(x_\sigma,C_\sigma)|)$ have polynomial length.

(2) Let $(\mathcal{P},\mathcal{D},\mathcal{S})$ be an instance with $\mathcal{P}=(n;r_1,\dots,r_k)$, and let $\mathcal{S}^+$ be
$\mathcal{S}$ with the relators $r_1,\dots,r_k$ added to the list of the equations. By {prf:ref}`thm-von-dyck`, a tuple $h\in H^n$ satisfies
$r_j(h)=1$ for all $j$ if and only if $x_i\mapsto h_i$ defines a homomorphism $\psi$, and then $h=h_\psi$ and $\psi(G(\mathcal{P}))$ is the
subgroup generated by $h_1,\dots,h_n$. So $(\mathcal{P},\mathcal{D},\mathcal{S})\mapsto(\mathcal{D},n,z_1,\dots,z_n,\mathcal{S}^+)$ is a
reduction of $\mathrm{EPI}_{\mathcal{W}}$ to $\mathrm{GEN}_{\mathcal{W}}$, and $\mathrm{EPI}_{\mathcal{W}}$ belongs to $\mathsf{NP}$ by (1)
and {prf:ref}`prop-polynomial-time-reduction-properties`(3). The map
$(\mathcal{P},\mathcal{D})\mapsto(\mathcal{P},\mathcal{D},\mathcal{S}_\emptyset)$, with the empty system $\mathcal{S}_\emptyset$, is a
reduction of $\mathrm{EPI}$ to $\mathrm{EPI}_{\mathcal{W}}$, so $\mathrm{EPI}_{\mathcal{W}}$ is NP-hard by
{prf:ref}`thm-epimorphism-np-complete` and {prf:ref}`prop-polynomial-time-reduction-properties`(4).
:::

A homomorphism whose image has finite index is a surjective homomorphism onto a subgroup of finite index, and such a subgroup is again the
group of explicit extension data. Word conditions can be transferred to it.

:::{prf:lemma} Word conditions in a subgroup of finite index
:label: lem-conditions-in-subgroups

Let $\mathcal{W}$ be a decision problem in $\mathsf{P}$ whose instances are pairs of a datum and a matrix with integral entries. There are a
decision problem $\mathcal{W}_\iota$ in $\mathsf{P}$ of the same kind and maps computable in polynomial time with the following properties.
Let $\mathcal{D}$ be explicit extension data of rank $r$ with the group $H=\mathbb{Z}^r\times_\beta Q$, and let $\mathcal{S}_H$ be the set
of the triples $(P,T,x)$ of {prf:ref}`prop-subgroups-of-bounded-index`, in which the subgroup $P$ is given as the list of its elements and
$x$ as the list of the vectors $x(p)$.

1. Whether a triple $(P,T,x)$ belongs to $\mathcal{S}_H$ is decided from $(\mathcal{D},P,T,x)$ in polynomial time, and then the index
   $[Q:P]\cdot\det T$ of $J(P,T,x)$ is computed in polynomial time.
1. To $(\mathcal{D},P,T,x)$ with $(P,T,x)\in\mathcal{S}_H$ the first map assigns explicit extension data $\mathcal{D}_J$ of rank $r$, with a
   table $P'$ of order $|P|$ and a bijection $\nu\colon P'\to P$ that is an isomorphism with $\nu(1)=1$, such that

   $$
     \iota\colon H(\mathcal{D}_J)\to H,\qquad\iota(v,q)=\bigl(Tv+x(\nu(q)),\,\nu(q)\bigr),
   $$

   is an injective homomorphism with the image $J(P,T,x)$.
1. Let $n\geq0$, let $p\in P^n$, and let $\mathcal{S}$ be a system of word conditions on $n$-tuples for $\mathcal{W}$. To
   $(\mathcal{D},P,T,x,p,\mathcal{S})$ the second map assigns a system $\mathcal{S}_J$ of word conditions on $n$-tuples for
   $\mathcal{W}_\iota$ such that for every finite presentation $\mathcal{P}$ with $n$ generators and every homomorphism $\psi'\colon
   G(\mathcal{P})\to H(\mathcal{D}_J)$ the following are equivalent: $\psi'$ satisfies $\mathcal{S}_J$; and $\nu(\pi(\psi'(x_i)))=p_i$ for
   $1\leq i\leq n$ and $\iota\circ\psi'$ satisfies $\mathcal{S}$.
:::

:::{prf:proof}
(1) The list $P$ is a subgroup if it contains $1$ and is closed under the products of the table, since $Q$ is finite. A square matrix $T$ is
in Hermite normal form if and only if it is upper triangular with positive diagonal entries and $0\leq T_{ij}<T_{ii}$ for $j>i$
({prf:ref}`def-hermite-normal-form`, whose pivot rows are then $1,\dots,r$), and then $\det T=T_{11}\cdots T_{rr}\neq0$. The remaining
conditions, $x(1)=0$, $x(p)\in R_T$, and the integrality of the matrices $T^{-1}\rho(p)T$ and of the vectors $T^{-1}\beta_x(p,t)$, are
tested by rational arithmetic, where $T^{-1}y$ is the solution of $Tz=y$ ({prf:ref}`prop-modular-polynomial-time`(5) and (7)). All of this
takes polynomial time, and so does the computation of $[Q:P]\cdot\det T$.

(2) Number the elements of $P$ in the order of the list, with $1$ moved to the front, let $\nu$ send the number $i$ to the $i$-th element,
and let $P'$ be the table that makes $\nu$ an isomorphism. Let $\mathcal{D}_J$ consist of $P'$, the matrices $T^{-1}\rho(\nu(q))T$, and the
vectors $T^{-1}\beta_x(\nu(q),\nu(q'))$, which are integral by the definition of $\mathcal{S}_H$. By
{prf:ref}`prop-subgroups-of-bounded-index`(2) these are extension data, and $\iota$ is an injective homomorphism with the image $J(P,T,x)$;
transporting by $\nu$ changes nothing. For $(a,q)\in J(P,T,x)$ we have $\iota^{-1}(a,q)=(T^{-1}(a-x(q)),\nu^{-1}(q))$.

(3) Let $\mathcal{W}_\iota$ be the set of the pairs $(\omega',R')$ with $R'\in M_{r+1,n}(\mathbb{Z})$ of the following two forms:
$\omega'=(2,\nu,p)$, and $\nu(R'_{r+1,j})=p_j$ for all $j$; or $\omega'=(1,\omega,u,T,x,\nu,p)$, $\nu(R'_{r+1,j})=p_j$ for all $j$, and
$(\omega,R)\in\mathcal{W}$, where the $j$-th column of $R$ consists of the residues modulo $u$ of the entries of $T\bar y_j+x(p_j)$, with
$\bar y_j$ the first $r$ entries of the $j$-th column of $R'$, followed by $p_j$. Pairs of other forms, for instance with $\omega'=(0)$, are
not in $\mathcal{W}_\iota$. This problem belongs to $\mathsf{P}$ and depends only on $\mathcal{W}$.

Let $\mathcal{S}=(V,V',\Omega,\mathcal{C})$. The system $\mathcal{S}_J$ consists of the following conditions. For every equation $wg^{-1}$
in $V$: the equation $w\,\iota^{-1}(g)^{-1}$ if $g\in J(P,T,x)$, and the residue condition $(1,(0))$, which no homomorphism satisfies, if
not. For every inequation $wg^{-1}$ in $V'$ with $g\in J(P,T,x)$: the inequation $w\,\iota^{-1}(g)^{-1}$; inequations with $g\notin
J(P,T,x)$ are dropped. The residue condition $(1,(2,\nu,p))$, and for every $(u,\omega)\in\Omega$ the residue condition
$(u,(1,\omega,u,T,x,\nu,p))$. For every $C\in\mathcal{C}$ the circuit $C_\iota$ in $rn$ variables that first computes the entries of the
vectors $Ty'_i+x(p_i)$ from the blocks $y'_i$ of its variables, by gates with the entries of $T$ and of $x(p_i)$ as constants, and then
applies $C$ to them; so $P_{C_\iota}(y'_1,\dots,y'_n)=P_C(Ty'_1+x(p_1),\dots,Ty'_n+x(p_n))$. An element $(a,q)$ of $H$ lies in $J(P,T,x)$ if
and only if $q\in P$ and $T^{-1}(a-x(q))$ is integral, which is tested as in (1); so $\mathcal{S}_J$ is computed in polynomial time
({prf:ref}`lem-polynomial-time-closure`).

Let $\psi'$ be a homomorphism, let $\psi=\iota\circ\psi'$, and let $\psi'(x_i)=(y'_i,q'_i)$, so that
$\psi(x_i)=(Ty'_i+x(\nu(q'_i)),\nu(q'_i))$. The condition $(1,(2,\nu,p))$ holds if and only if $\nu(q'_i)=p_i$ for all $i$; assume this. For
a word $w$ we have $\psi(w)=\iota(\psi'(w))\in J(P,T,x)$. Since $\iota$ is injective, $\psi(w)=g$ holds for $g\in J(P,T,x)$ if and only if
$\psi'(w)=\iota^{-1}(g)$, and it fails for $g\notin J(P,T,x)$. For $g\in J(P,T,x)$ the inequation is equivalent to
$\psi'(w)\neq\iota^{-1}(g)$. For $g\notin J(P,T,x)$ it holds automatically. Since
$T(y'+uz)+x=Ty'+x+uTz$, the residues modulo $u$ of $Ty'_j+x(p_j)$ are determined by those of $y'_j$, so $(\omega,R_u(\psi))\in\mathcal{W}$
if and only if $((1,\omega,u,T,x,\nu,p),R_u(\psi'))\in\mathcal{W}_\iota$. Finally $P_C(y(\psi))=P_{C_\iota}(y(\psi'))$. So $\psi'$ satisfies
$\mathcal{S}_J$ if and only if the projections are $p$ and $\psi$ satisfies $\mathcal{S}$.
:::

:::{prf:theorem} Images of bounded index
:label: thm-bounded-index-np

Let $\mathcal{W}$ be a decision problem in $\mathsf{P}$ whose instances are pairs of a datum and a matrix with integral entries. Let
$\mathrm{BI}_{\mathcal{W}}$ be the decision problem whose instances are the tuples $(\mathcal{P},\mathcal{D},B,\mathcal{S})$ of a finite
presentation, explicit extension data, an integer $B\geq1$, and a system $\mathcal{S}$ of word conditions for homomorphisms
$G(\mathcal{P})\to H(\mathcal{D})$ for $\mathcal{W}$, and whose positive instances are those for which there is a homomorphism $\psi\colon
G(\mathcal{P})\to H(\mathcal{D})$ that satisfies $\mathcal{S}$ and whose image has finite index at most $B$. Then
$\mathrm{BI}_{\mathcal{W}}$ is NP-complete, and it is NP-hard already on the instances with $B=1$ and the empty system.
:::

:::{prf:proof}
Let $(\mathcal{P},\mathcal{D},B,\mathcal{S})$ be an instance with $n$ generators. A certificate is a tuple $((P,T,x),p,w)$. The verifier
checks by {prf:ref}`lem-conditions-in-subgroups`(1) that $(P,T,x)\in\mathcal{S}_H$ and $[Q:P]\cdot\det T\leq B$, checks that $p\in P^n$,
computes $\mathcal{D}_J$ and $\mathcal{S}_J$ by {prf:ref}`lem-conditions-in-subgroups`(2) and (3), and accepts if and only if $w$ is
accepted by a verifier for $\mathrm{EPI}_{\mathcal{W}_\iota}$, which exists by {prf:ref}`thm-equations-generating-np`(2), as a certificate
for $(\mathcal{P},\mathcal{D}_J,\mathcal{S}_J)$. The diagonal entries of $T$ are positive integers with the product $\det T\leq B$, the
other entries of $T$ and the entries of the vectors $x(p)\in R_T$ are smaller than diagonal entries, so $(P,T,x)$ has size polynomial in
that of the instance, and so has $(\mathcal{P},\mathcal{D}_J,\mathcal{S}_J)$. So the certificates can be chosen of polynomial length, and
the verifier works in polynomial time.

If the verifier accepts, there is a surjective homomorphism $\psi'\colon G(\mathcal{P})\to H(\mathcal{D}_J)$ that satisfies $\mathcal{S}_J$;
then $\psi=\iota\circ\psi'$ satisfies $\mathcal{S}$ by {prf:ref}`lem-conditions-in-subgroups`(3), and its image $J(P,T,x)$ has the index
$[Q:P]\cdot\det T\leq B$. Conversely, let $\psi$ satisfy $\mathcal{S}$, with an image of index at most $B$. By
{prf:ref}`prop-subgroups-of-bounded-index`(1) the image is $J(P,T,x)$ for some $(P,T,x)\in\mathcal{S}_H$ with $[Q:P]\cdot\det T\leq B$. Let
$p_i=\pi(\psi(x_i))\in P$. Then $\psi'=\iota^{-1}\circ\psi$ is a surjective homomorphism onto $H(\mathcal{D}_J)$ with $\iota\circ\psi'=\psi$
and $\nu(\pi(\psi'(x_i)))=p_i$, so it satisfies $\mathcal{S}_J$, and some certificate is accepted. So $\mathrm{BI}_{\mathcal{W}}$ belongs to
$\mathsf{NP}$.

A homomorphism has an image of index at most $1$ if and only if it is surjective. So
$(\mathcal{P},\mathcal{D})\mapsto(\mathcal{P},\mathcal{D},1, \mathcal{S}_\emptyset)$ is a reduction of $\mathrm{EPI}$ to
$\mathrm{BI}_{\mathcal{W}}$, and {prf:ref}`thm-epimorphism-np-complete` and {prf:ref}`prop-polynomial-time-reduction-properties`(4) give the
hardness.
:::

The restriction to word conditions is essential for this proof: an equation in which an element outside $J(P,T,x)$ stands between the
variables is not an equation over $H(\mathcal{D}_J)$. For arbitrary mixed equations the existence of solutions that generate a subgroup of
bounded index is not even decidable (compare {prf:ref}`thm-bounded-index-undecidable`). The number $B$ is written in binary, and the
subgroups of index at most $B$ can be exponentially many, as the $B$ subgroups $k\mathbb{Z}$ of $\mathbb{Z}$ with $1\leq k\leq B$ show; the
certificate names one of them.

For explicit extension data $\mathcal{D}$ let $N(\mathcal{D})$ be the least admissible integer of {prf:ref}`lem-explicit-presentation`, and
let $\theta_{\mathcal{D}}\colon G(\mathcal{P}_{N(\mathcal{D})}(\mathcal{D}))\to H(\mathcal{D})$ be the isomorphism of that lemma. Conditions
on homomorphisms from $H(\mathcal{D})$ are conditions on their composites with $\theta_{\mathcal{D}}$.

:::{prf:theorem} Isomorphisms and embeddings of explicit groups
:label: thm-isomorphism-virtually-abelian-np

Let $\mathcal{W}$ be a decision problem in $\mathsf{P}$ whose instances are pairs of a datum and a matrix with integral entries. For
explicit extension data $\mathcal{D}_1$ and $\mathcal{D}_2$ let $H_i=H(\mathcal{D}_i)$, let $N(\mathcal{D}_i)$ be the least admissible
integer of {prf:ref}`lem-explicit-presentation`, and let $\theta_1=\theta_{\mathcal{D}_1}\colon
G(\mathcal{P}_{N(\mathcal{D}_1)}(\mathcal{D}_1))\to H_1$ be the isomorphism of that lemma.

1. The decision problem $\mathrm{ISO}$ whose instances are the pairs $(\mathcal{D}_1,\mathcal{D}_2)$ and whose positive instances are those
   with $H_1\cong H_2$ belongs to $\mathsf{NP}$.
1. The instances of the decision problem $\mathrm{ISO}_{\mathcal{W}}$ are the triples $(\mathcal{D}_1,\mathcal{D}_2,\mathcal{S})$ with a
   system $\mathcal{S}$ of conditions for homomorphisms $G(\mathcal{P}_{N(\mathcal{D}_1)}(\mathcal{D}_1))\to H_2$ for $\mathcal{W}$, and its
   positive instances are those for which there is an isomorphism $F\colon H_1\to H_2$ such that $F\circ\theta_1$ satisfies $\mathcal{S}$.
   Then $\mathrm{ISO}_{\mathcal{W}}$ is NP-complete, and it is NP-hard already on instances whose systems consist of word conditions without
   residue and polynomial conditions.
1. Let $\mathrm{EMB}_{\mathcal{W}}$ be the decision problem whose instances are the tuples $(\mathcal{D}_1,\mathcal{D}_2,B,\mathcal{S})$
   with an integer $B\geq1$ and a system $\mathcal{S}$ of word conditions as in (2), and whose positive instances are those for which there
   is an injective homomorphism $F\colon H_1\to H_2$ whose image has index at most $B$ such that $F\circ\theta_1$ satisfies $\mathcal{S}$.
   Then $\mathrm{EMB}_{\mathcal{W}}$ is NP-complete. It is NP-hard already on the instances with $B=1$, and on the instances with $B=3$ in
   which $H_1$ is a free abelian group $\mathbb{Z}^n$, given by data with the trivial table.
:::

:::{prf:proof}
Let $\theta_2=\theta_{\mathcal{D}_2}$. By {prf:ref}`lem-explicit-presentation`(2), $N(\mathcal{D}_i)\leq|\langle\mathcal{D}_i\rangle|$, and
the presentations $\mathcal{P}_{N(\mathcal{D}_i)}(\mathcal{D}_i)$ are computed in polynomial time. The groups $H_i$ are finitely generated
and virtually abelian ({prf:ref}`prop-groups-of-extension-data`(1)).

(2) We show that $(\mathcal{D}_1,\mathcal{D}_2,\mathcal{S})$ is positive if and only if (a) there is a surjective homomorphism $\psi\colon
G(\mathcal{P}_{N(\mathcal{D}_1)}(\mathcal{D}_1))\to H_2$ that satisfies $\mathcal{S}$, and (b) there is a surjective homomorphism
$G(\mathcal{P}_{N(\mathcal{D}_2)}(\mathcal{D}_2))\to H_1$. If $F$ is an isomorphism such that $F\circ\theta_1$ satisfies $\mathcal{S}$, then
$\psi=F\circ\theta_1$ and $F^{-1}\circ\theta_2$ are such homomorphisms. Conversely, given (a) and (b), the maps
$\psi\circ\theta_1^{-1}\colon H_1\to H_2$ and the composite of the homomorphism of (b) with $\theta_2^{-1}$ are surjective homomorphisms in
both directions, so both are isomorphisms by {prf:ref}`cor-virtually-abelian-permanence`(2), and $F=\psi\circ\theta_1^{-1}$ is an
isomorphism with $F\circ\theta_1=\psi$. Condition (a) is an instance of $\mathrm{EPI}_{\mathcal{W}}$ and (b) one of $\mathrm{EPI}$, both
computed in polynomial time, and both problems belong to $\mathsf{NP}$ ({prf:ref}`thm-equations-generating-np`(2) and
{prf:ref}`thm-epimorphism-np-complete`). A certificate is a pair of certificates for the two instances, so $\mathrm{ISO}_{\mathcal{W}}$
belongs to $\mathsf{NP}$.

For the hardness let $\Gamma\in\mathcal{G}$ have the vertices $1,\dots,n$. Let $C_3=\{1,2,3\}$ be the table of the cyclic group of order $3$
in which $2$ is a generator, and let $\mathcal{D}_\Gamma$ be the data of rank $n$ with this table, $\rho(q)$ the identity, and $\beta=0$;
its group $H=\mathbb{Z}^n\times C_3$ is abelian, with $(a,q)(b,q')=(a+b,qq')$, and $N(\mathcal{D}_\Gamma)=1$. Let $\mathcal{S}_\Gamma$
consist of the equations $\psi(a_{i,0}a_{i,1})=(3e_i,1)$ for $1\leq i\leq n$ and $\psi(t_2)=(0,2)$, and of the inequations
$\psi(a_{i,0}a_{j,0}^{-1})\neq(e_i-e_j,1)$ for the edges $ij$ of $\Gamma$ with $i<j$; these are word conditions, computed in polynomial
time. Let $F$ be an isomorphism $H\to H$ such that $F\circ\theta$ satisfies $\mathcal{S}_\Gamma$, and write $F(e_i,1)=(y_i,c_i)$. Since
$\theta(a_{i,0}a_{i,1})=(3e_i,1)$, we get $(3y_i,c_i^3)=(3y_i,1)=(3e_i,1)$, so $y_i=e_i$; and $F(0,q)=(0,q)$ for all $q$, since
$F(0,2)=(0,2)$ and $2$ generates $C_3$. So $F(a,q)=(a,q\prod_ic_i^{a_i})$, and the inequation for the edge $ij$ says $c_ic_j^{-1}\neq1$.
Conversely, for every $c\in C_3^n$ the map $F_c(a,q)=(a,q\prod_ic_i^{a_i})$ is an endomorphism of the abelian group $H$ with the inverse
$F_{c'}$, $c'_i=c_i^{-1}$, and $F_c\circ\theta$ satisfies the equations. Hence $(\mathcal{D}_\Gamma,\mathcal{D}_\Gamma, \mathcal{S}_\Gamma)$
is positive if and only if $\Gamma$ has a colouring with the three colours of $C_3$, and $\Gamma\mapsto(\mathcal{D}_\Gamma,
\mathcal{D}_\Gamma,\mathcal{S}_\Gamma)$ is a reduction of the $3$-colouring problem to $\mathrm{ISO}_{\mathcal{W}}$. By
{prf:ref}`thm-three-colouring-complete` and {prf:ref}`prop-polynomial-time-reduction-properties`(4), $\mathrm{ISO}_{\mathcal{W}}$ is
NP-hard.

(1) The map $(\mathcal{D}_1,\mathcal{D}_2)\mapsto(\mathcal{D}_1,\mathcal{D}_2,\mathcal{S}_\emptyset)$ is a reduction of $\mathrm{ISO}$ to
$\mathrm{ISO}_{\mathcal{W}}$, so (1) follows from (2) and {prf:ref}`prop-polynomial-time-reduction-properties`(3).

(3) Let $n_1$ be the number of generators of $\mathcal{P}_{N(\mathcal{D}_1)}(\mathcal{D}_1)$. We show that
$(\mathcal{D}_1,\mathcal{D}_2,B,\mathcal{S})$ is positive if and only if there are a triple $(P,T,x)\in\mathcal{S}_{H_2}$ with
$[Q_2:P]\cdot\det T\leq B$ and $p\in P^{n_1}$ such that $(\mathcal{D}_1,\mathcal{D}_J,\mathcal{S}_J)$, formed by
{prf:ref}`lem-conditions-in-subgroups`(2) and (3) for $\mathcal{D}_2$, is a positive instance of $\mathrm{ISO}_{\mathcal{W}_\iota}$. If $F$
is injective with image $J$ of index at most $B$ and $F\circ\theta_1$ satisfies $\mathcal{S}$, then $J=J(P,T,x)$ for a triple with
$[Q_2:P]\cdot\det T\leq B$ ({prf:ref}`prop-subgroups-of-bounded-index`(1)), $F'=\iota^{-1}\circ F$ is an isomorphism $H_1\to
H(\mathcal{D}_J)$, and $F'\circ\theta_1$ satisfies $\mathcal{S}_J$ for $p_i=\pi(F(\theta_1(x_i)))$ by
{prf:ref}`lem-conditions-in-subgroups`(3). Conversely, if $F'$ is such an isomorphism, then $F=\iota\circ F'$ is injective, its image
$J(P,T,x)$ has index at most $B$, and $F\circ\theta_1$ satisfies $\mathcal{S}$. As in the proof of {prf:ref}`thm-bounded-index-np`, the
triple and $p$ have polynomial size, so a certificate consists of them and a certificate for the instance of
$\mathrm{ISO}_{\mathcal{W}_\iota}$, and $\mathrm{EMB}_{\mathcal{W}}$ belongs to $\mathsf{NP}$ by (2).

An injective homomorphism whose image has index $1$ is an isomorphism, so $(\mathcal{D}_\Gamma,\mathcal{D}_\Gamma,1,\mathcal{S}_\Gamma)$ is
positive if and only if $\Gamma$ is $3$-colourable. For the second hardness claim let $\mathcal{D}'_n$ be the data of rank $n$ with the
trivial table $\{1\}$, $\rho(1)$ the identity, and $\beta=0$, so that $H(\mathcal{D}'_n)=\mathbb{Z}^n$ and $N(\mathcal{D}'_n)=1$, and let
$\mathcal{S}'_\Gamma$ consist of the equations $\psi(a_{i,0}a_{i,1})=(3e_i,1)$ and of the inequations of $\mathcal{S}_\Gamma$. A
homomorphism $F\colon\mathbb{Z}^n\to H$ with $F(3e_i)=(3e_i,1)$ for all $i$ has $F(e_i)=(e_i,c_i)$ with $c_i\in C_3$, by the same
computation, so $F(a)=(a,\prod_ic_i^{a_i})$; every $c\in C_3^n$ gives such a homomorphism; it is injective; and its image is the kernel of
the surjective homomorphism $H\to C_3$, $(a,q)\mapsto q\prod_ic_i^{-a_i}$, so it has the index $3$. The inequations hold if and only if $c$
is a colouring. So $\Gamma\mapsto(\mathcal{D}'_n,\mathcal{D}_\Gamma,3,\mathcal{S}'_\Gamma)$ is a reduction of the $3$-colouring problem to
$\mathrm{EMB}_{\mathcal{W}}$.
:::

(sec-ranks-and-indices-of-images)=
## Hirsch ranks and indices of images

:::{prf:proposition} Images of large Hirsch rank
:label: prop-image-rank-np

Let $\mathcal{W}$ be a decision problem in $\mathsf{P}$ whose instances are pairs of a datum and a matrix with integral entries. Let
$\mathrm{RANK}_{\mathcal{W}}$ be the decision problem whose instances are the tuples $(\mathcal{P},\mathcal{D},j,\mathcal{S})$ of a finite
presentation, explicit extension data with the group $H$, an integer $j\geq0$, and a system $\mathcal{S}$ of conditions for homomorphisms
$G=G(\mathcal{P})\to H$ for $\mathcal{W}$, and whose positive instances are those for which some homomorphism $\psi\colon G\to H$ satisfies
$\mathcal{S}$ and $h(\psi(G))\geq j$.

1. There is a polynomial $q$ with the following property. Let $(\mathcal{P},\mathcal{D},j,\mathcal{S})$ be an instance of size $s$, and let
   $\psi\colon G\to H$ satisfy $\mathcal{S}$ with $h(\psi(G))\geq j$. Then there is a homomorphism $\psi'\colon G\to H$ that satisfies
   $\mathcal{S}$, with $\pi\circ\psi'=\pi\circ\psi$ and $h(\psi'(G))\geq j$, such that the entries of $y(\psi')$ have absolute value at most
   $2^{q(s)}$, and such that $[H:\psi'(G)]\leq2^{q(s)}$ if $j$ is the rank $r$ of $\mathcal{D}$.
1. The problem $\mathrm{RANK}_{\mathcal{W}}$ belongs to $\mathsf{NP}$.
1. Let $\varrho_{\mathcal{W}}$ be the function on the triples $(\mathcal{P},\mathcal{D},\mathcal{S})$ of a finite presentation, explicit
   extension data, and a system of conditions for $\mathcal{W}$ whose value is $1+\max h(\psi(G))$, the maximum over the homomorphisms
   $\psi$ that satisfy $\mathcal{S}$, if there is such a homomorphism, and $0$ otherwise. Then $\varrho_{\mathcal{W}}$ belongs to
   $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$.
:::

:::{prf:proof}
Let $\mathcal{P}=(n;r_1,\dots,r_k)$, $H=\mathbb{Z}^r\times_\beta Q$, $A=\mathbb{Z}^r$, and $\mathcal{S}=(V,V',\Omega,\mathcal{C})$ with
$\Omega=((u_1,\omega_1),\dots,(u_c,\omega_c))$, and put $u=u_1\cdots u_c$, with $u=1$ if $c=0$. For $\sigma\in Q^n$ and
$y\in\mathbb{Z}^{rn}$ with the blocks $y_1,\dots,y_n$ let $h(y)=((y_1,\sigma_1),\dots,(y_n,\sigma_n))$. Let $L$, $\Lambda$, and the elements
$(\xi_v,q_v)$ be those of {prf:ref}`lem-explicit-computations`(5) for $\sigma$, and let $g_{p,i}\in L$, for $p$ in the subgroup $P$
generated by $\sigma_1,\dots,\sigma_n$ and $1\leq i\leq n$, be the vectors that {prf:ref}`lem-explicit-computations`(4) computes for the
data of $L\times_\beta Q$ and the elements $(\varepsilon_i,\sigma_i)$. Let $\Gamma(y)\in M_{r,|P|n}(\mathbb{Z})$ be the matrix with the
columns $(g_{p,i})_A+\Lambda(g_{p,i})y$.

If $x_i\mapsto h(y)_i$ defines a homomorphism $\psi_y$, then its image is generated by the entries of $h(y)$ ({prf:ref}`thm-von-dyck`), so
by {prf:ref}`lem-formal-coordinates-of-words`(2) and (3), applied to the words $z_1,\dots,z_n$, and {prf:ref}`lem-explicit-computations`(5),
the group $\psi_y(G)\cap A$ is generated by the columns of $\Gamma(y)$; by {prf:ref}`prop-hirsch-rank`(1),
$h(\psi_y(G))=\operatorname{rank}\Gamma(y)$.

(1) Let $\sigma$ consist of the second components of $h_\psi$, and let $y_0=y(\psi)$, so that $h_\psi=h(y_0)$. For $v\in V$ and for the
relators $v=r_j$ we have $v(h(y_0))=1$, so $q_v=1$ and $(\xi_v)_A+\Lambda(\xi_v)y_0=0$. Let $Ey=e$ be the system of the equations
$\Lambda(\xi_v)y=-(\xi_v)_A$ for these $v$, together with the equation $0=0$, so that it has at least one row. Every solution $y$ gives a
tuple $h(y)$ at which the relators and the words in $V$ have the value $1$, since $q_v$ depends only on $\sigma$; so $\psi_y$ is a
homomorphism ({prf:ref}`thm-von-dyck`) that satisfies the equations of $\mathcal{S}$. Let $\bar y$ be the vector of the residues modulo $u$
of the entries of $y_0$. {prf:ref}`prop-modular-polynomial-time`(8), applied to $(uE,e-E\bar y)$, gives a solution $w^*$, which exists
because $(y_0-\bar y)/u$ is one, and a matrix $W_0$ whose $d$ columns form a basis of $\{w:Ew=0\}$. Put $y_1=\bar y+uw^*$. Then

$$
\{y_1+uW_0z:z\in\mathbb{Z}^d\}=\{y\in\mathbb{Z}^{rn}:Ey=e\text{ and }y\equiv y_0\pmod u\},
$$

since the difference of two vectors of the right side lies in $u\mathbb{Z}^{rn}$ and is a solution of $Ew=0$. For $y$ in this set, $\psi_y$
satisfies the residue conditions, because $R_{u_l}(\psi_y)=R_{u_l}(\psi)$ when $u_l$ divides $u$ and the second components are the same. Let
$y_0=y_1+uW_0z_0$.

Since $\operatorname{rank}\Gamma(y_0)\geq j$, {prf:ref}`prop-rank-and-minors` gives $j$ rows and $j$ columns of $\Gamma(y_0)$ whose minor is
not $0$; let $\mu(y)$ be the same minor of $\Gamma(y)$, a polynomial of degree at most $j$ in $y$, with $\mu=1$ if $j=0$. Let $V'_1$ be the
set of the $v'\in V'$ with $q_{v'}=1$, and let

$$
\Pi(y)=\mu(y)\prod_{v'\in V'_1}\bigl\|(\xi_{v'})_A+\Lambda(\xi_{v'})y\bigr\|^2\prod_{C\in\mathcal{C}}P_C(y),
$$

where $\|x\|^2$ is the sum of the squares of the entries of $x$. Then $\Pi(y_0)\neq0$, because $\psi$ satisfies the inequations and the
polynomial conditions. The polynomial $z\mapsto\Pi(y_1+uW_0z)$ is not $0$, since it does not vanish at $z_0$, and its degree is at most
$D=j+2|V'_1|+\sum_{C\in\mathcal{C}}2^{s_C-1}$, where $s_C$ is the length of $C$ ({prf:ref}`lem-circuit-degree-height`(1)). By
{prf:ref}`prop-circuit-nonvanishing`(1) it does not vanish at some $z'\in\{0,\dots,D\}^d$. Let $y'=y_1+uW_0z'$ and $\psi'=\psi_{y'}$. Then
$\psi'$ satisfies the equations and the residue conditions, by the choice of $y'$, the inequations, since $v'(h(y'))\neq1$ if $q_{v'}\neq1$
and otherwise the factor of $v'$ in $\Pi$ is not $0$, and the polynomial conditions; $h(\psi'(G))\geq j$ because $\mu(y')\neq0$; and
$\pi\circ\psi'=\pi\circ\psi$.

The vectors $y_1$ and $W_0$ are computed in polynomial time from data that are computed in polynomial time from the instance, $\sigma$, and
$\bar y$, whose entries are smaller than $u\leq2^s$; so their entries have at most $q_0(s)$ binary digits for a polynomial $q_0$. We have
$r\leq s$ and $n\leq s$, hence $d\leq rn\leq s^2$, and $j\leq r\leq s$, hence $D\leq3s2^s$, so the entries of $y'$ have absolute value at
most $2^{q(s)}$ for a suitable polynomial $q$. If $j=r$, then $\psi'(G)$ has finite index, and $[H:\psi'(G)]=[Q:P]\cdot[A:\psi'(G)\cap A]$
by {prf:ref}`lem-explicit-computations`(4). The index $[A:\psi'(G)\cap A]$ divides every $r$-minor of $\Gamma(y')$ and is at most $(\sqrt
r\,c')^r$, where $c'$ bounds the entries of $\Gamma(y')$ ({prf:ref}`prop-integral-linear-systems`(3) and (5)); the entries of the vectors
$g_{p,i}$ and of the matrices $\Lambda(g_{p,i})$ have polynomially many digits, so after enlarging $q$ also $[H:\psi'(G)]\leq2^{q(s)}$.

(2) A certificate for $(\mathcal{P},\mathcal{D},j,\mathcal{S})$ consists of $\sigma\in Q^n$, of $y\in\mathbb{Z}^{rn}$, and for every
$C\in\mathcal{C}$ of a prime number $p_C$ with a Pratt certificate. The verifier forms $h=h(y)$, checks that the relators and the words in
$V$ have the value $1$ at $h$ and the words in $V'$ do not ({prf:ref}`lem-explicit-computations`(2)), that
$(\omega_l,R_{u_l}(h))\in\mathcal{W}$ for all $l$, that every $p_C$ is certified ({prf:ref}`prop-primality-certificates`(3)), divides no
denominator of a constant of $C$, and that the value of $C$ modulo $p_C$ at $y$ is not $0$ ({prf:ref}`prop-circuit-nonvanishing`(3)), and
that the Hirsch rank of the subgroup of $H$ generated by $h_1,\dots,h_n$, computed by {prf:ref}`lem-explicit-computations`(4), is at least
$j$. If it accepts, then $\psi_y$ is a homomorphism that satisfies $\mathcal{S}$, since a nonzero value modulo $p_C$ implies $P_C(y)\neq0$
({prf:ref}`lem-circuit-degree-height`(4)), and $h(\psi_y(G))\geq j$. Conversely, for a positive instance (1) gives $\psi'$ with
$|y(\psi')_i|\leq2^{q(s)}$. For every $C$, with the length $s_C\leq s$, the constants of $C$ have numerators and denominators of absolute
value at most $2^s$, so $H_C=s^2+q(s)$ satisfies the hypotheses of {prf:ref}`prop-circuit-nonvanishing`(2) for $z=y(\psi')$, by the last
remark of {prf:ref}`lem-circuit-degree-height`. With $N_0=1$, $h_0=1$, and $L=0$ that proposition gives a prime
$p_C\leq(H_C(2^{s_C}+1)+2)^2$, which has $O(s+\log_2H_C)$ digits, and {prf:ref}`prop-primality-certificates`(2) gives a Pratt certificate of
polynomial length. So the certificates have polynomial length, and the verifier works in polynomial time.

(3) Let $O$ be the set of the words $\langle x\rangle$ with $x\in\mathrm{RANK}_{\mathcal{W}}$, which belongs to $\mathsf{NP}$ by (2). On the
input $(\mathcal{P},\mathcal{D},\mathcal{S})$ of length $N$ the machine asks whether
$(\mathcal{P},\mathcal{D},0,\mathcal{S})\in\mathrm{RANK}_{\mathcal{W}}$; if not, it returns $0$. Otherwise the largest rank $j^*$ lies in
$[a,b]$ with $a=0$ and $b=r$, by {prf:ref}`prop-hirsch-rank`(1). While $a<b$ it asks about $(\mathcal{P},\mathcal{D},c,\mathcal{S})$ with
$c=\lceil(a+b)/2\rceil$, and puts $a=c$ if the answer is positive and $b=c-1$ otherwise. The number $b-a+1$ goes over to at most
$\lceil(b-a+1)/2\rceil$, so after at most $\lceil\log_2(r+1)\rceil$ steps $a=b=j^*$, and the machine returns $1+a$. It uses at most
$2+\log_2(r+1)\leq3\log_2(N+2)$ queries, since $r\leq N$, and polynomial time.
:::

:::{prf:theorem} The least index with an oracle for NP
:label: thm-least-index-oracle

Let $\mathcal{W}$ be a decision problem in $\mathsf{P}$ whose instances are pairs of a datum and a matrix with integral entries.

1. Let $\lambda_{\mathcal{W}}$ be the function on the triples $(\mathcal{P},\mathcal{D},\mathcal{S})$ of a finite presentation, explicit
   extension data, and a system of word conditions for homomorphisms $G(\mathcal{P})\to H(\mathcal{D})$ for $\mathcal{W}$ whose value is the
   least index of the image of a homomorphism that satisfies $\mathcal{S}$, among those whose image has finite index, and $0$ if there is
   none. Then $\lambda_{\mathcal{W}}$ belongs to $\mathsf{FP}^{\mathsf{NP}}$.
1. With the notation of {prf:ref}`thm-isomorphism-virtually-abelian-np`, let $\mathrm{EMB}^\infty_{\mathcal{W}}$ be the decision problem
   whose instances are the triples $(\mathcal{D}_1,\mathcal{D}_2,\mathcal{S})$ with a system $\mathcal{S}$ of conditions for homomorphisms
   $G(\mathcal{P}_{N(\mathcal{D}_1)}(\mathcal{D}_1))\to H_2$ for $\mathcal{W}$, and whose positive instances are those for which there is an
   injective homomorphism $F\colon H_1\to H_2$ such that $F\circ\theta_1$ satisfies $\mathcal{S}$. Then $\mathrm{EMB}^\infty_{\mathcal{W}}$
   is NP-complete.
1. Let $\mu_{\mathcal{W}}$ be the function on the triples $(\mathcal{D}_1,\mathcal{D}_2,\mathcal{S})$ of (2) in which $\mathcal{S}$ consists
   of word conditions whose value is the least index of $F(H_1)$, over the injective homomorphisms $F$ such that $F\circ\theta_1$ satisfies
   $\mathcal{S}$ and $F(H_1)$ has finite index, and $0$ if there is none. Then $\mu_{\mathcal{W}}$ belongs to $\mathsf{FP}^{\mathsf{NP}}$.
:::

:::{prf:proof}
Two oracles $O_1$ and $O_2$ in $\mathsf{NP}$ are combined into one, as in the conventions, by tagging the queries; the combined set belongs
to $\mathsf{NP}$.

(1) Let $r$ be the rank of $\mathcal{D}$, and let $s$ be the size of $(\mathcal{P},\mathcal{D},r,\mathcal{S})$, which exceeds that of
$(\mathcal{P},\mathcal{D},\mathcal{S})$ by $O(\log(r+2))$. An image has finite index if and only if its Hirsch rank is $r$
({prf:ref}`prop-hirsch-rank`(2) and (1)). The machine first asks whether
$(\mathcal{P},\mathcal{D},r,\mathcal{S})\in\mathrm{RANK}_{\mathcal{W}}$; if not, it returns $0$. Otherwise the least index $\lambda$
satisfies $1\leq\lambda\leq B_0=2^{q(s)}$ by {prf:ref}`prop-image-rank-np`(1). With $a=1$ and $b=B_0$ the machine asks, while $a<b$, whether
$(\mathcal{P},\mathcal{D},c,\mathcal{S})\in\mathrm{BI}_{\mathcal{W}}$ for $c=\lfloor(a+b)/2\rfloor$, and puts $b=c$ if the answer is
positive and $a=c+1$ otherwise. The interval keeps containing $\lambda$, and after at most $q(s)+1$ steps $a=b=\lambda$. The queries have
polynomial size, and $\mathrm{RANK}_{\mathcal{W}}$ and $\mathrm{BI}_{\mathcal{W}}$ belong to $\mathsf{NP}$ ({prf:ref}`prop-image-rank-np`(2)
and {prf:ref}`thm-bounded-index-np`). So $\lambda_{\mathcal{W}}$ belongs to $\mathsf{FP}^{\mathsf{NP}}$.

(2) Let $G=G(\mathcal{P}_{N(\mathcal{D}_1)}(\mathcal{D}_1))$ with $n_1$ generators, let $r_1$ be the rank of $\mathcal{D}_1$, and let
$\psi\colon G\to H_2$ be a homomorphism with the projections $\sigma_i=\pi(\psi(x_i))$. Let $\varphi=\pi\circ\psi$, $P=\varphi(G)$,
$K=\ker\varphi$, and let $(f,b)$ be the pair of {prf:ref}`lem-homomorphisms-with-given-projection`(1). Since $\theta_1$ is an isomorphism,
$\psi=F\circ\theta_1$ with $F$ injective if and only if $\psi$ is injective. We claim that $\psi$ is injective if and only if $K$ is abelian
and torsion-free and $h(\psi(G))\geq r_1$. By {prf:ref}`lem-homomorphisms-with-given-projection`(3), $\psi$ is injective if and only if $K$
is abelian and torsion-free and $f$ is injective. If $K$ is abelian and torsion-free, then $M\cong K$, and
$\operatorname{rank}M=h(K)=h(G)=r_1$ by {prf:ref}`prop-hirsch-rank`(1) and (2) and {prf:ref}`prop-groups-of-extension-data`(1), because $K$
has finite index in $G\cong H_1$. The kernel of $f$ is saturated ({prf:ref}`lem-saturated-sublattices`(5)), so
$\operatorname{rank}M=\operatorname{rank}\ker f+\operatorname{rank}f(M)$ ({prf:ref}`lem-saturated-sublattices`(2)), and $f$ is injective if
and only if $\operatorname{rank}f(M)\geq r_1$. Finally $h(\psi(G))=\operatorname{rank}f(M)$ by
{prf:ref}`lem-homomorphisms-with-given-projection`(2).

Whether $K$ is abelian and torsion-free depends only on $\sigma$, and it is decided in polynomial time: $K$ is generated by the elements
$k_{p,i}$ of {prf:ref}`lem-kernel-lattice-polynomial`(1), it is abelian if and only if the commutators of the words
$s(p)x_is(p\sigma_i)^{-1}$ have the value $1$ under $\theta_1$, which is tested in $H_1$ by {prf:ref}`lem-explicit-computations`(2), and
then $K=K_{\mathrm{ab}}$ is torsion-free if and only if the test of {prf:ref}`lem-kernel-lattice-polynomial`(3) is positive. Let
$\mathcal{W}^\pi$ be the set of the pairs $((1,\omega),R)$ with $(\omega,R)\in\mathcal{W}$ and of the pairs $((2,\sigma),R)$ in which the
last row of $R$ is $\sigma$; it belongs to $\mathsf{P}$. Let $\mathcal{S}^\sigma$ be $\mathcal{S}$ with every residue condition $(u,\omega)$
replaced by $(u,(1,\omega))$ and with the residue condition $(1,(2,\sigma))$ added. A certificate is a pair $(\sigma,w)$; the verifier
checks that $x_i\mapsto\sigma_i$ defines a homomorphism $G\to Q_2$ and that $K$ is abelian and torsion-free, and runs the verifier of
{prf:ref}`prop-image-rank-np`(2) on $(\mathcal{P}_{N(\mathcal{D}_1)}(\mathcal{D}_1),\mathcal{D}_2,r_1,\mathcal{S}^\sigma)$ and $w$. By the
claim it accepts some certificate if and only if the instance is positive. So $\mathrm{EMB}^\infty_{\mathcal{W}}$ belongs to $\mathsf{NP}$.
The reduction $\Gamma\mapsto(\mathcal{D}'_n,\mathcal{D}_\Gamma, \mathcal{S}'_\Gamma)$ of the proof of
{prf:ref}`thm-isomorphism-virtually-abelian-np`(3) shows that it is NP-hard, since all the homomorphisms considered there are injective.

(3) If $r_1\neq r_2$, the machine returns $0$: an injective $F$ has $h(F(H_1))=r_1$ by {prf:ref}`prop-hirsch-rank`(6), so $F(H_1)$ does not
have finite index by {prf:ref}`prop-hirsch-rank`(2). Let $r_1=r_2$. The machine asks whether $(\mathcal{D}_1,\mathcal{D}_2,\mathcal{S})\in
\mathrm{EMB}^\infty_{\mathcal{W}}$; if not, it returns $0$. Otherwise there is an injective $F$, and its image has finite index
({prf:ref}`prop-hirsch-rank`(6) and (2)). Let $\psi=F\circ\theta_1$. {prf:ref}`prop-image-rank-np`(1), applied with $j=r_2$, gives $\psi'$
with the same projections, hence with the same group $K$, and with $h(\psi'(G))\geq r_1$; so $\psi'$ is injective by the claim in (2), and
$[H_2:\psi'(G)]\leq2^{q(s')}$, where $s'$ is the size of the instance
$(\mathcal{P}_{N(\mathcal{D}_1)}(\mathcal{D}_1),\mathcal{D}_2,r_2,\mathcal{S})$, which is polynomial in that of
$(\mathcal{D}_1,\mathcal{D}_2,\mathcal{S})$. The binary search of (1), with the queries $(\mathcal{D}_1,\mathcal{D}_2,c,\mathcal{S})\in
\mathrm{EMB}_{\mathcal{W}}$, which belongs to $\mathsf{NP}$ by {prf:ref}`thm-isomorphism-virtually-abelian-np`(3), finds the least index.
:::

The lower bounds for optimisation use the clique number. Its threshold problem is NP-complete.

:::{prf:lemma} Cliques of a given size
:label: lem-clique-threshold

The decision problem on the pairs $(\Gamma,j)$ of a graph $\Gamma\in\mathcal{G}$ and an integer $j\geq0$ whose positive instances are those
with $\omega(\Gamma)\geq j$ is NP-complete.
:::

:::{prf:proof}
A certificate for $(\Gamma,j)$ is a list of $j$ different vertices, any two of which are adjacent; if $j$ exceeds the number of vertices, no
certificate exists and the instance is negative, and for $j=0$ the empty list is a certificate. So the problem belongs to $\mathsf{NP}$.

For the hardness we reduce $\mathrm{SAT}$ to it. Let $x\in\Sigma^*$. If $x$ is not the word $\langle(n,\pi(\varphi))\rangle$ of a formula
$\varphi$ in conjunctive normal form, let $f(x)$ be the graph with the single vertex $1$ and $j=2$, a negative instance. Otherwise let
$\gamma_1,\dots,\gamma_c$ be the clauses of $\varphi$, and let the vertices of $\Gamma_\varphi$ be the pairs $(l,\lambda)$ of a clause
$\gamma_l$ and an occurrence $\lambda$ of a literal in it, numbered $1,2,\dots$ in the order of the formula. Two vertices $(l,\lambda)$ and
$(l',\lambda')$ are adjacent if $l\neq l'$ and the literals of $\lambda$ and $\lambda'$ are not $x_i$ and $\neg x_i$ for some $i$. Let
$f(x)=(\Gamma_\varphi,c)$, which is computed in polynomial time. If $a$ is a satisfying assignment, choose in every clause an occurrence of
a literal with the value $1$; these $c$ vertices lie in different clauses and no two of their literals are $x_i$ and $\neg x_i$, so they
form a clique. Conversely, a clique with $c$ elements contains at most one vertex of every clause, since vertices of the same clause are not
adjacent, so exactly one; no two of its literals are complementary, so the assignment with $a_i=1$ if $x_i$ is one of them and $a_i=0$
otherwise makes all of these literals true and satisfies $\varphi$. So $f$ is a reduction of $\mathrm{SAT}$ to the problem, and
{prf:ref}`thm-cook-levin` and {prf:ref}`prop-polynomial-time-reduction-properties`(4) give the hardness.
:::

:::{prf:theorem} Completeness of the largest rank and of the least index
:label: thm-rank-index-complete

The functions below take values in $\mathbb{N}$, with the encoding of {prf:ref}`def-data-encoding`.

1. The function $\varrho_0$ on the pairs $(\mathcal{P},\mathcal{D})$ of a finite presentation and explicit extension data whose value is the
   largest Hirsch rank $h(\psi(G(\mathcal{P})))$ of a homomorphism $\psi\colon G(\mathcal{P})\to H(\mathcal{D})$ is complete for
   $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$ under metric reductions. The decision problem of the triples $(\mathcal{P},\mathcal{D},j)$ with
   $\varrho_0(\mathcal{P},\mathcal{D})\geq j$ is NP-complete.
1. There is a decision problem $\mathcal{W}_{\mathrm{msa}}$ in $\mathsf{P}$, whose instances are pairs of a datum and a matrix with integral
   entries, such that the functions $\lambda_{\mathcal{W}_{\mathrm{msa}}}$ and $\mu_{\mathcal{W}_{\mathrm{msa}}}$ of
   {prf:ref}`thm-least-index-oracle` are complete for $\mathsf{FP}^{\mathsf{NP}}$ under metric reductions. Hardness holds already on the
   instances in which the source and the target are infinite cyclic and the system consists of one residue condition.
:::

:::{prf:proof}
(1) There is always the trivial homomorphism, so for any $\mathcal{W}$

$$
\varrho_0(\mathcal{P},\mathcal{D})=\varrho_{\mathcal{W}}(\mathcal{P},\mathcal{D},\mathcal{S}_\emptyset)-1,
$$

and the machine of {prf:ref}`prop-image-rank-np`(3), run on $(\mathcal{P},\mathcal{D},\mathcal{S}_\emptyset)$, whose length exceeds that of
$(\mathcal{P},\mathcal{D})$ by a constant, computes $\varrho_0$ with $O(\log n)$ queries. The decision problem belongs to $\mathsf{NP}$ by
{prf:ref}`prop-image-rank-np`(2).

For the hardness let $\Gamma\in\mathcal{G}$ have the vertices $1,\dots,s$. If $s=0$, let $k(\Gamma)$ be the pair of the presentation $(0;)$
and the data of rank $0$ with the trivial table; then $\varrho_0(k(\Gamma))=0=\omega(\Gamma)$. Let $s\geq1$. Let $\mathcal{P}_\Gamma$ have
the generators $t_0,t_1,\dots,t_s$ and the relators $t_i^2$ for $0\leq i\leq s$ and $t_it_jt_i^{-1}t_j^{-1}$ for $1\leq i<j\leq s$ such that
$ij$ is not an edge. Let $\mathcal{D}_s$ have the table $C_2=\{1,2\}$, the rank $s$, $\rho(2)$ the negative of the identity matrix, and
$\beta=0$, so that $H(\mathcal{D}_s)$ is the group $\mathbb{Z}^s\rtimes C_2$ of {prf:ref}`ex-semidirect-dihedral`, with $t=2$. Let
$k(\Gamma)=(\mathcal{P}_\Gamma,\mathcal{D}_s)$. We show $\varrho_0(k(\Gamma))=\omega(\Gamma)$.

Let $C$ be a clique with $\omega(\Gamma)$ elements, and let $\psi(t_0)=(0,t)$, $\psi(t_i)=(e_i,t)$ for $i\in C$, and $\psi(t_i)=(0,1)$ for
the other $i\geq1$. These elements have order at most $2$ ({prf:ref}`ex-semidirect-dihedral`(1)), and if $ij$ is not an edge, one of $i$ and
$j$ is not in $C$, so $\psi(t_i)$ and $\psi(t_j)$ commute. So $\psi$ is a homomorphism ({prf:ref}`thm-von-dyck`), and by
{prf:ref}`ex-semidirect-dihedral`(3), with $v_1=0$, its image meets $\mathbb{Z}^s\times\{1\}$ in the subgroup generated by the $e_i$ with
$i\in C$, of rank $\omega(\Gamma)$. Conversely, let $\psi$ be a homomorphism, and let $I$ be the set of the $i$ with $\psi(t_i)\neq1$. By
{prf:ref}`ex-semidirect-dihedral`(1), $\psi(t_i)=(v_i,t)$ for $i\in I$. If $i,j\in I\setminus\{0\}$ and $v_i\neq v_j$, then $\psi(t_i)$ and
$\psi(t_j)$ do not commute ({prf:ref}`ex-semidirect-dihedral`(2)), so $ij$ is an edge. Choosing one index for every vector in $\{v_i:i\in
I\setminus\{0\}\}$ gives a clique, so this set has at most $\omega(\Gamma)$ elements, and the set $V$ of all the $v_i$ with $i\in I$ has at
most $\omega(\Gamma)+1$ elements. The image of $\psi$ is generated by the elements $(v,t)$ with $v\in V$; by
{prf:ref}`ex-semidirect-dihedral`(3) and {prf:ref}`prop-hirsch-rank`(1) its Hirsch rank is at most $|V|-1\leq\omega(\Gamma)$, and it is $0$
if $I$ is empty.

So $(k,h)$ with $h(\Gamma,N)=N$ is a metric reduction of $\omega$ to $\varrho_0$, and $k$ is computed in polynomial time. By
{prf:ref}`thm-krentel-complete`(2) and {prf:ref}`prop-metric-reduction-composition`, $\varrho_0$ is hard for
$\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$. The map $(\Gamma,j)\mapsto(k(\Gamma),j)$ is a reduction of the problem of
{prf:ref}`lem-clique-threshold` to the decision problem, which is therefore NP-hard.

(2) Let $\mathcal{W}_{\mathrm{msa}}$ be the set of the pairs $(\omega,R)$ in which $\omega$ is the datum of a formula
$\varphi\in\mathcal{F}$ in $n$ variables, as in {prf:ref}`thm-krentel-complete`, and $R$ has at least one row and one column, such that
$\rho_0=R_{11}$ satisfies either $\rho_0=2^n+1$, or $1\leq\rho_0\leq2^n$ and $\varphi(a)=1$ for the $a\in\{0,1\}^n$ with
$\sum_ia_i2^{n-i}=2^n-\rho_0$. Since every variable occurs in $\varphi$, $n$ is at most the length of $\omega$, so
$\mathcal{W}_{\mathrm{msa}}$ belongs to $\mathsf{P}$. By {prf:ref}`thm-least-index-oracle`(1) and (3) both functions belong to
$\mathsf{FP}^{\mathsf{NP}}$.

Let $\mathcal{D}_{\mathbb{Z}}$ be the data of rank $1$ with the trivial table, $\rho(1)=1$, and $\beta=0$, so that
$H(\mathcal{D}_{\mathbb{Z}})= \mathbb{Z}$ and $N(\mathcal{D}_{\mathbb{Z}})=1$. For $\varphi\in\mathcal{F}$ in $n$ variables let
$\mathcal{S}_\varphi$ be the system with the single residue condition $(2^{n+2},\varphi)$; it consists of word conditions. Let
$k_1(\varphi)=((1;),\mathcal{D}_{\mathbb{Z}},\mathcal{S}_\varphi)$, with the presentation $(1;)$ of $\mathbb{Z}$ with one generator and no
relators, and $k_2(\varphi)=(\mathcal{D}_{\mathbb{Z}},\mathcal{D}_{\mathbb{Z}}, \mathcal{S}_\varphi)$. In both cases the homomorphisms
$\psi$ are determined by the first component $a\in\mathbb{Z}$ of the image of the first generator, $x_1$ or $a_{1,0}$, which is the image of
$1$ under the corresponding homomorphism $\mathbb{Z}\to\mathbb{Z}$, every $a$ occurs, and $R_{11}$ is the residue of $a$ modulo $u=2^{n+2}$.
The image has finite index if and only if $a\neq0$, and then the index is $|a|$; for $k_2$ the homomorphism $\mathbb{Z}\to\mathbb{Z}$ is
injective if and only if $a\neq0$.

The value $a=2^n+1$ satisfies the condition. If $1\leq a\leq2^n$, the residue is $a$, and the condition holds if and only if $\varphi$ is
satisfied by the digits of $2^n-a$. If $-2^n-1\leq a\leq-1$, the residue is $u+a\geq3\cdot2^n-1>2^n+1$, since $n\geq1$, and the condition
fails. Since $a\mapsto2^n-a$ is a decreasing bijection from $\{1,\dots,2^n\}$ onto $\{0,\dots,2^n-1\}$, the least index is

$$
N=2^n-\operatorname{msa}(\varphi)\text{ if }\varphi\text{ is satisfiable},\qquad N=2^n+1\text{ otherwise},
$$

for both $k_1(\varphi)$ and $k_2(\varphi)$. Let $h(\varphi,N)=2^n-N$ if $1\leq N\leq2^n$ and $h(\varphi,N)=0$ otherwise. Then
$\operatorname{msa}(\varphi)=h(\varphi,N)$ in both cases, also if $\varphi$ is satisfiable with $\operatorname{msa}(\varphi)=0$. The maps
$k_1$, $k_2$, and $h$ are computed in polynomial time, because $n$ is at most the size of $\varphi$. So $(k_1,h)$ and $(k_2,h)$ are metric
reductions of $\operatorname{msa}$, and by {prf:ref}`thm-krentel-complete`(1) and {prf:ref}`prop-metric-reduction-composition` both
functions are hard for $\mathsf{FP}^{\mathsf{NP}}$.
:::

The same index reductions work with explicit finite quotient tables and a joint test. Use reduction modulo each of the first
$n+3$ primes, all at most $(n+3)^2$ by {prf:ref}`cor-kth-prime-bound`. Trial division and writing the individual cyclic tables take polynomial time.
From the residues compute the representative $r$ modulo their product $M$ in $[0,M-1]$ by the Chinese remainder theorem and
apply the same test to $r$. This is a fixed polynomial-time predicate with the formula as input. Since $M\geq 2^{n+3}$,
every accepted representative is positive and less than $M/2$, so its least possible absolute lift is itself.

For a fixed projection to the finite quotient and without conditions the largest rank is found by integral linear algebra and a greedy
search.

:::{prf:proposition} The largest rank for a fixed projection in polynomial time
:label: prop-largest-rank-polynomial

There is a map computable in polynomial time that assigns to every triple $(\mathcal{P},\mathcal{D},\sigma)$ of a finite presentation with
$n$ generators, explicit extension data with the group $H$, and $\sigma\in Q^n$ the symbol $0$ if there is no homomorphism $\psi\colon
G(\mathcal{P})\to H$ with $\pi(\psi(x_i))=\sigma_i$ for all $i$, and otherwise a pair $(R,y)$ of the largest Hirsch rank $R$ of the images
of these homomorphisms and of the vector $y=y(\psi)$ of one of them with $h(\psi(G(\mathcal{P})))=R$.
:::

:::{prf:proof}
Let $G=G(\mathcal{P})$. If the relators do not have the value $1$ at $\sigma$ in $Q$, there is no such homomorphism, and the map returns
$0$. Otherwise $x_i\mapsto\sigma_i$ defines a homomorphism $\varphi$ onto the subgroup $P$ generated by the $\sigma_i$. If $r=0$, then
$\varphi$ is the only homomorphism in question, and the map returns the pair $(0,y)$ with the empty vector $y$. Let $r\geq1$.
{prf:ref}`lem-kernel-lattice-polynomial`(2), applied with the table of $Q$, computes $\ell$, the matrices $\rho_M(p)$, and the vectors
$\alpha'(p,t)=\lambda(\alpha(p,t))$ for $p,t\in P$. By {prf:ref}`lem-homomorphisms-with-given-projection`(1) the homomorphisms $\psi$ with
$\pi\circ\psi=\varphi$ correspond to the integral solutions $(F,b)$, with $F\in M_{r,\ell}(\mathbb{Z})$ and $b(p)\in\mathbb{Z}^r$, of the
linear system

$$
F\rho_M(p)=\rho(p)F,\qquad F\alpha'(p,t)-\beta(p,t)=b(p)+\rho(p)b(t)-b(pt)\qquad(p,t\in P),
$$

and by {prf:ref}`lem-homomorphisms-with-given-projection`(2) the Hirsch rank of the image is $\operatorname{rank}F$.
{prf:ref}`prop-modular-polynomial-time`(8) gives a solution $(F_0,b_0)$, or shows that there is none, in which case the map returns $0$, and
a basis $(F_1,b_1),\dots,(F_d,b_d)$ of the integral solutions of the homogeneous system. For an integral solution $(F,b)$ we compute
$y(\psi)$ for its homomorphism $\psi$ from {eq}`eq-homomorphism-of-pair` and {prf:ref}`lem-kernel-lattice-polynomial`(2).

The matrices $F_1,\dots,F_d$ span the space $\operatorname{Hom}_P$ of the $\mathbb{Q}P$-linear maps $M_{\mathbb{Q}}\to A_{\mathbb{Q}}$.
Indeed, every such map $g$ has a multiple $Ng$, with an integer $N\geq1$, that maps $M$ into $A$. Let $c(p)=\sum_{t\in P}\alpha(p,t)$, so
that $|P|\alpha=\delta^1c$ ({prf:ref}`prop-cohomology-lattice-computable`(1)). Then $(|P|Ng,Ng\circ c)$ solves the homogeneous system,
because $Ng\circ\delta^1c=\delta^1(Ng\circ c)$, so $|P|Ng$ is an integral combination of the $F_i$.

Let $F$ be the matrix of a $P$-map with $\operatorname{rank}F=j<R$, where $R$ is the number of
{prf:ref}`prop-largest-rank-given-projection`. We claim that $\operatorname{rank}(F+tF_i)>j$ for some $i$ and some $t\in\{1,\dots,j+1\}$.
The ring $\mathbb{Q}P$ is semisimple ({prf:ref}`thm-maschke`). Let $K=\ker F$ and $I=F(M_{\mathbb{Q}})$, and choose complements
$M_{\mathbb{Q}}=K\oplus K'$ and $A_{\mathbb{Q}}=I\oplus I'$ of submodules ({prf:ref}`prop-semisimple-module`); then $K'\cong I$. Let $S_i$
be the simple modules and $m_i$ and $a_i$ the multiplicities of {prf:ref}`prop-largest-rank-given-projection`. The modules $K$, $I$, and
$I'$ are isomorphic to submodules of $M_{\mathbb{Q}}$ or $A_{\mathbb{Q}}$, so they are direct sums of simple modules, each of which is
isomorphic to one of the $S_i$; let $k_i$, $j_i$, and $c_i$ be the multiplicities. Comparing the dimensions of the spaces of homomorphisms
from $S_i$, to which the summands that are not isomorphic to $S_i$ contribute nothing, gives $m_i=k_i+j_i$ and $a_i=j_i+c_i$. Since
$j=\sum_ij_i\dim S_i<\sum_i\min(m_i,a_i)\dim S_i$, there is an $i$ with $j_i<\min(m_i,a_i)$, so $k_i\geq1$ and $c_i\geq1$. The projection of
$K$ onto a summand isomorphic to $S_i$, followed by an isomorphism onto a summand of $I'$, and extended by $0$ on $K'$, is a $P$-map $g$
with $0\neq g(K)\subseteq I'$, so $g(K)\not\subseteq I$. Since $g$ is a combination of the $F_i$, some $F_i$ satisfies $F_i(K)\not\subseteq
I$. Choose invertible rational matrices $U$ and $V$ such that $VFU$ has the identity matrix $1_j$ in the upper left corner and zeros
elsewhere; the last columns of $U$ then form a basis of $K$, and the last rows of $V$ vanish on $I$. Write $VF_iU$ in blocks
$\begin{pmatrix}X&Y\\Z'&W\end{pmatrix}$ of the same shape. Since $F_i(K)\not\subseteq I$, the block $W$ has an entry $W_{ab}\neq0$. The
$(j+1)$-minor of $V(F+tF_i)U$ with the rows $1,\dots,j,j+a$ and the columns $1,\dots,j,j+b$ is a polynomial $p(t)$ with $p(0)=0$ and the
coefficient $W_{ab}$ at $t$, of degree at most $j+1$. So $p$ has at most $j$ zeros other than $0$, and $p(t)\neq0$ for some
$t\in\{1,\dots,j+1\}$; then $\operatorname{rank}(F+tF_i)=\operatorname{rank}V(F+tF_i)U\geq j+1$ by {prf:ref}`prop-rank-and-minors`.

The map starts with $(F,b)=(F_0,b_0)$. As long as some $i\leq d$ and $t\leq\operatorname{rank}F+1$ give
$\operatorname{rank}(F+tF_i)>\operatorname{rank}F$, it replaces $(F,b)$ by $(F+tF_i,b+tb_i)$, which is again a solution. Each round raises
the rank, which is at most $\min(r,\ell)$, so there are at most $\min(r,\ell)$ rounds, each with at most $d(\min(r,\ell)+1)$ rank
computations. At the end $(F,b)=(F_0,b_0)+\sum_iz_i(F_i,b_i)$ with $0\leq z_i\leq\sum_{j<R}(j+1)\leq R(R+1)$, so all numbers have
polynomially many digits. When the search stops, the claim shows that $\operatorname{rank}F=R$, which is the largest Hirsch rank by
{prf:ref}`prop-largest-rank-given-projection`. The map returns $R$ and $y(\psi)$ for the final pair.
:::

(sec-cosets-and-exponential-height)=
## Cosets of subgroups of finite index, and solutions of exponential height

:::{prf:proposition} Conditions on cosets of subgroups of finite index
:label: prop-finite-index-membership

Let $\mathcal{D}$ be explicit extension data of rank $r$ with the group $H=\mathbb{Z}^r\times_\beta Q$, let $h_1,\dots,h_k\in H$, and let
$S$ be the subgroup that they generate.

1. From $(\mathcal{D},h_1,\dots,h_k,g,h)$ with $g,h\in H$ one decides in polynomial time whether $g\in S$, whether $g\in hS$, and whether
   $g\in Sh$, and from $(\mathcal{D},h_1,\dots,h_k)$ whether $S$ has finite index and, if so, its index.
1. There is a decision problem $\mathcal{W}_0$ in $\mathsf{P}$, whose instances are pairs of a datum and a matrix with integral entries, and
   a map computable in polynomial time with the following property. Let $S$ have finite index, let $h\in H$, let $v$ be a mixed word over
   $H$ in $z_1,\dots,z_n$, and let $\kappa\in\{1,2,3,4\}$. The map assigns to $(\mathcal{D},h_1,\dots,h_k,h,v,\kappa)$ a residue condition
   $(e,\omega)$ such that a tuple $h'\in H^n$ satisfies it, for $\mathcal{W}_0$, if and only if $v(h')\in hS$, $v(h')\notin hS$, $v(h')\in
   Sh$, or $v(h')\notin Sh$, according as $\kappa$ is $1$, $2$, $3$, or $4$; such a condition is a *coset condition*.
1. Let $\mathcal{W}$ be a decision problem in $\mathsf{P}$ of the same kind, and let $\mathcal{W}^+$ be the set of the pairs
   $((1,\omega),R)$ with $(\omega,R)\in\mathcal{W}$ and $((2,\omega),R)$ with $(\omega,R)\in\mathcal{W}_0$. A system of conditions for
   $\mathcal{W}$ together with finitely many coset conditions is transformed in polynomial time into a system of conditions for
   $\mathcal{W}^+$ with the same solutions, which consists of word conditions if the given system does.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-explicit-computations`(4), membership in $S$ is decided in polynomial time, and so are the finiteness of the index and
the index. Further $g\in hS$ if and only if $h^{-1}g\in S$, and $g\in Sh$ if and only if $gh^{-1}\in S$, and the products and inverses are
computed by {prf:ref}`lem-explicit-computations`(2).

(2) Let $A=\mathbb{Z}^r\times\{1\}$, and let $e=[A:S\cap A]$, which is finite since $S$ has finite index, and is computed by
{prf:ref}`lem-explicit-computations`(4). The group $A/(S\cap A)$ has order $e$, so $eA\subseteq S$, and $N=e\mathbb{Z}^r\times\{1\}$ is a
normal subgroup of $H$, since $(x,q)(ea,1)(x,q)^{-1}=(e\rho(q)a,1)$. For $h'\in H^n$ with the entries $(y'_i,\sigma'_i)$ let $\bar h$ be the
tuple of the elements $(\bar y_i,\sigma'_i)$, where $\bar y_i$ consists of the residues modulo $e$ of the entries of $y'_i$. Then
$h'_i=(y'_i-\bar y_i,1)\bar h_i\in N\bar h_i$, because $\beta$ is normalised. Since $N$ is normal, $v(h')$ and $v(\bar h)$ have the same
image in $H/N$, that is, $v(h')\in v(\bar h)N$. The sets $hS$ and $Sh$ are unions of cosets of $N$, because $hSN=hS$ and $ShN=SNh=Sh$. So
$v(h')\in hS$ if and only if $v(\bar h)\in hS$, and the same holds for $Sh$.

Let $\omega=(\mathcal{D},h_1,\dots,h_k,h,v,\kappa)$, and let $\mathcal{W}_0$ be the set of the pairs $(\omega,R)$ of this form with $R\in
M_{r+1,n}(\mathbb{Z})$ whose last row has entries in $\{1,\dots,|Q|\}$ such that, for the tuple $\bar h$ whose $i$-th entry consists of the
first $r$ entries of the $i$-th column of $R$ and of its last entry, the element $v(\bar h)$ satisfies the test of (1) that $\kappa$ names.
It belongs to $\mathsf{P}$ by (1) and {prf:ref}`lem-explicit-computations`(2). The residue condition $(e,\omega)$ has the required property,
since the tuple formed from $R_e(h')$ is $\bar h$.

(3) Replace every residue condition $(u,\omega)$ of the system by $(u,(1,\omega))$ and every coset condition $(e,\omega)$ by
$(e,(2,\omega))$. The problem $\mathcal{W}^+$ belongs to $\mathsf{P}$, a tuple satisfies a new condition if and only if it satisfies the old
one, and the equations and inequations are unchanged.
:::

By (3), the upper bounds of {prf:ref}`thm-equations-generating-np`, {prf:ref}`thm-bounded-index-np`,
{prf:ref}`thm-isomorphism-virtually-abelian-np`, and {prf:ref}`thm-least-index-oracle` and of {prf:ref}`prop-image-rank-np` hold also with
finitely many coset conditions, given by generators of the subgroups and representatives of the cosets.

The problem $\mathrm{EPI}_{\mathcal{W}}$ belongs to $\mathsf{NP}$, but its certificates cannot always be the images of the generators: there
are instances of size $O(m)$ all of whose solutions have a coordinate with exponentially many digits. They come from the isomorphisms of the
lattice $\mathbb{Z}[\zeta_5]$ of {prf:ref}`thm-lattice-isomorphism-height`.

:::{prf:theorem} Epimorphisms of exponential height
:label: thm-epimorphism-height

Let $\zeta=\zeta_5$, $\mathcal{O}=\mathbb{Z}[\zeta]$ with the basis $1,\zeta,\zeta^2,\zeta^3$, $\varepsilon=\frac12(1+\sqrt5)$, and for
$m\geq1$ let $j_m=(3^{m-1}-1)/2$, and let $c_m\in\{0,\dots,3^m-1\}^4$ be the vector of the residues modulo $3^m$ of the coordinates of
$\varepsilon^{j_m}\in\mathcal{O}$. Let $\mathcal{W}_{\mathrm{col}}$ be the set of the pairs $((j,I,c),R)$ of an integer $j$, a list $I$ of
row indices, and a vector $c$ indexed by $I$ such that $R_{ij}=c_i$ for all $i\in I$; it belongs to $\mathsf{P}$. Let $C_5=\{1,\dots,5\}$ be
the table in which the number $i$ stands for $g^{i-1}$ for a generator $g$, and let $Z\in M_4(\mathbb{Z})$ be the matrix of the
multiplication by $\zeta$.

1. Let $\mathcal{D}$ be the explicit extension data of rank $4$ with the table $C_5$, $\rho(i)=Z^{i-1}$, and $\beta=0$; its group $H$ is the
   semidirect product $\mathcal{O}\rtimes C_5$ in which $g$ acts by multiplication by $\zeta$. Let $\mathcal{S}_m$ be the system of word
   conditions for homomorphisms $G(\mathcal{P}_1(\mathcal{D}))\to H$ with the equation $\psi(t_2)=(0,2)$ and the residue condition
   $(3^m,\omega_m)$ with $\omega_m=(1,(1,2,3,4,5),(c_m,1))$, which says that $\psi(a_{1,0})=(y,1)$ with $y\equiv c_m\pmod{3^m}$.
1. Let $\mathcal{D}'$ be the explicit extension data of rank $5$ with the table $C_5$, the matrices $\rho'(i)$ with the blocks $Z^{i-1}$ and
   $1$, and $\beta'(i,i')=(0,0,0,0,\lfloor(i+i'-2)/5\rfloor)$; its group $H'$ is torsion-free. Let $\mathcal{S}'_m$ be the system with the
   equation $\psi(t_2)=(0,2)$ and the residue condition $(3^m,\omega'_m)$ with $\omega'_m=(1,(1,2,3,4,6),(c_m,1))$.

Then $(\mathcal{P}_1(\mathcal{D}),\mathcal{D},\mathcal{S}_m)$ and $(\mathcal{P}_1(\mathcal{D}'),\mathcal{D}',\mathcal{S}'_m)$ are positive
instances of $\mathrm{EPI}_{\mathcal{W}_{\mathrm{col}}}$ of size $O(m)$, and for every surjective homomorphism $\psi$ that satisfies
$\mathcal{S}_m$, respectively $\mathcal{S}'_m$, the vector $y(\psi)$ has an entry of absolute value at least $\varepsilon^{j_m}/4$, hence an
entry with at least $j_m\log_2\varepsilon-2$ binary digits.
:::

:::{prf:proof}
In the basis $1,\zeta,\zeta^2,\zeta^3$ the coordinates of $\zeta^e$ for $0\leq e\leq4$ are a standard basis vector or, for $e=4$, the vector
with all entries $-1$, since $\zeta^4=-1-\zeta-\zeta^2-\zeta^3$. So the matrices $Z^{i-1}$ of the multiplications by $\zeta^{i-1}$ have
entries in $\{-1,0,1\}$, and $N=1$ is admissible for $\mathcal{D}$ and $\mathcal{D}'$. The presentations and the data are fixed, and $3^m$
and the entries of $c_m$ have $O(m)$ binary digits, so the instances have size $O(m)$. For $0\neq k\in\mathbb{Z}/5\mathbb{Z}$ the number
$\zeta^k$ is a zero of $1+t+t^2+t^3+t^4$, because $\zeta^{5k}=1\neq\zeta^k$; so $1+\zeta^k+\zeta^{2k}+\zeta^{3k}+\zeta^{4k}=0$. Let $Q=C_5$
act on $\mathcal{O}$ by $g\cdot x=\zeta x$, as in {prf:ref}`thm-lattice-isomorphism-height`, whose matrix $T_m$ has the columns $Z^{i-1}c_m$
modulo $3^m$, because the coordinates of $\zeta^{i-1}\varepsilon^{j_m}$ are $Z^{i-1}$ times those of $\varepsilon^{j_m}$.

(1) The data $\mathcal{D}$ are extension data, since $\rho$ is a homomorphism and $\beta=0$, and $H$ is the semidirect product, with
$(a,g^k)(b,g^l)=(a+\zeta^kb,g^{k+l})$. The map $F(a,g^k)=(\varepsilon^{j_m}a,g^k)$ is an automorphism of $H$, because the multiplication by
the unit $\varepsilon^{j_m}$ is bijective and commutes with the multiplication by $\zeta^k$. Then $\psi=F\circ\theta$ is surjective,
$\psi(t_2)=F(0,g)=(0,g)$, and $\psi(a_{1,0})=F(1,1)=(\varepsilon^{j_m},1)$, whose coordinates are congruent to $c_m$ modulo $3^m$. So the
instance is positive.

Let $\psi$ be a surjective homomorphism that satisfies $\mathcal{S}_m$, and let $F=\psi\circ\theta^{-1}\colon H\to H$. The group $H$ is
finitely generated and virtually abelian ({prf:ref}`prop-groups-of-extension-data`(1)), hence Hopfian
({prf:ref}`cor-virtually-abelian-permanence`(1)), so $F$ is an automorphism. For $k\not\equiv0\pmod5$ we have
$(a,g^k)^5=((1+\zeta^k+\dots+\zeta^{4k})a,1)=(0,1)$, while the elements $(a,1)$ with $a\neq0$ have infinite order. So
$\mathcal{O}\times\{1\}$ consists of the identity and of the elements of infinite order, and $F$ maps it onto itself: $F(a,1)=(f(a),1)$ for
an additive bijection $f$ of $\mathcal{O}$. Since $F(0,g)=\psi(t_2)=(0,g)$, we get $(f(\zeta a),1)=F((0,g)(a,1)(0,g)^{-1})=
(0,g)(f(a),1)(0,g)^{-1}=(\zeta f(a),1)$, so $f$ is an isomorphism of $Q$-lattices. Its matrix has the columns
$f(\zeta^{i-1})=\zeta^{i-1}f(1)$, that is, $Z^{i-1}y$ for the coordinates $y$ of $f(1)$, the first component of $\psi(a_{1,0})=F(1,1)$.
Since $y\equiv c_m\pmod{3^m}$, we get $A_f\equiv T_m\pmod{3^m}$, and {prf:ref}`thm-lattice-isomorphism-height` gives an entry of $A_f$ of
absolute value at least $\varepsilon^{j_m}/4$. The $i$-th column of $A_f$ is the first component of $F(\zeta^{i-1},1)=\psi(a_{i,0})$,
because $\theta(a_{i,0})=(e_i,1)$ corresponds to $(\zeta^{i-1},1)$. So this entry is an entry of $y(\psi)$.

(2) For $a,b\in\{0,\dots,4\}$ let $\gamma(a,b)=\lfloor(a+b)/5\rfloor$, so that $a+b=5\gamma(a,b)+\overline{a+b}$ with
$\overline{a+b}\in\{0,\dots,4\}$. Writing $a+b+c$ in two ways gives
$\gamma(b,c)-\gamma(\overline{a+b},c)+\gamma(a,\overline{b+c})-\gamma(a,b)=0$, and $\gamma(0,b)=\gamma(a,0)=0$. The last coordinate of
$\rho'(i)$ is fixed, so $\beta'$ is a normalised $2$-cocycle and $\mathcal{D}'$ are extension data. Let $H''=\mathcal{O}\rtimes\mathbb{Z}$
with $(a,k)(b,l)=(a+\zeta^kb,k+l)$. The map $\Phi(a,c,g^i)=(a,5c+i)$, for $a\in\mathcal{O}$, $c\in\mathbb{Z}$, and $0\leq i\leq4$, is a
bijection $H'\to H''$, and it is a homomorphism: $(a,c,g^i)(b,d,g^l)=(a+\zeta^ib,c+d+\gamma(i,l),g^{\overline{i+l}})$ is mapped to
$(a+\zeta^ib,5c+i+5d+l)=(a,5c+i)(b,5d+l)$, since $\zeta^{5c+i}=\zeta^i$. The group $H''$ is torsion-free, since the second component of
$(a,k)^l$ is $kl$ and $(a,0)^l=(la,0)$.

In $H''$ the commutator subgroup $H''_1$ lies in $\mathcal{O}\times\{0\}$, because $H''/(\mathcal{O}\times\{0\})\cong\mathbb{Z}$ is abelian,
and it contains $(0,1)(a,0)(0,1)^{-1}(a,0)^{-1}=((\zeta-1)a,0)$ for all $a$. Since $5=\prod_{i=1}^4(1-\zeta^i)$ and
$1-\zeta^i=(1-\zeta)(1+\zeta+\dots+\zeta^{i-1})$, we have $5\mathcal{O}\subseteq(\zeta-1)\mathcal{O}$. Hence $\mathcal{O}\times\{0\}$ is the
set of the elements $x$ with $x^l\in H''_1$ for some $l\geq1$: for $(a,0)$ take $l=5$, and for $k\neq0$ no positive power of $(a,k)$ lies in
$\mathcal{O}\times\{0\}$. So every automorphism of $H''$ maps $\mathcal{O}\times\{0\}$ onto itself.

The automorphism $F''(a,k)=(\varepsilon^{j_m}a,k)$ of $H''$ gives $\psi=\Phi^{-1}\circ F''\circ\Phi\circ\theta$ with
$\psi(t_2)=\Phi^{-1}(0,1)=(0,0,g)$ and $\psi(a_{1,0})=\Phi^{-1}(\varepsilon^{j_m},0)=(\varepsilon^{j_m},0,1)$, so the instance is positive.
Let $\psi$ be surjective and satisfy $\mathcal{S}'_m$, and let $F''=\Phi\circ\psi\circ\theta^{-1}\circ\Phi^{-1}$. As in (1), $F''$ is an
automorphism of $H''$, so $F''(a,0)=(f(a),0)$ for an additive bijection $f$ of $\mathcal{O}$, and $F''(0,1)=\Phi(\psi(t_2))=(0,1)$ shows
that $f(\zeta a)=\zeta f(a)$. For $i\leq4$ we have $\Phi(\theta(a_{i,0}))=(\zeta^{i-1},0)$, so
$\psi(a_{i,0})=\Phi^{-1}(f(\zeta^{i-1}),0)=(f(\zeta^{i-1}),0,1)$. The residue condition says that the coordinates of $f(1)$ are congruent to
$c_m$ modulo $3^m$, so $A_f\equiv T_m\pmod{3^m}$, and {prf:ref}`thm-lattice-isomorphism-height` gives an entry of absolute value at least
$\varepsilon^{j_m}/4$ among the first four coordinates of one of the blocks of $y(\psi)$ numbered $1,3,5,7$,
since $a_{i,0}$ is generator $2i-1$.
:::

% history

The clique problem, which the reductions for the largest rank use, is the third of the NP-complete problems in Karp's list of 1972 (Main
Theorem, Problem 3, p. 94 of {cite}`Karp1972`); a textbook of 2009 leaves the proof as an exercise (Exercise 2.15, p. 65 of
{cite}`AroraBarak2009`). In 2018 Kuperberg and Samperton showed that for a fixed finite nonabelian simple group $G$ it is NP-complete to
decide whether the fundamental group of a triangulated homology $3$-sphere has a nontrivial homomorphism to $G$, even under the promise that
every such homomorphism is surjective (Corollary 1.2, p. 3625 of {cite}`KuperbergSamperton2018`); they define the promise problems and the
reductions that this statement refers to in (Section 2.1, pp. 3633–3634 of {cite}`KuperbergSamperton2018`).

In 2021 Friedl and Löh asked whether the epimorphism problem is decidable uniformly in the source and the target (Question 1.1, p. 61 of
{cite}`FriedlLoeh2021`), in particular for virtually abelian targets (Question 1.3, p. 62 of {cite}`FriedlLoeh2021`), and they solved it for
virtually cyclic targets and for products of a finitely generated abelian group and a finite group (Theorem 1.4, p. 62 of
{cite}`FriedlLoeh2021`). The complexity of the problem for virtually abelian targets was studied by Elder, Shen, and Weiß in a preprint of
2025, revised in 2026. They showed that it is NP-complete for virtually cyclic targets and for semidirect products of a finitely generated
free abelian group and a finite group whose action factors through $\{\pm1\}$ (Theorem A, p. 1 of {cite}`ElderShenWeiss2025`), and they
observed that the NP-hardness for a fixed finite nonabelian simple target follows from the work of Kuperberg and Samperton (pp. 1–2 of
{cite}`ElderShenWeiss2025`).

Lupini proved in a preprint of 2026, which has not been refereed, that the epimorphism problem for targets given by explicit extension data
belongs to $\mathsf{NP}$, and so is NP-complete (Theorem 1.3, p. 4, and Corollary 11.5, p. 48 of {cite}`LupiniEpimorphism2026`). The other
results of this page also come from that preprint: {prf:ref}`thm-epimorphism-centre-np` (Theorem 11.1, p. 40 of
{cite}`LupiniEpimorphism2026`), {prf:ref}`prop-epimorphism-np-reduction` (Proposition 11.3, p. 41 of {cite}`LupiniEpimorphism2026`),
{prf:ref}`thm-equations-generating-np`, {prf:ref}`thm-bounded-index-np`, and {prf:ref}`thm-isomorphism-virtually-abelian-np` (Theorems
11.11, 11.14, and 11.15, pp. 57, 61, and 62 of {cite}`LupiniEpimorphism2026`), {prf:ref}`prop-image-rank-np` and
{prf:ref}`thm-least-index-oracle` and {prf:ref}`thm-rank-index-complete` (Proposition 11.16 and Theorems 11.17 and 11.18, pp. 63, 65, and 66
of {cite}`LupiniEpimorphism2026`), and {prf:ref}`prop-finite-index-membership`, {prf:ref}`thm-epimorphism-height`, and
{prf:ref}`prop-largest-rank-polynomial` (Proposition 11.19, Theorem 11.20, and Proposition 11.21, pp. 67, 68, and 70 of
{cite}`LupiniEpimorphism2026`).

The proofs on this page differ from those of the preprint in some points. For {prf:ref}`thm-epimorphism-centre-np` the matrices are taken
modulo $|Q|$, as in {prf:ref}`cor-epimorphism-finite-index-centre`, where the preprint uses $2|Q|$ and Smith invariants. The hardness of the
epimorphism problem rests directly on the theorem of Kuperberg and Samperton, stated here for finite presentations. The preprint states
{prf:ref}`prop-epimorphism-np-reduction` under the hypothesis that a problem of lattice isomorphisms with a residue condition belongs to
$\mathsf{NP}$; here the epimorphism problem is reduced to surjections of lattices with a residue condition for a problem in $\mathsf{P}$
that tests the classes in $H^2$ by integral linear algebra, and the certificates of {prf:ref}`prop-lattice-surjection-np` complete the
argument. Conditions in finite quotients are expressed by residue conditions for a problem $\mathcal{W}$ in $\mathsf{P}$. As in the
preprint, the results on images of bounded index and on least indices are stated for word conditions; their transfer to a subgroup of finite
index is written out in {prf:ref}`lem-conditions-in-subgroups`. The results on isomorphisms, on the largest rank, and on embeddings of any
index are stated here also for equations and inequations with elements of the target between the variables, which the same arguments allow.
In {prf:ref}`thm-rank-index-complete`(2) the reduction uses a single residue condition modulo a power of $2$, and the bound of
{prf:ref}`thm-epimorphism-height` is that of {prf:ref}`thm-lattice-isomorphism-height`. The polynomial size of the presentations
({prf:ref}`lem-explicit-presentation`) and the computation of the lattice of a homomorphism in polynomial time
({prf:ref}`lem-kernel-lattice-polynomial`) are worked out here.
