(sec-epimorphisms-virtually-abelian)=
# Epimorphisms onto virtually abelian groups

The epimorphism problem for virtually abelian targets asks for an algorithm that reads finite presentations of two groups, the second of
which has an abelian subgroup of finite index, and decides whether there is a surjective homomorphism from the first group onto the second.

The second group $H$ is an extension of a finite group $Q$ by a free abelian group $A$ of finite rank on which $Q$ acts. A surjective
homomorphism from a group $G$ onto $H$ induces one from $G$ onto $Q$, and the homomorphisms from $G$ onto $Q$ can be listed. The kernel of
such a homomorphism has a largest quotient $M$ that is abelian and torsion-free, and $Q$ acts on $M$ as well. The homomorphism onto $Q$
lifts to a surjective homomorphism onto $H$ if and only if there is a surjective homomorphism $M\to A$ that commutes with the action of $Q$
and maps the cohomology class of one extension to the class of the other. So the problem becomes a problem about lattices over the finite
group $Q$, which algorithms for arithmetic groups solve.

For example, let $G$ be the group of the pairs $(x,i)$ of an integer $x$ and a residue class $i$ modulo $2$, with the addition in each
entry, and let $H=\mathbb{Z}$, $A=2\mathbb{Z}$, and $Q=\mathbb{Z}/2\mathbb{Z}$. The homomorphism $(x,i)\mapsto i$ from $G$ onto $Q$ has a
kernel that is isomorphic to $A$. Nevertheless it does not lift to a homomorphism $G\to H$, because the element $(0,1)$ has order $2$ and
would have to be mapped to an odd integer. Another homomorphism from $G$ onto $Q$ maps $(x,i)$ to the residue class of $x$, and it lifts to
the surjective homomorphism $(x,i)\mapsto x$. So an algorithm has to examine every homomorphism from $G$ onto $Q$, and for each of them it
has to compare the extensions and not only the lattices.

This page contains, as its main results, the criterion for the existence of a surjective lift ({prf:ref}`prop-lifting-epimorphisms`); the
algorithm that solves the epimorphism problem for virtually abelian targets ({prf:ref}`thm-epimorphism-virtually-abelian`), and a more
elementary procedure for targets whose centre has finite index ({prf:ref}`cor-epimorphism-finite-index-centre`); an algorithm that finds a
solution of equations and inequations in a virtually abelian group for which the values of designated words generate the group
({prf:ref}`thm-equations-generating-solution`); and algorithms that find surjective homomorphisms with prescribed values on words, with
inequations, with conditions in a finite quotient, and with polynomial conditions on the coordinates ({prf:ref}`thm-epimorphism-inequations`
and {prf:ref}`thm-epimorphism-word-values`).

It also contains examples in which the condition on the cohomology classes decides ({prf:ref}`ex-class-condition`); the definition of
equations over a group ({prf:ref}`def-equations-over-group`); the coordinates of the values of a word
({prf:ref}`lem-formal-coordinates-of-words`), with an example ({prf:ref}`ex-generating-pairs`); a remark on conditions that are given by
subgroups of finite index ({prf:ref}`rem-finite-index-conditions`); and an algorithm that decides whether there is an isomorphism with
prescribed values between two virtually abelian groups ({prf:ref}`cor-isomorphism-virtually-abelian`).

**Conventions.** Groups are written multiplicatively with the identity $1$, and modules are written additively. On this page $Q$ is a finite
group. $Q$-lattices and $Q$-maps are those of {prf:ref}`def-lattice-over-finite-group`, and $H^2(Q;A)$ is the cohomology group of
{prf:ref}`def-group-homology`. For a function $b\colon Q\to A$ with values in a $\mathbb{Z}Q$-module let
$(\delta^1b)(q,t)=qb(t)-b(qt)+b(q)$. For a normalised $2$-cocycle $\beta$ of $Q$ with values in $A$ the group $A\times_\beta Q$ consists of
the pairs $(a,q)$ with $a\in A$ and $q\in Q$, and $(a,q)(b,t)=(a+qb+\beta(q,t),qt)$ ({prf:ref}`def-two-cocycle`). In particular
$(a,1)(b,q)=(a+b,q)$, and $A\times\{1\}$ is a normal subgroup that is isomorphic to $A$. For extension data $(Q,\rho,\beta)$ of rank $r$
({prf:ref}`def-extension-data`) the group $\mathbb{Z}^r$ is regarded as the $Q$-lattice with the action $qa=\rho(q)a$, so that the group of
the extension data is $\mathbb{Z}^r\times_\beta Q$.

Finite presentations $\mathcal{P}=(k;r_1,\dots,r_c)$, the groups $G(\mathcal{P})$ that they define, words in the generators of
$\mathcal{P}$, multiplication tables, and the uniform epimorphism problem are those of {prf:ref}`def-problem-for-presentations`. The images
of $x_1,\dots,x_k$ in $G(\mathcal{P})$ are the *generators* of $G(\mathcal{P})$, and they are written $x_1,\dots,x_k$ too. If a word in the
generators of $\mathcal{P}$ stands in the place of an element of $G(\mathcal{P})$, the element that it represents is meant. An algorithm is
a partial recursive function ({prf:ref}`def-partial-recursive`) between sets of finite objects, which are coded by natural numbers. It
computes something *under an assumption* if it halts with the correct result on every input that satisfies the assumption. Finite groups are
given by multiplication tables, $Q$-lattices by the matrices of the elements of $Q$ in a basis, and extension data by the multiplication
table of $Q$, the matrices $\rho(q)$, and the vectors $\beta(q,t)$. A homomorphism from $G(\mathcal{P})$ is given by the images of the
generators. A homomorphism from $\mathbb{Z}^r\times_\beta Q$ to a finite group is given by the images of the elements $(e_i,1)$, where
$e_1,\dots,e_r$ is the standard basis of $\mathbb{Z}^r$, and of the elements $(0,q)$ with $q\in Q$. These elements generate the group,
because $(a,q)=(a,1)(0,q)$.

(sec-lifting-epimorphisms)=
## Lifting a homomorphism onto a finite quotient

If $\psi$ is a surjective homomorphism onto $A\times_\beta Q$, then its second component is a surjective homomorphism onto $Q$. The
following proposition starts from the second component and describes all possibilities for $\psi$.

:::{prf:proposition} Lifting a homomorphism onto a finite quotient
:label: prop-lifting-epimorphisms

Let $G$ be a finitely generated group, let $Q$ be a finite group, let $A$ be a $Q$-lattice, and let $\beta$ be a normalised $2$-cocycle of
$Q$ with values in $A$. Let $H=A\times_\beta Q$, and let $\pi\colon H\to Q$, $\pi(a,q)=q$. Let $\varphi\colon G\to Q$ be a surjective
homomorphism. Let $K=\ker\varphi$, and let $\kappa\colon K\to M$, the elements $s(q)\in G$, and the normalised $2$-cocycle $\alpha$ of $Q$
with values in the $Q$-lattice $M$ be those that {prf:ref}`prop-kernel-lattice` assigns to $\varphi$, with $P=Q$.

1. Let $f\colon M\to A$ be a $Q$-map, and let $b\colon Q\to A$ be a function with

   $$
   f(\alpha(q,t))-\beta(q,t)=b(q)+q\,b(t)-b(qt)\qquad(q,t\in Q).
   $$ (eq-lifting-cochain)

   Then

   $$
   \psi(g)=\bigl(f(\kappa(g\,s(\varphi(g))^{-1}))+b(\varphi(g)),\,\varphi(g)\bigr)\qquad(g\in G)
   $$ (eq-lifted-homomorphism)

   defines a homomorphism $\psi\colon G\to H$ with $\pi\circ\psi=\varphi$. Every homomorphism $\psi\colon G\to H$ with
   $\pi\circ\psi=\varphi$ arises in this way from exactly one pair $(f,b)$. We have $\psi(g)=(f(\kappa(g)),1)$ for $g\in K$ and
   $\psi(s(q))=(b(q),q)$ for $q\in Q$.
