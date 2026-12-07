# Learning Pauli directions from paired examples

Let $`d=2^n`$ and $`V=\mathbb{F}_2^{2n}`$. Write $`s=(u,v)`$, let $`[s,t]=u\cdot v'+v\cdot u'`$ be the symplectic form, and choose the Hermitian representative $`P_s=i^{\sum_j u_jv_j}X^u Z^v`$. Thus $`P_s^T=(-1)^{q(s)}P_s`$, where $`q(s)=u\cdot v\pmod 2`$. Every symplectic matrix acts on these *directions* by a physical Clifford unitary. A specific Clifford lift also acts on signs.

The physical access and two scoring rules are defined in the [scientific overview](README.md).

Two distinct token labels $`a,b`$ denote unknown matrices $`A,B\in\mathrm{Sp}(2n,2)`$. The upper bounds hold for every such pair. The lower bounds draw the two matrices independently and uniformly. Equality of the two sampled matrices is allowed. Training gives only single-token examples. An example discloses the token and a uniformly random nonzero $`x\in V`$, then delivers two conditionally independent $`n`$-qubit states with the same hidden fair sign $`y`$.

```math
\rho_{s,y}=d^{-1}(I+y\eta P_s),\qquad
s=Ax\ \text{or}\ Bx,\quad 0\lt \eta\le 1 .
```

Signs are fresh between examples. The sign-averaged pair state is

```math
\tau_s=d^{-2}(I\otimes I+\eta^2P_s\otimes P_s).
```

Half of the training examples can be allocated to each token by design. Independent fair token labels give the same orders with a binomial concentration bound. No training prompt needs to be deliberately repeated.

At test, the learner receives a word $`ab`$ or $`ba`$, a fresh nonzero $`x`$, and a single state $`d^{-1}(I+yP_s)`$, where $`s=BAx`$ or $`ABx`$, respectively, and $`y`$ is a fresh fair bit in sign notation. The answer is the eigenvalue sign of the canonical $`P_s`$. A physical Clifford can send $`P_x`$ to either representative of its target direction. To recover a bit written before the gates, the remaining sign action must also be learned. The word order may be fixed or chosen independently of the hidden matrices. The trained model is classical and can specify a fresh measurement for each test input.

## A polynomial-time learner at full contrast

At $`\eta=1`$, a register of $`n`$ qubits between the two arrivals suffices. Use the Bell basis $`|\Phi_z\rangle=(I\otimes P_z)|\Phi\rangle`$ on each pair, where $`|\Phi\rangle=d^{-1/2}\sum_j|jj\rangle`$. Its label $`z`$ is uniform on the hyperplane

```math
[s,z]=q(s).
```

Indeed, the expectation of $`P_s\otimes P_s`$ in $`|\Phi_z\rangle`$ is $`(-1)^{q(s)+[s,z]}`$. Each nonzero $`s`$ gives exactly $`d^2/2`$ eligible labels.

Fix one token $`S\in\{A,B\}`$. The function $`q(Sx)+q(x)`$ has zero polar form by symplectic invariance, so it equals a linear form $`l_S\cdot x`$. Each pair supplies one equation, over $`\mathbb{F}_2`$, for the entries of $`S`$ and $`l_S`$.

```math
[Sx,z]+l_S\cdot x=q(x).
```

The linear system has $`p=4n^2+2n`$ unknown bits. The correct solution always satisfies it. Every false solution fails a fresh example with probability at least $`1/8`$, even if its matrix is singular or nonsymplectic. To see this, consider a candidate $`(D,h)`$. For $`D\ne 0,S`$, the union of the proper subspaces $`\ker D`$ and $`\ker(D+S)`$ covers at most three quarters of $`V`$. Conditional on $`x`$ outside that union, $`Dx`$ and $`Sx`$ are distinct nonzero vectors. Thus $`[Dx,z]`$ is fair on the true hyperplane. Conditioning on $`x\ne 0`$ only increases the probability of being outside the union. If $`D=S`$ and $`h\ne l_S`$, a nonzero linear form detects the difference with probability at least $`1/2`$. If $`D=0`$, the polynomial $`q(x)+h\cdot x`$ is a nonzero square-free polynomial of degree two, so it is one on at least a quarter of $`V`$. Its constant term is zero, so the same lower bound applies to the nonzero inputs. The polynomial weight bound follows by taking a derivative in a variable belonging to a quadratic monomial. The derivative is a nonconstant linear function, and on each pair where the derivative is one, exactly one of the two inputs has value one.

A union bound over the $`2^p`$ possible solutions gives failure probability at most $`2^p(7/8)^N`$ after $`N`$ examples of that token. Gaussian elimination therefore recovers both matrices in polynomial time from $`O(n^2+\log(1/\delta))`$ pairs with probability at least $`1-\delta`$. Composition then predicts the direction of either unseen word, or any longer word, by ordinary binary matrix multiplication. A single measurement of that Pauli string returns the fair test sign exactly, conditional on successful learning.

## How many pairs are necessary for full recovery?

The number of possible dictionaries is $`M^2`$, where

```math
M=|\mathrm{Sp}(2n,2)|=2^{n^2}\prod_{j=1}^n(2^{2j}-1),
\qquad \log_2 M=2n^2+n+\sum_{j=1}^n\log_2(1-4^{-j}).
```

This count follows by choosing the first member of each symplectic pair nonzero in the remaining symplectic space of dimension $`2j`$, choosing a mate from the $`2^{2j-1}`$ vectors with pairing one, and continuing in their perpendicular complement. At full contrast $`\tau_s`$ is maximally mixed on a subspace of dimension $`d^2/2`$. Each labelled pair supplies at most one bit of Holevo information about the matrices. At visibility $`\eta`$, this upper bound becomes $`1-H_2((1+\eta^2)/2)=O(\eta^4)`$. Conditioned on the public labels the pairs are independent for each dictionary, so subadditivity of entropy applies even to a collective measurement on all pairs. Fano's inequality gives $`\Omega(n^2/\eta^4)`$ pairs for recovery of both matrices with fixed success probability. This parameter-count argument concerns full dictionary recovery, which is sufficient for test prediction. A protocol could predict a particular word using only its product matrix.

[Training memory and sample bounds](memory-sample-tradeoff.md) · [Recovering the source sign](signed-composition.md)
