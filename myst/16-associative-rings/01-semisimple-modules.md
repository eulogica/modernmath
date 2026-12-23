(sec-semisimple-modules)=
# Simple and semisimple modules

Modules are the representations of a ring, and the simple modules are the
irreducible ones. A module is semisimple when every submodule has a
complement; equivalently, when it is a sum of simple submodules. Schur's lemma
says that the endomorphisms of a simple module form a division ring, which is
where division rings enter the structure theory of rings. Chain conditions on
submodules replace the finite dimension of vector spaces.

:::{prf:definition} Simple and semisimple modules
:label: def-semisimple-module

Let $R$ be a ring. A left $R$-module $M$ is *simple*, or
*irreducible*, if $M\neq0$ and $0$ and $M$ are its only submodules; it is
*semisimple*, or *completely reducible*, if every submodule of $M$
is a direct summand of $M$. The zero module
is semisimple but not simple.
:::

:::{prf:proposition}
:label: prop-semisimple-module

Submodules and quotients of a semisimple module are semisimple, and every
non-zero semisimple module has a simple submodule. For a left $R$-module $M$ the
following are equivalent:

1. $M$ is semisimple;
1. $M$ is the direct sum of a family of simple submodules;
1. $M$ is the sum of a family of simple submodules.
:::

:::{prf:proof}
If $M$ is semisimple and $m\neq0$, it suffices to find a simple submodule of
$Rm$, which is semisimple. By Zorn's lemma there is a submodule $N$ of $Rm$
maximal with $m\notin N$; write $Rm=N\oplus N'$. If $N''\subseteq N'$ is
non-zero, then $N\oplus N''$ contains $m$ by maximality, so it is $Rm$ and
$N''=N'$; thus $N'$ is simple. For (1)$\Rightarrow$(3), let $M_1$ be the sum
of the simple submodules of $M$ and write $M=M_1\oplus M_2$: a simple
submodule of $M_2$ would lie in $M_1$, so $M_2=0$. For (3)$\Rightarrow$(1),
let $M=\sum_{i\in I}M_i$ with $M_i$ simple, and let $N$ be a submodule. By
Zorn's lemma choose $J\subseteq I$ maximal such that the sum of the $M_j$,
$j\in J$, is direct and meets $N$ only in $0$, and put
$M'=N\oplus\bigoplus_{j\in J}M_j$. If some $M_i$ were not contained in $M'$,
then $M'\cap M_i=0$ by simplicity and $J\cup\{i\}$ would contradict the
maximality of $J$; so $M'=M$ and $N$ is a direct summand. The same argument
with $N=0$ gives (3)$\Rightarrow$(2), and (2)$\Rightarrow$(3) is clear.
:::

:::{prf:example}
:label: ex-vector-spaces-semisimple

Let $D$ be a division ring. Its left modules are the left vector spaces over
$D$, and every short exact sequence of vector spaces splits, so every left
$D$-module is semisimple. The simple left $D$-modules
are the one-dimensional ones.
:::

:::{prf:theorem} Schur's lemma
:label: thm-schur

If $V$ is a simple left module over a ring $R$, then its endomorphism ring
$\mathrm{End}({}_RV)$ is a division ring.
:::

:::{prf:proof}
If $f\neq0$ is an endomorphism of $V$, then its image is a non-zero
submodule and its kernel a proper submodule of $V$, so $f$ is surjective and
injective, hence invertible. The same argument shows
that every non-zero homomorphism between two simple modules is an
isomorphism.
:::

:::{prf:remark}
:label: rem-endomorphisms-right

Endomorphisms of a left module are written here on the right of
their arguments and composed accordingly. A left
$R$-module $V$ is then an $(R,E)$-bimodule for $E=\mathrm{End}({}_RV)$, and for
a simple module $V$ it is a right vector space over the division ring $E$.
With this convention the endomorphisms of the left regular module ${}_RR$ are
the right multiplications by elements of $R$, and $\mathrm{End}({}_RR)\cong R$.
:::

:::{prf:definition} Chain conditions
:label: def-chain-conditions

A family of subsets of a set satisfies the *ascending chain condition*
(ACC) if it contains no infinite strictly ascending chain, equivalently if
every non-empty subfamily has a maximal member; the *descending chain
condition* (DCC) is defined in the same way. A module
is *noetherian* (resp. *artinian*) if its submodules satisfy ACC
(resp. DCC). A ring $R$ is *left noetherian* (resp. *left
artinian*) if the left module ${}_RR$ is noetherian (resp. artinian), that is,
if its left ideals satisfy ACC (resp. DCC); right noetherian and right
artinian rings are defined with right ideals, and a ring is *noetherian*
(resp. *artinian*) if it is both left and right noetherian (resp.
artinian). A *composition series* of a module
$M$ is a finite chain $0=M_0\subsetneq M_1\subsetneq\dots\subsetneq M_n=M$ of
submodules whose factors $M_i/M_{i-1}$ are simple; by the Jordan–Hölder
theorem, any two composition series of $M$ have the
same factors up to order and isomorphism.
:::

:::{prf:proposition}
:label: prop-chain-conditions

Let $M$ be a module over a ring $R$.

1. $M$ is noetherian if and only if every submodule of $M$ is finitely
   generated.
1. $M$ is both noetherian and artinian if and only if it has a composition
   series.
1. If $N$ is a submodule of $M$, then $M$ is noetherian (resp. artinian)
   if and only if $N$ and $M/N$ are.
1. If $R$ is left noetherian (resp. left artinian) and $M$ is a finitely
   generated left module, then $M$ is noetherian (resp. artinian).
:::

:::{prf:remark}
:label: rem-left-right

Left and right chain conditions are independent: there are rings that are
left noetherian but not right noetherian, and rings that are left artinian
but not right artinian. For instance, if $\sigma$ is an endomorphism of a
division ring $k$ that is not an automorphism, then the skew polynomial ring
$k[x;\sigma]$, in which $xa=\sigma(a)x$ for $a\in k$, is left noetherian but
not right noetherian. Results proved for left
modules have analogues for right modules, obtained by passing to the opposite
ring $R^{\mathrm{op}}$, in which the product of $a$ and $b$ is $ba$.
:::

% history

The notions of this section come from the theory of groups. Composition series of finite groups
are studied in C. Jordan's treatise of 1870 {cite:p}`Jordan1870`; Hölder showed in 1889 that not
only the orders of their factors but the factors themselves, up to isomorphism, are determined
by the group {cite:p}`Hoelder1889`. Schur's lemma is named after Issai Schur, who in 1905
founded the theory of the characters of finite groups anew, by elementary computations with
matrices {cite:p}`Schur1905`.

In the 1920s these ideas were carried over to rings and modules. In 1921 Noether based the
theory of ideals on the ascending chain condition {cite:p}`Noether1921`, and following this
model Artin assumed both chain conditions for one-sided ideals when extending the structure
theory of algebras to rings in 1927 {cite:p}`Artin1927Hyperkomplex`. In a paper of 1929, Noether
treated the representations of a ring as modules over it, showed that the rings with an identity
that are completely reducible as modules over themselves are those without radical and with the
minimum condition, and found the matrix rings of which they consist through the endomorphisms of
their minimal right ideals {cite:p}`Noether1929`. The words noetherian and artinian honour both
of them (p. 19 of {cite}`Lam2001`).

The text follows Sections 1 to 3 of Lam's book {cite:p}`Lam2001`, including the convention of
{prf:ref}`rem-endomorphisms-right` that endomorphisms act on the side opposite to the ring.