1. Let $\psi$ belong to $(f,b)$ as in (1). Then $\{a\in A:(a,1)\in\psi(G)\}=f(M)$, and $\psi$ is surjective if and only if $f$ is
   surjective.
1. There is a homomorphism $\psi\colon G\to H$ with $\pi\circ\psi=\varphi$ if and only if there is a $Q$-map $f\colon M\to A$ with
   $f_*[\alpha]=[\beta]$ in $H^2(Q;A)$. There is a surjective homomorphism $\psi$ with $\pi\circ\psi=\varphi$ if and only if there is a
   surjective $Q$-map $f\colon M\to A$ with $f_*[\alpha]=[\beta]$.

In particular, there is a surjective homomorphism $G\to H$ if and only if there is a surjective homomorphism $\varphi\colon G\to Q$ for
which some surjective $Q$-map $f\colon M\to A$ satisfies $f_*[\alpha]=[\beta]$.
:::

:::{prf:proof}
The group $M$ is a free abelian group of finite rank by {prf:ref}`prop-kernel-lattice`(1), so it is a $Q$-lattice. Let $E=M\times_\alpha Q$,
and let $\Phi\colon G\to E$, $\Phi(g)=(\kappa(g\,s(\varphi(g))^{-1}),\varphi(g))$, be the surjective homomorphism of that proposition. Since
$s(1)=1$, we have $\Phi(g)=(\kappa(g),1)$ for $g\in K$, and $\Phi(s(q))=(\kappa(1),q)=(0,q)$ for $q\in Q$.

(1) Let $f$ and $b$ be as stated. By {prf:ref}`prop-homomorphisms-of-extensions`(2), with $\theta=\mathrm{id}_Q$, the map
$F(x,q)=(f(x)+b(q),q)$ is a homomorphism from $E$ to $H$, and $b(1)=0$. So $\psi=F\circ\Phi$ is a homomorphism. It is given by
{eq}`eq-lifted-homomorphism`, it satisfies $\pi\circ\psi=\varphi$, and it has the stated values on $K$ and at the elements $s(q)$. Since
$\kappa$ is surjective, these values determine $f$ and $b$. So $\psi$ arises from at most one pair.

Conversely, let $\psi\colon G\to H$ be a homomorphism with $\pi\circ\psi=\varphi$. Then $\psi(K)$ is contained in $\ker\pi=A\times\{1\}$,
which is abelian and torsion-free. By {prf:ref}`prop-kernel-lattice`(2) there is a homomorphism $F\colon E\to H$ with $\psi=F\circ\Phi$. The
second component of $F(\Phi(g))=\psi(g)$ is $\varphi(g)$, which is also the second component of $\Phi(g)$. Since $\Phi$ is surjective, the
second component of $F(x,q)$ is $q$ for all $(x,q)\in E$. In particular $F$ maps $M\times\{1\}$ into $A\times\{1\}$, so there is a
homomorphism $f\colon M\to A$ of abelian groups with $F(x,1)=(f(x),1)$ for all $x\in M$. By {prf:ref}`prop-homomorphisms-of-extensions`(1)
and (2) the map $f$ is a $Q$-map, and there is a function $b\colon Q\to A$ with $F(x,q)=(f(x)+b(q),q)$ that satisfies
{eq}`eq-lifting-cochain`. So $\psi$ arises from $(f,b)$.

(2) An element $g\in G$ has $\psi(g)\in A\times\{1\}$ if and only if $g\in K$, and then $\psi(g)=(f(\kappa(g)),1)$. Since $\kappa$ is
surjective, the first claim follows. The homomorphism $\psi=F\circ\Phi$ is surjective if and only if $F$ is, because $\Phi$ is surjective.
By {prf:ref}`prop-homomorphisms-of-extensions`(4) this holds if and only if $f$ is surjective.

(3) The right side of {eq}`eq-lifting-cochain` is $(\delta^1b)(q,t)$, and $f_*[\alpha]$ is the class of $f\circ\alpha$. So for a $Q$-map $f$
there is a function $b$ with {eq}`eq-lifting-cochain` if and only if $f_*[\alpha]=[\beta]$, and both claims follow from (1) and (2).

If $\psi\colon G\to H$ is surjective, then $\varphi=\pi\circ\psi$ is surjective. So the last assertion follows from (3).
:::

:::{prf:example} The condition on the classes
:label: ex-class-condition

For $m\geq1$ let $C_m$ be the cyclic group of order $m$ with the generator $t$. The homomorphism $\pi_m\colon\mathbb{Z}\to C_m$,
$\pi_m(x)=t^x$, has the kernel $m\mathbb{Z}$. By {prf:ref}`prop-groups-of-extension-data`(2), applied with the elements $0,1,\dots,m-1$ of
the cosets of $m\mathbb{Z}$, there are a normalised $2$-cocycle $\beta_m$ of $C_m$ with values in $m\mathbb{Z}$, on which $C_m$ acts
trivially, and an isomorphism $m\mathbb{Z}\times_{\beta_m}C_m\to\mathbb{Z}$ that is the inclusion on $m\mathbb{Z}$ and takes the projection
to $C_m$ to $\pi_m$. So {prf:ref}`prop-lifting-epimorphisms` applies to $H=\mathbb{Z}$ with $A=m\mathbb{Z}$ and $\pi=\pi_m$.

1. Let $G=\mathbb{Z}\times C_2$ and $H=\mathbb{Z}$ with $m=2$. For $\varphi(x,t^i)=t^i$ the kernel is $M=\mathbb{Z}\times\{1\}$, on which
   $C_2$ acts trivially. So the $C_2$-lattices $M$ and $2\mathbb{Z}$ are isomorphic. But there is no homomorphism $\psi\colon
   G\to\mathbb{Z}$ with $\pi_2\circ\psi=\varphi$, because $\psi(0,t)$ would be an odd integer with $2\psi(0,t)=0$. By
   {prf:ref}`prop-lifting-epimorphisms`(3) no $C_2$-map $f\colon M\to2\mathbb{Z}$ satisfies $f_*[\alpha]=[\beta_2]$. The homomorphism
   $\varphi'(x,t^i)=t^x$ lifts to the surjective homomorphism $\psi'(x,t^i)=x$. So the criterion has to be tested for all surjective
   homomorphisms from $G$ to $C_2$.
1. Let $G=H=\mathbb{Z}$ with $m=5$, and let $\varphi(x)=t^{2x}$. The kernel is $M=5\mathbb{Z}$. The homomorphisms $\psi$ with
   $\pi_5\circ\psi=\varphi$ are the multiplications by the integers $d$ with $d\equiv2\pmod5$, and the map
   $f\colon5\mathbb{Z}\to5\mathbb{Z}$ that belongs to $\psi$ is the multiplication by $d$ too. So there are $C_5$-maps $f$ with
   $f_*[\alpha]=[\beta_5]$, and there are surjective $C_5$-maps, namely the multiplications by $1$ and $-1$, but no $C_5$-map has both
   properties. Hence $\varphi$ lifts to homomorphisms $G\to H$ but not to a surjective one.
