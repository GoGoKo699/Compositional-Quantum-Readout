# Reading the bit written before the gates

The [axis-learning theorem](axis-learning.md) scores the sign relative to a canonical output observable. Now consider a bit written **before** the unknown gates. For each known symplectic matrix $`S_c`$ fix a reference Clifford $`C_c^0`$ with that action. The actual gate is $`P_{h_c}C_c^0`$ up to global phase, for a unique unknown $`h_c`$ in the $`2n`$-dimensional space $`V`$. This follows because two Clifford lifts with the same symplectic action differ by Pauli conjugation. Equivalently, the remaining sign choices on a Pauli generating set are a linear character, and the symplectic form is nondegenerate. Standard tableau multiplication computes all signs of the reference lifts.

On an output direction $`s`$, the extra sign is $`(-1)^{[h_c,s]}`$. The paired training state is invariant under every choice of $`h_c`$. Even an unlimited supply identifies no sign parity. A signed calibration sends a known positive input eigenspace through one specified gate. Once the axes are learned, the observer measures the known output Pauli and removes the reference sign. This yields one desired linear functional of the frame. Any direction can be chosen, since $`S_c`$ is invertible. All preparations with a given calibration setting depend on the frame only via this one bit, and the two conditional supports are orthogonal. Giving that parity directly is sufficient for an upper bound on what any calibration measurement could learn.

## An end-to-end separation for reading the source bit

Calibrate a basis of $`2n`$ directions for each token. The resulting $`4n`$ sign parities determine both frames. The learner can transport a signed Pauli through a product, perform the resulting local Pauli measurements and multiply their signs. The rule succeeds for every future input whenever axis learning succeeds.

Consider an early reader that measures each entire register before the next arrives. Draw the two symplectic maps and their two frames independently and uniformly. Under an all-white training record, the expected total variation for one signed calibration is at most $`1/(2\sqrt{d+1})`$, where $`d=2^n`$. Indeed, for an effect $`E`$, the change in likelihood ratio has magnitude $`|\operatorname{tr}(EP_s)|/\operatorname{tr}(E)`$. Its mean square for a uniform nonidentity Pauli is at most $`1/(d+1)`$ by Parseval. Averaging over the white outcome and applying Cauchy–Schwarz gives the claim. This estimate holds for each fixed nonzero setting, including a setting chosen from the white history. The paired bound is $`\eta^2/[2(d+1)]`$ per pair for immediate readout. Sum the two bounds by the [white-prefix hybrid argument](memory-sample-tradeoff.md). With white training the unknown output Pauli frame for either order is uniform. Averaging over it leaves the one-copy test register maximally mixed for either original input bit. Consequently

```math
P_{\mathrm{early}}\ \le\ \frac{1}{2}+
\frac{T\eta^2}{2(d+1)}+\frac{R}{2\sqrt{d+1}}
```

for $`T`$ pairs and $`R`$ known-sign, single-token calibrations. In particular $`R=4n`$ preserves the exponential lower bound at fixed positive contrast. This bound scores the bit itself and allows measurements on a whole $`n`$-qubit register. Random gates exhibit the obstruction in the average-case sense and imply a worst-case lower bound. The polynomial-time learner works for every fixed pair of gates at unit training contrast.

## Adaptive allocation between signed and paired examples

The exponential sample obstruction also survives flexible allocation between paired training and known-sign, single-token calibration. Count a pair as one round (two specimens) and an individual signed specimen as one round. If the early reader has $`J=o(2^n)`$ total rounds of either type, its average held-out original-bit success approaches $`1/2`$. The comparison thus covers a learner who devotes every round to signed calibration.

Here is a stopped-likelihood proof. Fix the unknown gates $`H`$ and run the adaptive learner on white data. Write the conditional likelihood ratio of one next outcome under $`H`$ relative to white as $`1+\xi`$. The ratio has white conditional mean one and $`|\xi|\le 1`$. For each possible white history, average also over the independent uniform gate prior. For a signed example the mean of $`\xi^2`$ is at most $`1/(d+1)`$ by Pauli Parseval. For a fully refined, immediate-readout pair outcome, $`\xi=\eta^2 f_s g_s`$, where $`f_s,g_s`$ are the normalized Pauli coefficients of the two effects. The second effect may depend on the first classical outcome. Each lies in $`[-1,1]`$ and the uniform-direction mean of $`f_s^2`$ is at most $`1/(d+1)`$. This gives the same bound. Coarse graining can only decrease the second moment.

For fixed $`H`$ the product $`\Lambda_j`$ of the likelihood ratios through round $`j`$ is a white-law martingale. Stop it at the first round $`\tau`$ where $`\Lambda_j\ge2`$. Orthogonality of the martingale increments gives

```math
\mathbb{E}_{H,0}(\Lambda_{J\wedge\tau}-1)^2\le \frac{4J}{d+1}.
```

Indeed, the past product before each retained increment is below two. After bounding its square by four, discard the stopping indicator and average the conditional second moment along a white history independent of $`H`$. Under white, hitting the threshold by round $`J`$ has probability at most $`4J/(d+1)`$. The mean transcript total variation is $`\mathbb{E}_{H,0}(1-\Lambda_J)_+`$. On paths that stay below the threshold use Cauchy–Schwarz on the stopped product. On a hit use the bound one. The result is at most $`2\sqrt{J/(d+1)}+4J/(d+1)`$. A fixed positive prediction advantage therefore requires $`\Omega(2^n)`$ rounds even with adaptive selection of either kind of training data. At test both models still receive exactly one specimen.

[Exact calibration costs for one or both orders](order-calibration.md) · [Direct unitary verification](../verification/README.md)
