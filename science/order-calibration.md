# The exact cost of calibration before the order is revealed

## One known order

Assume both learners already know the unsigned actions $`A,B`$ and their chosen reference Clifford lifts. The unknown Pauli frames $`h_a,h_b`$ determine the remaining signs. [Physical calibration model](signed-composition.md)

Let $`D=2n`$ denote **binary vector-space dimension**, $`N=2^D-1`$ the number of nonzero directions, and $`R`$ the budget of noiseless signed examples. The complete calibration is chosen before the fresh uniform nonzero test direction $`x`$ is revealed. For the word $`ab`$, meaning $`a`$ followed by $`b`$, the output frame relative to the product of reference lifts is

```math
h_{ab}=B h_a+h_b.
```

If $`ab`$ is the known test order and calibration uses only individual tokens, the exact minimax bit success, averaged over $`x`$, is

```math
P_{ab}(R)=\frac{1}{2}+
\frac{2^{\min(D,\lfloor R/2\rfloor)}-1}{2N}.
```

If signed calibrations can be performed directly on $`ab`$, replace $`\lfloor R/2\rfloor`$ by $`R`$. The difference quantifies what it costs to calibrate components before seeing their first joint use.

**Proof.** Suppose the query directions learned for $`h_a,h_b`$ span $`U,V'`$ of ranks $`r_a,r_b`$. For a uniform frame prior the posterior at each transcript is a product of affine subspaces. This remains true for adaptive choices since the transcript fixes each earlier parity and subsequent query. A final direction $`t`$ has a known $`ab`$ sign exactly when $`B^{-1}t\in U`$ and $`t\in V'`$. The known directions form $`BU\cap V'`$, of dimension at most $`\min(r_a,r_b)`$. For every other direction the missing parity stays fair. After conditioning, the two possible original test bits then produce identical density matrices. Each nonzero known direction is decoded perfectly. The upper bound holds leaf by leaf for the stronger direct-parity oracle. To attain it, choose matching subspaces $`V'=BU`$ of rank $`\min(D,\lfloor R/2\rfloor)`$, measure their bases, and guess fairly on the remaining tests. This attains the same success for any fixed pair of frames and proves minimax optimality. Direct calibration of the composite acquires one independent functional of $`h_{ab}`$ per example.

## Both possible orders

Suppose a fair coin selects $`ab`$ or $`ba`$ after calibration. The two subspaces of output directions for which the sign is known are

```math
K_{ab}=BU\cap V',\qquad K_{ba}=AV'\cap U .
```

For their dimensions $`j,l`$, the overall success is

```math
\frac{1}{2}+\frac{2^j+2^l-2}{4N}.
```

At $`R=2r`$ with $`1\le r\lt D`$, the best dimensions are $`(r,r)`$ if $`AB`$ has an invariant $`r`$-dimensional subspace over $`\mathbb{F}_2`$. Otherwise the best dimensions, in either order, are $`(r,r-1)`$. At $`R=2r+1`$ both dimensions can always reach $`r`$. Budgets $`0,1`$ give a fair guess, and $`R\ge2D`$ gives perfect decoding.

**Proof.** Both dimensions are at most the smaller rank. At an even budget, achieving both equal to $`r`$ requires $`V'=BU`$ and $`U=AV'`$. This is precisely $`ABU=U`$. For attainability in the remaining cases, every invertible map $`G`$ admits an $`r`$-dimensional subspace $`U`$ with $`\dim(U\cap GU)\ge r-1`$. Take a direct sum of cyclic blocks in rational canonical form, filling complete blocks and an initial segment of consecutive Krylov vectors in one last block. Only the last vector of that segment can move outside the subspace. Take $`G=AB`$. At an even budget choose $`V'=BU`$. At an odd budget choose $`V'=BU+A^{-1}U`$, whose dimension is at most $`r+1`$. These constructions achieve the claimed dimensions. The posterior argument for one order bounds every adaptive transcript, so a mixture of such designs cannot improve the result.

**One-qubit check.** Hadamard and phase gates act as two different transpositions of $`X,Y,Z`$. Their product is a 3-cycle and has no invariant binary line. Two individual calibrations yield success $`2/3`$ when the future order is fixed, but only $`7/12`$ when it is equally likely to be either order. Three calibrations restore $`2/3`$ for both orders. Four give certainty. If the test direction were known before calibration, its two missing parities could instead be queried directly. The arrival order of the information is part of the experiment.

## A gap that persists as the register grows

The loss from supporting both orders can remain macroscopic. In a $`D=2n`$ dimensional binary space choose $`AB`$ irreducible and take $`r=D-1`$. Comparing both-order and single-order optimal success at $`R=4n-2`$ gives a penalty of $`2^{D-2}/[4(2^D-1)]`$, approaching $`1/16`$. One more single-token calibration removes the penalty for every $`n`$.

Such products exist for every $`n`$. In $`\mathbb{F}_{2^{2n}}`$ write $`\bar u=u^{2^n}`$, let $`K=\mathbb{F}_{2^n}`$, and take $`G`$ to be multiplication by a generator of the norm-one group of order $`2^n+1`$. This map preserves the alternating form $`\operatorname{Tr}_{K/\mathbb{F}_2}(u\bar v+\bar u v)`$. The form is nondegenerate since, for $`u\ne 0`$, varying $`v=u w`$ makes its argument range over $`K`$. The field degree of the generator is $`2n`$. It divides $`2n`$, and every proper divisor of $`2n`$ is at most $`n`$, too small for a multiplicative group to contain an element of order $`2^n+1`$. Thus $`G`$ has no proper nontrivial invariant binary subspace. In a symplectic basis take $`B=A^{-1}G`$ with $`A`$ any symplectic matrix that does not commute with $`G`$. For instance, a symplectic transvection in a direction moved by $`G`$ has this property. Then $`AB=G`$ and the two orders are distinct.

[Exhaustive small-instance verification](../verification/README.md) · [Scientific overview](README.md)