1. Let $P=\{1,z\}$ be a group of order $2$, let $G$ be the free group with the basis $a,b$, and let $\varphi(a)=z$ and $\varphi(b)=1$. By
   {prf:ref}`ex-kernel-lattices`(2) the lattice $M$ is $\mathbb{Z}^3$ with the unit vectors $e_1=\kappa(b)$, $e_2=\kappa(a^2)$, and
   $e_3=\kappa(aba^{-1})$, where $z$ exchanges $e_1$ and $e_3$ and fixes $e_2$. For $s(z)=a$ the cocycle has the value $\alpha(z,z)=e_2$.
   Let $z$ act on $A=\mathbb{Z}^2$ by $z(y_1,y_2)=(-y_1,y_2)$, and let $\beta$ be a normalised $2$-cocycle with $\beta(z,z)=(0,\epsilon)$,
   where $\epsilon\in\{0,1\}$. For $\epsilon=1$ the group $H=A\times_\beta P$ is isomorphic to the Klein bottle group
   ({prf:ref}`ex-virtually-abelian-groups`(2)), and for $\epsilon=0$ it is the semidirect product $\mathbb{Z}^2\rtimes P$. The $P$-maps
   $f\colon M\to A$ are given by

   $$
   f(e_1)=(u,v),\qquad f(e_3)=(-u,v),\qquad f(e_2)=(0,w)
   $$

   with $u,v,w\in\mathbb{Z}$. Since $\alpha$ and $\beta$ are normalised, the condition {eq}`eq-lifting-cochain` means that $b(1)=0$ and that
   $f(e_2)-\beta(z,z)=b(z)+z\,b(z)$. For $b(z)=(b_1,b_2)$ this is $w-\epsilon=2b_2$. So $f_*[\alpha]=[\beta]$ if and only if
   $w\equiv\epsilon\pmod2$. The first coordinates of the elements of $f(M)$ form the group $u\mathbb{Z}$, and for $u=\pm1$ the elements of
   $f(M)$ with the first coordinate $0$ are generated by $f(e_1)+f(e_3)=(0,2v)$ and $f(e_2)=(0,w)$. So $f$ is surjective if and only if
   $u=\pm1$ and $\gcd(2v,w)=1$. For $\epsilon=0$ the number $w$ is even, and $\varphi$ does not lift to a surjective homomorphism onto
   $\mathbb{Z}^2\rtimes P$. For $\epsilon=1$ we can take $u=w=1$, $v=0$, and $b(z)=0$. This gives the surjective homomorphism with
   $\psi(a)=((0,0),z)$ and $\psi(b)=((1,0),1)$ onto the Klein bottle group.
:::

(sec-epimorphism-problem-virtually-abelian)=
## The epimorphism problem

:::{prf:theorem} The epimorphism problem for virtually abelian targets
:label: thm-epimorphism-virtually-abelian

1. There is an algorithm that decides for a finite presentation $\mathcal{P}$ and for extension data $(Q,\rho,\beta)$ with the group $H$
   whether there is a surjective homomorphism $G(\mathcal{P})\to H$. If there is one, the algorithm computes the images of the generators of
   $G(\mathcal{P})$ under such a homomorphism.
1. There is an algorithm that decides for two finite presentations $\mathcal{P}_1$ and $\mathcal{P}_2$, under the assumption that
   $G(\mathcal{P}_2)$ is virtually abelian, whether there is a surjective homomorphism $G(\mathcal{P}_1)\to G(\mathcal{P}_2)$. If there is
   one, the algorithm computes words in the generators of $\mathcal{P}_2$ that represent the images of the generators of $G(\mathcal{P}_1)$
   under such a homomorphism. In particular, the uniform epimorphism problem for virtually abelian targets is decidable.
:::

:::{prf:proof}
(1) Let $G=G(\mathcal{P})$, and let $A$ be the $Q$-lattice $\mathbb{Z}^r$ of the extension data. By
{prf:ref}`prop-finite-quotients-enumerated` the algorithm computes the finite list of the surjective homomorphisms $\varphi\colon G\to Q$.
For each of them it computes by {prf:ref}`prop-kernel-lattice`(3) the matrices of the $Q$-lattice $M$ in a basis and the values of the
cocycle $\alpha$ for certain elements $s(q)$, which are given by words. By {prf:ref}`prop-surjection-prescribed-class` it decides whether
there is a surjective $Q$-map $f\colon M\to A$ with $f_*[\alpha]=[\beta]$, and it computes one if there is. If there is no such $f$ for any
$\varphi$, then by {prf:ref}`prop-lifting-epimorphisms` there is no surjective homomorphism $G\to H$.

Otherwise let $\varphi$ and $f$ be a pair that has been found. Then $f\circ\alpha-\beta=\delta^1b$ for some function $b\colon Q\to A$, and
by {prf:ref}`prop-cohomology-lattice-computable`(3) the algorithm computes such a function. By {prf:ref}`prop-lifting-epimorphisms`(1) and
(2) the pair $(f,b)$ gives a surjective homomorphism $\psi$. For each generator $g$ of $G$ the algorithm computes $\varphi(g)$ and
$\kappa(g\,s(\varphi(g))^{-1})$ by {prf:ref}`prop-kernel-lattice`(3), and it obtains $\psi(g)$ from {eq}`eq-lifted-homomorphism`.

(2) The algorithm of {prf:ref}`prop-extension-from-presentation` halts on $\mathcal{P}_2$, because $G(\mathcal{P}_2)$ is virtually abelian.
It gives extension data $(Q,\rho,\beta)$ of a rank $r$, words $a_1,\dots,a_r$, and words $s(q)$ for $q\in Q$ in the generators of
$\mathcal{P}_2$, such that $(y,q)\mapsto a_1^{y_1}\cdots a_r^{y_r}s(q)$ induces an isomorphism from the group $H$ of the extension data to
$G(\mathcal{P}_2)$. So (1), applied to $\mathcal{P}_1$ and these extension data, decides whether there is a surjective homomorphism
$G(\mathcal{P}_1)\to G(\mathcal{P}_2)$. If (1) gives the images $(y,q)$ of the generators under a surjective homomorphism onto $H$, then the
words $a_1^{y_1}\cdots a_r^{y_r}s(q)$ represent the images of the generators under a surjective homomorphism onto $G(\mathcal{P}_2)$.
:::

The proof uses {prf:ref}`prop-surjection-prescribed-class`, which rests on a theorem on orbits of arithmetic groups that is stated without
proof on the page on integral matrix groups ({prf:ref}`thm-grunewald-segal-orbits`). If the group $Q$ acts trivially on $A$, this theorem is
not needed. Then the equivariant surjections are given by integral matrices, and one has to know only which matrices modulo $|Q|$ are
residues of surjective ones.

:::{prf:corollary} Targets whose centre has finite index
:label: cor-epimorphism-finite-index-centre

1. Let $Q$ be a finite group of order $m$, let $A$ be a free abelian group of finite rank $r$ on which $Q$ acts trivially, let $\beta$ be a
   normalised $2$-cocycle of $Q$ with values in $A$, and let $H=A\times_\beta Q$ with the projection $\pi\colon H\to Q$. Let $G$ be a
   finitely generated group, let $\varphi\colon G\to Q$ be a surjective homomorphism, and let $M$ and $\alpha$ be as in
   {prf:ref}`prop-lifting-epimorphisms`. Let $S$ be the subgroup of $M$ that is generated by the elements $qx-x$ with $q\in Q$ and $x\in M$,
   let $S^{\mathrm{sat}}$ be its saturation, let $\eta\colon M\to L=M/S^{\mathrm{sat}}$ be the canonical homomorphism, and let $n$ be the
   rank of the free abelian group $L$. Fix bases of $L$ and of $A$, and for a matrix $T_0\in M_{r,n}(\mathbb{Z})$ let $g_{T_0}\colon L\to A$
   be the homomorphism with the matrix $T_0$. Then $g_{T_0}\circ\eta$ is a $Q$-map. There is a surjective homomorphism $\psi\colon G\to H$
   with $\pi\circ\psi=\varphi$ if and only if $r=0$, or $1\leq r\leq n$ and there is a matrix $T\in M_{r,n}(\mathbb{Z}/m\mathbb{Z})$ with
   the following two properties:

   - (a) if $r=n$, then $\det T$ is the residue class of $1$ or of $-1$; if $r<n$, then for every prime number $p$ that divides $m$ the
     residue of $T$ modulo $p$ has rank $r$;
   - (b) $(g_{T_0}\circ\eta)_*[\alpha]=[\beta]$ in $H^2(Q;A)$ for a matrix $T_0\in M_{r,n}(\mathbb{Z})$ with the residue $T$ modulo $m$.

   If (b) holds for one matrix $T_0$ with the residue $T$, then it holds for all such matrices.
1. Let $\mathcal{P}_1$ and $\mathcal{P}_2$ be finite presentations, and suppose that the centre of $G(\mathcal{P}_2)$ has finite index. Then
   for the extension data that {prf:ref}`prop-extension-from-presentation` assigns to $\mathcal{P}_2$ the group $Q$ acts trivially, and the
   finitely many tests of (1), for all surjective homomorphisms $\varphi\colon G(\mathcal{P}_1)\to Q$ and all matrices $T$, decide whether
   there is a surjective homomorphism $G(\mathcal{P}_1)\to G(\mathcal{P}_2)$. So they solve the uniform epimorphism problem for the targets
   whose centre has finite index.
:::

:::{prf:proof}
(1) For $p,q\in Q$ and $x\in M$ we have $p(qx-x)=(pqp^{-1})(px)-px\in S$. So $S$ is a sublattice of $M$, and by
{prf:ref}`lem-saturated-sublattices`(6) $S^{\mathrm{sat}}$ is a sublattice and $L$ is a $Q$-lattice. The group $Q$ acts trivially on $L$,
because $q\eta(x)-\eta(x)=\eta(qx-x)=0$. Hence every homomorphism $g\colon L\to A$ is a $Q$-map, and so is $g\circ\eta$. Conversely, let
$f\colon M\to A$ be a $Q$-map. Then $f(qx-x)=qf(x)-f(x)=0$, so $f$ vanishes on $S$, and since $A$ is torsion-free, $f$ vanishes on
$S^{\mathrm{sat}}$. So $f=g\circ\eta$ for exactly one homomorphism $g\colon L\to A$, and $f$ is surjective if and only if $g$ is surjective.

Let $T_0,T_1\in M_{r,n}(\mathbb{Z})$ have the same residue modulo $m$. Then $g_{T_0}(\eta(x))-g_{T_1}(\eta(x))\in mA$ for all $x\in M$, and
by {prf:ref}`lem-congruent-maps-cohomology` the maps $g_{T_0}\circ\eta$ and $g_{T_1}\circ\eta$ induce the same homomorphism $H^2(Q;M)\to
H^2(Q;A)$. This proves the last assertion.

By {prf:ref}`prop-lifting-epimorphisms`(3) and the first paragraph there is a surjective $\psi$ with $\pi\circ\psi=\varphi$ if and only if
there is a matrix $T_0\in M_{r,n}(\mathbb{Z})$ for which $g_{T_0}$ is surjective and $(g_{T_0}\circ\eta)_*[\alpha]=[\beta]$. If $r=0$, then
$A=0$, and the only homomorphism $L\to A$ has both properties. Let $r\geq1$. If $r>n$, there is no surjective homomorphism from $L$ onto
$A$, because $\mathbb{Q}^n$ has no linear map onto $\mathbb{Q}^r$. Let $1\leq r\leq n$. If $T_0$ is as described, then its residue $T$
modulo $m$ has the property (a) by {prf:ref}`prop-lifting-surjective-matrices`, and it has the property (b). Conversely, let $T$ have the
properties (a) and (b). By {prf:ref}`prop-lifting-surjective-matrices` there is a matrix $T_1$ with the residue $T$ for which $g_{T_1}$ is
surjective, and $(g_{T_1}\circ\eta)_*[\alpha]=[\beta]$ by the assertion that has been proved.

(2) The group $H=G(\mathcal{P}_2)$ is virtually abelian by the equivalence of (a) and (e) in {prf:ref}`prop-finite-index-centre-embedding`.
So the algorithm of {prf:ref}`prop-extension-from-presentation` halts on $\mathcal{P}_2$ and gives extension data $(Q,\rho,\beta)$. They
belong to a normal subgroup of finite index in $H$ that is a free abelian group of finite rank. By the same equivalence this subgroup is
contained in the centre of $H$, so by the formula for $\rho(q)$ in {prf:ref}`prop-groups-of-extension-data`(2) every $\rho(q)$ is the
identity matrix. The surjective homomorphisms $\varphi$ are listed by {prf:ref}`prop-finite-quotients-enumerated`, and $M$ and $\alpha$ are
computed by {prf:ref}`prop-kernel-lattice`(3). The group $S$ is generated by the finitely many elements $qx-x$ in which $x$ runs through a
basis of $M$. By {prf:ref}`lem-integral-linear-algebra`(3) one computes the rank $l$ of $S$ and a basis of $M$ whose first $l$ elements form
a basis of $S^{\mathrm{sat}}$. The images of the other elements are a basis of $L$, and this gives the matrix of $\eta$. The property (a) is
a finite computation. The property (b) is decided for one matrix $T_0$ by {prf:ref}`prop-cohomology-lattice-computable`(3).
:::

By {prf:ref}`prop-finite-index-centre-embedding` the finitely generated groups whose centre has finite index are, up to isomorphism, the
finitely generated subgroups of the products of an abelian and a finite group. They include the finitely generated abelian groups and their
products with finite groups. In {prf:ref}`ex-class-condition`(2) we have $r=n=1$ and $m=5$. The property (b) holds only for the residue
class of $2$, and this class does not have the property (a).

(sec-generating-solutions)=
## Equations whose solutions generate the group

A homomorphism from a group with $k$ generators to $H$ is a solution in $H^k$ of the equations that the relators define, and it is
surjective if and only if the entries of the solution generate $H$. This section treats arbitrary equations and inequations, also with
coefficients from $H$, and asks for solutions for which the values of given words generate $H$.

:::{prf:definition} Equations over a group
:label: def-equations-over-group

Let $H$ be a group, let $k\geq0$, and let $z_1,\dots,z_k$ be different symbols that are not elements of $H$. They are called *variables*.

1. A *mixed word* over $H$ in the variables $z_1,\dots,z_k$ is a finite sequence $v=u_1u_2\cdots u_n$ with $n\geq0$, in which every $u_i$ is
   an element of $H$, or one of the symbols $z_j$ and $z_j^{-1}$ with $1\leq j\leq k$. Let $\widehat{H}$ be a group that contains $H$ as a
   subgroup, and let $h=(h_1,\dots,h_k)\in\widehat{H}^k$. The *value* $v(h)\in\widehat{H}$ is the product that arises when every $z_j$ is
   replaced by $h_j$ and every $z_j^{-1}$ by $h_j^{-1}$. The value of the empty mixed word is $1$.
1. Let $v$ be a mixed word over $H$. A tuple $h\in H^k$ is a *solution* of the *equation* $v=1$ if $v(h)=1$, and it is a solution of the
   *inequation* $v\neq1$ if $v(h)\neq1$.
:::

An equation $v=h$ with $h\in H$ is the equation $vh^{-1}=1$, where $vh^{-1}$ is the mixed word $v$ with the letter $h^{-1}\in H$ added at
its end.

Let $H=A\times_\beta Q$. If the second components of the entries of $h\in H^k$ are fixed, then the first component of $v(h)$ depends on the
first components of $h_1,\dots,h_k$ by an affine map. The next lemma describes this map. It evaluates the word at generic elements, whose
first components are free generators of a module.

:::{prf:lemma} Coordinates of the values of words
:label: lem-formal-coordinates-of-words

Let $Q$ be a finite group, let $A$ be a $\mathbb{Z}Q$-module, let $\beta$ be a normalised $2$-cocycle of $Q$ with values in $A$, and let
$H=A\times_\beta Q$. Let $k\geq0$ and $\sigma=(\sigma_1,\dots,\sigma_k)\in Q^k$. Let

$$
L=A\oplus(\mathbb{Z}Q)^k,
$$

and let $\varepsilon_i\in L$ be the element whose component in the $i$-th summand $\mathbb{Z}Q$ is the identity of this ring and whose other
components are $0$. We regard $A$ as a submodule of $L$ and $\beta$ as a normalised $2$-cocycle with values in $L$. Then $H$ is a subgroup
of $\widehat{H}=L\times_\beta Q$. For a mixed word $v$ over $H$ in $k$ variables let

$$
(\xi_v,q_v)=v\bigl((\varepsilon_1,\sigma_1),\dots,(\varepsilon_k,\sigma_k)\bigr)\in\widehat{H}.
$$

1. For every tuple $h=((y_1,\sigma_1),\dots,(y_k,\sigma_k))\in H^k$ there is exactly one homomorphism $F_h\colon L\to A$ of
   $\mathbb{Z}Q$-modules with $F_h(a)=a$ for $a\in A$ and $F_h(\varepsilon_i)=y_i$ for $1\leq i\leq k$. In this way the tuples in $H^k$ with
   the second components $\sigma_1,\dots,\sigma_k$ correspond bijectively to the homomorphisms $F\colon L\to A$ of $\mathbb{Z}Q$-modules
   with $F(a)=a$ for $a\in A$. For every mixed word $v$ over $H$ in $k$ variables we have

   $$
   v(h)=(F_h(\xi_v),\,q_v).
   $$
1. Let $w_1,\dots,w_t$, with $t\geq0$, be mixed words over $H$ in $k$ variables, and let $\widehat{W}$ be the subgroup of $\widehat{H}$ that
   is generated by the elements $(\xi_{w_j},q_{w_j})$. Let $P$ be the subgroup of $Q$ that is generated by the elements $q_{w_j}$, and let
   $M=\{x\in L:(x,1)\in\widehat{W}\}$. Let $h$ be a tuple as in (1), and let $W$ be the subgroup of $H$ that is generated by
   $w_1(h),\dots,w_t(h)$. Then the projection of $W$ to $Q$ is $P$, and $\{a\in A:(a,1)\in W\}=F_h(M)$. In particular, $W=H$ if and only if
   $P=Q$ and $F_h(M)=A$.
1. In the situation of (2) choose for every $p\in P$ an element $x(p)\in L$ with $(x(p),p)\in\widehat{W}$, where $x(1)=0$. The abelian group
   $M$ is generated by the elements

   $$
   x(p)+p\,\xi_{w_j}+\beta(p,q_{w_j})-x(p\,q_{w_j})\qquad(p\in P,\ 1\leq j\leq t).
   $$

   If $P=Q$, then $M$ is a $\mathbb{Z}Q$-submodule of $L$.
:::

:::{prf:proof}
The identities of a normalised $2$-cocycle hold for $\beta$ also as a function with values in $L$, because $A$ is a submodule of $L$. The
subset $A\times Q$ of $\widehat{H}$ is closed under the multiplication and the inverses of $\widehat{H}$, and the multiplication on it is
that of $H$.

(1) The module $L$ is the direct sum of $A$ and of the free $\mathbb{Z}Q$-module with the basis $\varepsilon_1,\dots,\varepsilon_k$. So a
homomorphism $L\to A$ is determined by its restriction to $A$ and by its values at the elements $\varepsilon_i$, and both can be prescribed.
This proves the existence and the uniqueness of $F_h$, and the bijection. The map

$$
\widehat{F}\colon\widehat{H}\to H,\qquad\widehat{F}(x,q)=(F_h(x),q),
$$

is a homomorphism, because $F_h(x+qy+\beta(q,t))=F_h(x)+qF_h(y)+\beta(q,t)$ for $x,y\in L$ and $q,t\in Q$. It fixes the elements of $H$, and
it maps $(\varepsilon_i,\sigma_i)$ to $h_i=(y_i,\sigma_i)$. So it maps the value of a mixed word $v$ at the tuple of the elements
$(\varepsilon_i,\sigma_i)$ to $v(h)$, that is, $v(h)=\widehat{F}(\xi_v,q_v)=(F_h(\xi_v),q_v)$.

(2) By (1) the group $W$ is generated by the elements $\widehat{F}(\xi_{w_j},q_{w_j})$, so $W=\widehat{F}(\widehat{W})$. The projection of
$W$ to $Q$ is generated by the elements $q_{w_j}$, so it is $P$. If $x\in M$, then $(F_h(x),1)=\widehat{F}(x,1)\in W$. Conversely, let
$(a,1)\in W$. Then $(a,1)=\widehat{F}(x,q)$ for some $(x,q)\in\widehat{W}$. It follows that $q=1$, $x\in M$, and $a=F_h(x)$. If $W=H$, then
$P=Q$ and $F_h(M)=A$. Conversely, let $P=Q$ and $F_h(M)=A$, and let $(a,q)\in H$. There is an element $(a',q)$ in $W$, and $(a-a',1)\in W$.
So $(a,q)=(a-a',1)(a',q)\in W$.

(3) This is {prf:ref}`prop-subgroup-coordinates`(5) and (1) for the subgroup $\widehat{W}$ of $\widehat{H}=L\times_\beta Q$: the group
$\{x\in L:(x,1)\in\widehat{W}\}$ is a $\mathbb{Z}P$-submodule of $L$, and it is generated by the stated elements.
:::

:::{prf:example} Generating pairs of the infinite dihedral group
:label: ex-generating-pairs

Let the generator $t$ of $C_2$ act on $\mathbb{Z}$ by $-1$, and let $H=\mathbb{Z}\rtimes C_2$ be the infinite dihedral group, so $\beta=0$.
For which elements $h_1$ of $H$ is there an element $h_2$ such that $h_1$ and $h_2$ generate $H$?

If $h_1=(n,t)$, one can take $h_2=(1,1)$, because then $(-n,1)h_1=(0,t)$ is in the group that is generated by $h_1$ and $h_2$. Let
$h_1=(n,1)$. Then the second component of $h_2$ has to be $t$, since otherwise the projection of the generated group to $C_2$ is trivial. We
apply {prf:ref}`lem-formal-coordinates-of-words` to $\sigma=(1,t)$ and to the words $w_1=z_1$ and $w_2=z_2$. Here $P=C_2$, and we can take
$x(1)=0$ and $x(t)=\varepsilon_2$. The four elements in item (3) of the lemma are

$$
\varepsilon_1,\qquad\varepsilon_2-x(t)=0,\qquad x(t)+t\varepsilon_1-x(t)=t\varepsilon_1,\qquad x(t)+t\varepsilon_2=(1+t)\varepsilon_2.
$$

For $h=((n,1),(y,t))$ the map $F_h$ has the values $n$, $0$, $-n$, and $y-y=0$ at these elements. So $F_h(M)=n\mathbb{Z}$, and $h_1$ and
$h_2$ generate $H$ if and only if $n=\pm1$, whatever the integer $y$ is.
:::

:::{prf:theorem} Solutions that generate a virtually abelian group
:label: thm-equations-generating-solution

1. There is an algorithm for the following task. The input consists of

   - extension data $(Q,\rho,\beta)$ of a rank $r$ with the group $H=\mathbb{Z}^r\times_\beta Q$;
   - an integer $k\geq0$ and three finite lists of mixed words over $H$ in the variables $z_1,\dots,z_k$, namely $v_1,\dots,v_c$ and
     $v'_1,\dots,v'_d$ and $w_1,\dots,w_t$, with $c,d,t\geq0$;
   - a finite group $D$, a homomorphism $\theta\colon H\to D$, and a subset $\Theta\subseteq D^k$;
   - for every $\sigma\in Q^k$ a polynomial $R_\sigma$ with rational coefficients in $rk$ variables.

   The algorithm decides whether there is a tuple $h=(h_1,\dots,h_k)\in H^k$, with $h_i=(y_i,\sigma_i)$, that has the following properties,
   and it computes one if there is.

   - (a) $v_i(h)=1$ for $1\leq i\leq c$, and $v'_j(h)\neq1$ for $1\leq j\leq d$.
   - (b) The elements $w_1(h),\dots,w_t(h)$ generate $H$.
   - (c) $(\theta(h_1),\dots,\theta(h_k))\in\Theta$.
   - (d) $R_\sigma(y_1,\dots,y_k)\neq0$ for $\sigma=(\sigma_1,\dots,\sigma_k)$, where the variables of $R_\sigma$ are the $rk$ entries of
     the vectors $y_1,\dots,y_k$.
1. There is an algorithm for the following task. The input consists of a finite presentation $\mathcal{P}$ of a group $H=G(\mathcal{P})$, of
   lists of mixed words as in (1), in which the elements of $H$ are given by words in the generators of $\mathcal{P}$, and of $D$, $\theta$,
   and $\Theta$ as in (1). Under the assumption that $H$ is virtually abelian, the algorithm decides whether there is a tuple $h\in H^k$
   with the properties (a), (b), and (c), and it computes words that represent the entries of such a tuple if there is one.
:::

:::{prf:proof}
(1) Let $A=\mathbb{Z}^r$ and $m=|Q|$. The algorithm treats the finitely many tuples $\sigma\in Q^k$ one after the other and looks for
solutions $h$ with the second components $\sigma_1,\dots,\sigma_k$. Let $\sigma$ be fixed. Let $L$ and $\widehat{H}$ be as in
{prf:ref}`lem-formal-coordinates-of-words`. The standard basis $e_1,\dots,e_r$ of $A$ and the elements $q\varepsilon_i$ with $q\in Q$ and
$1\leq i\leq k$ form a basis of $L$. So $L$ is a $Q$-lattice of rank $r+km$, whose matrices in this basis are computed from $\rho$ and the
multiplication table of $Q$. The algorithm computes $(\xi_v,q_v)$ for all words $v$ in the three lists by multiplications and inversions in
$\widehat{H}$. By {prf:ref}`lem-formal-coordinates-of-words`(1) the second component of $v(h)$ is $q_v$ for every tuple $h$ that is
considered. So if $q_{v_i}\neq1$ for some $i$, or if the elements $q_{w_1},\dots,q_{w_t}$ do not generate $Q$, then there is no solution
with the second components $\sigma_1,\dots,\sigma_k$. Suppose from now on that $q_{v_i}=1$ for all $i$ and that the elements $q_{w_j}$
generate $Q$.

*The sublattice.* Let $\widehat{W}$ and $M$ be as in {prf:ref}`lem-formal-coordinates-of-words`(2). The projection of $\widehat{W}$ to $Q$
is $Q$. So for every $p\in Q$ the algorithm finds an element $(x(p),p)$ of $\widehat{W}$ by forming products of the elements
$(\xi_{w_j},q_{w_j})$ and their inverses, where $x(1)=0$ is given by the empty product. By item (3) of the lemma $M$ is a sublattice of $L$,
and the algorithm obtains a finite set of generators of $M$.

*The finite condition.* Let $u=|D|$. For $a\in A$ we have $\theta(ua,1)=\theta(a,1)^u=1$ by {prf:ref}`thm-lagrange`(3). Hence
$\theta(y+ua,q)=\theta((ua,1)(y,q))=\theta(y,q)$ for all $(y,q)\in H$. For a matrix $T\in M_{r,r+km}(\mathbb{Z}/u\mathbb{Z})$ let $T_0$ be
an integral matrix with the residue $T$, regarded as a homomorphism $L\to A$ of abelian groups. The elements $T_0(\varepsilon_i)$ are
determined by $T$ up to elements of $uA$. So the tuple $(\theta(T_0(\varepsilon_1),\sigma_1),\dots,\theta(T_0(\varepsilon_k),\sigma_k))\in
D^k$ depends only on $T$. Let $\Pi$ be the finite set of the matrices $T$ for which it belongs to $\Theta$. The algorithm computes $\Pi$.

*The polynomial.* Let $J$ be the set of the indices $j$ with $q_{v'_j}=1$. For a homomorphism $F\colon L\to A$ let

$$
N(F)=R_\sigma\bigl(F(\varepsilon_1),\dots,F(\varepsilon_k)\bigr)\cdot\prod_{j\in J}\bigl|F(\xi_{v'_j})\bigr|^2,
$$

where $|y|^2=y_1^2+\dots+y_r^2$ for $y\in\mathbb{Z}^r$. This is a polynomial with rational coefficients in the entries of the matrix of $F$,
and the algorithm computes it.

*The reduction.* By {prf:ref}`lem-formal-coordinates-of-words`(1) the tuples $h\in H^k$ with the second components $\sigma_1,\dots,\sigma_k$
correspond to the $Q$-maps $F\colon L\to A$ with $F(e_i)=e_i$ for $1\leq i\leq r$, where $h_i=(F(\varepsilon_i),\sigma_i)$. Since
$q_{v_i}=1$, the equation $v_i(h)=1$ means that $F(\xi_{v_i})=0$. The inequation $v'_j(h)\neq1$ holds for $j\notin J$, and for $j\in J$ it
means that $F(\xi_{v'_j})\neq0$. By item (2) of the lemma the property (b) means that $F(M)=A$. The property (c) means that the residue
modulo $u$ of the matrix of $F$ belongs to $\Pi$. So $h$ has the properties (a) to (d) if and only if

$$
\begin{gathered}
F(e_i)=e_i\quad(1\leq i\leq r),\qquad F(\xi_{v_i})=0\quad(1\leq i\leq c),\\
F(M)=A,\qquad F\bmod u\in\Pi,\qquad N(F)\neq0,
\end{gathered}
$$

where $F\bmod u$ is the residue of the matrix of $F$. By {prf:ref}`thm-designated-generation-lattices`, with the integer $b=0$ there, the
algorithm decides whether there is such a $Q$-map $F$, and it computes one if there is. Then it computes $h_i=(F(\varepsilon_i),\sigma_i)$.
If there is no such $F$ for any $\sigma$, there is no solution.

(2) The algorithm of {prf:ref}`prop-extension-from-presentation` halts on $\mathcal{P}$. It gives extension data for $H$ with an isomorphism
from their group to $H$ that is given by words, and it computes the pairs $(y,q)$ that belong to the coefficients of the mixed words. By
evaluating words in $D$ one obtains the values of $\theta$ at the generators $(e_i,1)$ and $(0,q)$. So (1), with $R_\sigma=1$ for all
$\sigma$, decides the question, and the isomorphism translates the entries of a solution into words.
:::

The proof uses {prf:ref}`thm-designated-generation-lattices`, so it rests on the theorems on arithmetic groups that are stated without proof
on the page on integral matrix groups ({prf:ref}`thm-grunewald-segal-orbits` and {prf:ref}`thm-grunewald-segal-generators`). This also holds
for the results of the next section. If the list $w_1,\dots,w_t$ is empty, the property (b) says that $H$ is the trivial group. The property
(b) can be made void: if $w_1,\dots,w_t$ are elements of $H$ that generate $H$, regarded as mixed words without variables, then every tuple
has the property (b). So the theorem also decides whether there is a tuple with the properties (a), (c), and (d).

(sec-epimorphisms-prescribed-values)=
## Epimorphisms with prescribed values

The next theorem is a special case of {prf:ref}`thm-equations-generating-solution`, in which the relators of a finite presentation are among
the equations and the variables are the designated words.

:::{prf:theorem} Epimorphisms with inequations and polynomial conditions
:label: thm-epimorphism-inequations

There is an algorithm for the following task. The input consists of

- a finite presentation $\mathcal{P}$ with the generators $x_1,\dots,x_k$ and extension data $(Q,\rho,\beta)$ of a rank $r$ with the group
  $H=\mathbb{Z}^r\times_\beta Q$;
- words $w_1,\dots,w_c$ and $w'_1,\dots,w'_d$ in the generators of $\mathcal{P}$ and elements $h_1,\dots,h_c$ and $h'_1,\dots,h'_d$ of $H$,
  with $c,d\geq0$;
- a finite group $D$, a homomorphism $\theta\colon H\to D$, and a subset $\Theta\subseteq D^k$;
- for every $\sigma\in Q^k$ a polynomial $R_\sigma$ with rational coefficients in $rk$ variables.

The algorithm decides whether there is a surjective homomorphism $\psi\colon G(\mathcal{P})\to H$, with $\psi(x_i)=(y_i,\sigma_i)$ for
$1\leq i\leq k$, that has the following properties, where the words $w_i$ and $w'_j$ stand for the elements of $G(\mathcal{P})$ that they
represent:

1. $\psi(w_i)=h_i$ for $1\leq i\leq c$;
1. $\psi(w'_j)\neq h'_j$ for $1\leq j\leq d$;
1. $(\theta(\psi(x_1)),\dots,\theta(\psi(x_k)))\in\Theta$;
1. $R_\sigma(y_1,\dots,y_k)\neq0$ for $\sigma=(\sigma_1,\dots,\sigma_k)$.

It computes the images $\psi(x_1),\dots,\psi(x_k)$ under such a homomorphism if there is one.
:::

:::{prf:proof}
Words in $x_1,\dots,x_k$ become mixed words over $H$ when $x_i$ is replaced by the variable $z_i$. Let $r_1,\dots,r_l$ be the relators of
$\mathcal{P}$. By {prf:ref}`thm-von-dyck` the homomorphisms $\psi\colon G(\mathcal{P})\to H$ correspond to the tuples $g=(g_1,\dots,g_k)\in
H^k$ with $r_i(g)=1$ for $1\leq i\leq l$, where $\psi(x_i)=g_i$. For every word $w$ in the generators of $\mathcal{P}$ we have
$\psi(w)=w(g)$. The homomorphism $\psi$ is surjective if and only if $g_1,\dots,g_k$ generate $H$. So
{prf:ref}`thm-equations-generating-solution`(1) gives the assertion, if it is applied to the equations $r_i=1$ and $w_ih_i^{-1}=1$, to the
inequations $w'_j(h'_j)^{-1}\neq1$, to the designated words $z_1,\dots,z_k$, and to $\theta$, $\Theta$, and the polynomials $R_\sigma$.
:::

If the target is given by a finite presentation, no coordinates are given, and the polynomial condition has no meaning until extension data
have been chosen. The other conditions keep their meaning.

:::{prf:theorem} Epimorphisms with prescribed values of words
:label: thm-epimorphism-word-values

There is an algorithm for the following task. The input consists of

- finite presentations $\mathcal{P}_1$ and $\mathcal{P}_2$, where $\mathcal{P}_1$ has the generators $x_1,\dots,x_k$;
- words $w_1,\dots,w_c$ and $w'_1,\dots,w'_d$ in the generators of $\mathcal{P}_1$ and words $h_1,\dots,h_c$ and $h'_1,\dots,h'_d$ in the
  generators of $\mathcal{P}_2$, with $c,d\geq0$;
- a finite group $D$, a homomorphism $\theta\colon G(\mathcal{P}_2)\to D$, and a subset $\Theta\subseteq D^k$.

Under the assumption that $G(\mathcal{P}_2)$ is virtually abelian, the algorithm decides whether there is a surjective homomorphism
$\psi\colon G(\mathcal{P}_1)\to G(\mathcal{P}_2)$ with $\psi(w_i)=h_i$ for $1\leq i\leq c$, with $\psi(w'_j)\neq h'_j$ for $1\leq j\leq d$,
and with $(\theta(\psi(x_1)),\dots,\theta(\psi(x_k)))\in\Theta$, where all words stand for the elements that they represent. If there is
one, the algorithm computes words that represent the images of the generators under such a homomorphism.
:::

:::{prf:proof}
The algorithm of {prf:ref}`prop-extension-from-presentation` halts on $\mathcal{P}_2$. It gives extension data for $G(\mathcal{P}_2)$ with
an isomorphism from their group to $G(\mathcal{P}_2)$ that is given by words, and it computes the pairs $(y,q)$ that correspond to the
elements $h_i$ and $h'_j$. The values of $\theta$ at the generators $(e_i,1)$ and $(0,q)$ are obtained by evaluating words in $D$. Then
{prf:ref}`thm-epimorphism-inequations`, with $R_\sigma=1$ for all $\sigma$, decides the question, and the isomorphism translates the images
of the generators into words.
:::

:::{prf:remark} Conditions given by subgroups of finite index
:label: rem-finite-index-conditions

The condition with $\theta$ and $\Theta$ includes conditions on the cosets of finitely many subgroups of finite index. Let $H$ be a group,
let $U_1,\dots,U_l$ be subgroups of finite index in $H$, let $g_1,\dots,g_l\in H$, and let $u_1,\dots,u_l$ be words in $x_1,\dots,x_k$. The
group $H$ acts on the finite set $X$ that is the disjoint union of the sets $H/U_1,\dots,H/U_l$. Let $D$ be the group of the permutations of
$X$, and let $\theta\colon H\to D$ be the action. An element of $\ker\theta$ fixes the coset $U_i$, so $\ker\theta\subseteq U_i$ for all
$i$. Therefore an element $h\in H$ belongs to $g_iU_i$ if and only if $\theta(h)\in\theta(g_i)\theta(U_i)$. For a homomorphism $\psi$ from
$G(\mathcal{P})$ to $H$ we have $\theta(\psi(u_i))=u_i(\theta(\psi(x_1)),\dots,\theta(\psi(x_k)))$. So every Boolean combination of the
conditions $\psi(u_i)\in g_iU_i$ is a condition on the tuple $(\theta(\psi(x_1)),\dots,\theta(\psi(x_k)))$ in $D^k$. In the same way,
conditions for several homomorphisms $\theta_1,\dots,\theta_l$ from $H$ to finite groups $D_1,\dots,D_l$ are conditions for the homomorphism
$(\theta_1,\dots,\theta_l)$ from $H$ to $D_1\times\dots\times D_l$.
:::

:::{prf:corollary} Isomorphisms with prescribed values
:label: cor-isomorphism-virtually-abelian

There is an algorithm for the following task. The input consists of finite presentations $\mathcal{P}_1$ and $\mathcal{P}_2$, of words
$u_1,\dots,u_l$ in the generators of $\mathcal{P}_1$, and of words $v_1,\dots,v_l$ in the generators of $\mathcal{P}_2$, with $l\geq0$.
Under the assumption that $G(\mathcal{P}_1)$ and $G(\mathcal{P}_2)$ are virtually abelian, the algorithm decides whether there is an
isomorphism $\psi\colon G(\mathcal{P}_1)\to G(\mathcal{P}_2)$ that maps the element represented by $u_i$ to the element represented by $v_i$
for $1\leq i\leq l$. If there is one, the algorithm computes words that represent the images of the generators under such an isomorphism.

In particular, for $l=0$ the algorithm decides whether two finitely presented virtually abelian groups are isomorphic. For
$\mathcal{P}_1=\mathcal{P}_2$ it decides whether an automorphism of the group maps one finite sequence of elements to another one.
:::

:::{prf:proof}
Let $G_i=G(\mathcal{P}_i)$. By {prf:ref}`thm-epimorphism-virtually-abelian`(2) the algorithm decides whether there is a surjective
homomorphism $G_2\to G_1$. If there is none, then $G_1$ and $G_2$ are not isomorphic. If there is one, then every surjective homomorphism
$G_1\to G_2$ is an isomorphism by {prf:ref}`cor-virtually-abelian-permanence`(2), because $G_2$ is a finitely generated virtually abelian
group. So there is an isomorphism with the required values if and only if there is a surjective homomorphism $G_1\to G_2$ with these values.
By {prf:ref}`thm-epimorphism-word-values`, without inequations and with the trivial group $D$ and $\Theta=D^k$, the algorithm decides this
and computes words for the images.
:::

% history

A theorem of Remeslennikov from 1979 says that no algorithm decides from finite presentations whether one nilpotent group is a homomorphic
image of another one {cite:p}`Remeslennikov1979`, (Example 1.2, p. 61 of {cite}`FriedlLoeh2021`). This theorem and the extent of its
published proof are discussed on the page on decision problems ([](#sec-decision-problems-for-groups)). In 2021 Friedl and Löh asked whether
the epimorphism problem is decidable when the target is virtually abelian (Question 1.3, p. 62 of {cite}`FriedlLoeh2021`). They proved this
for virtually cyclic targets and for products of a finitely generated abelian group and a finite group (Theorem 1.4, p. 62 of
{cite}`FriedlLoeh2021`), and they asked the same question for the subgroups of such products (Question 1.6, p. 62 of
{cite}`FriedlLoeh2021`). They lifted homomorphisms from a finite quotient by solving linear equations over the integers under a condition on
the group that certain columns of the solution generate, and they recalled that by work of Remeslennikov no algorithm solves such problems
in general (Question 4.1, p. 69 of {cite}`FriedlLoeh2021`). Because of the similarity with the case of nilpotent groups they conjectured
that the problem is undecidable for the class of all finitely generated virtually abelian groups (Conjecture 1.5, p. 62 of
{cite}`FriedlLoeh2021`).

Elder, Shen, and Weiß showed in a preprint of 2025, which was revised in 2026, that the problem is NP-complete for virtually cyclic targets
and for semidirect products of a finitely generated free abelian group and a finite group that acts by $\pm1$ (Theorem A, p. 1 of
{cite}`ElderShenWeiss2025`). They express epimorphisms by equations over a group and ask for a solution in which the values of certain
variables generate the group (p. 4 of {cite}`ElderShenWeiss2025`). The revised version repeats the conjecture of Friedl and Löh as an open
one (Conjecture 8.1, p. 26 of {cite}`ElderShenWeiss2025`).

Equations over virtually abelian groups were also studied without the requirement that certain values generate the group. Ciobanu, Holt, and
Rees showed in a paper of 2020 that systems of equations and inequations with recognisable constraints, which are conditions on cosets of a
subgroup of finite index, are decidable in virtually abelian groups (Proposition 2.2(ii) of {cite}`CiobanuHoltRees2020`). Levine showed that
the solutions of systems of equations with rational constraints in a virtually abelian group can be described by a formal language, an EDT0L
language, which is computed in nondeterministic quadratic space (Theorem B of {cite}`Levine2023`). The isomorphism problem was solved by
Segal in 1990 for the larger class of the polycyclic-by-finite groups {cite:p}`Segal1990`. According to the review of the paper in zbMATH
(Zbl 0674.20020), the algorithm also decides whether an automorphism of such a group maps given elements and subgroups to given ones, and it
reduces the problem to one about orbits of arithmetic groups.

{prf:ref}`thm-epimorphism-virtually-abelian`, which answers the question of Friedl and Löh and shows that their conjecture is false, is due
to Lupini (Theorem 1.1, p. 3 of {cite}`LupiniEpimorphism2026`). It comes from a preprint that has not been refereed. The proof there and
here rests on the algorithm of Grunewald and Segal for orbits of arithmetic groups ({prf:ref}`thm-grunewald-segal-orbits`).
{prf:ref}`prop-lifting-epimorphisms`, {prf:ref}`cor-epimorphism-finite-index-centre`, and {prf:ref}`thm-equations-generating-solution`,
{prf:ref}`thm-epimorphism-inequations`, and {prf:ref}`thm-epimorphism-word-values` come from the same preprint (Proposition 2.1, Corollary
1.2, and Theorems 5.5, 5.3, and 5.1 of {cite}`LupiniEpimorphism2026`). {prf:ref}`cor-epimorphism-finite-index-centre` answers the question
about the subgroups of products. The proof of {prf:ref}`cor-isomorphism-virtually-abelian` by surjective homomorphisms in both directions is
taken from the preprint too, which states the result for groups that are given by extension data and studies its complexity (Theorem 11.15,
pp. 62–63 of {cite}`LupiniEpimorphism2026`).

The proofs on this page differ from those of the preprint in the following points. The preprint proves its Theorems 5.1 and 5.3 by a
description of the cochains that belong to a lattice map with prescribed values (Section 5, pp. 18–23 of {cite}`LupiniEpimorphism2026`).
Here these theorems are special cases of {prf:ref}`thm-equations-generating-solution`. The proof of that theorem follows the preprint, but
it evaluates the words in the group $L\times_\beta Q$ of {prf:ref}`lem-formal-coordinates-of-words` and takes the generators of $M$ from
{prf:ref}`prop-subgroup-coordinates`. In {prf:ref}`cor-epimorphism-finite-index-centre` the matrices are taken modulo $|Q|$, where the
preprint uses $2|Q|$. Items (2) and (3) of {prf:ref}`ex-class-condition` and {prf:ref}`ex-generating-pairs` have been added.

% formalisation-note

In Lean, Tau Ceti treats extensions with abelian kernel by factor sets in the directory `TauCeti/GroupTheory/GroupExtension`. The file
`Basic.lean` proves that a homomorphism of extensions over the identity of the quotient is surjective if its restriction to the kernels is
surjective. The files `FactorSetOfSection.lean` and `Cohomology/Map.lean` construct, for an equivariant map $f$ of the kernels, the
homomorphism to the group of the factor set that arises by applying $f$, and they show that its class is the image of the original class.
These are the general parts of {prf:ref}`prop-lifting-epimorphisms`. Mathlib defines in `Mathlib/RepresentationTheory/Coinvariants.lean` the
largest quotient of a representation on which the group acts trivially. Its quotient by the torsion subgroup is the group $L$ of
{prf:ref}`cor-epimorphism-finite-index-centre`. The lattice of a homomorphism onto a finite group, equations over groups, and the algorithms
of this page are not covered by the linked declarations.
