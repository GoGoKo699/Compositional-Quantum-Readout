# How coherent training memory changes the sample cost

Use the paired source and canonical output-sign score. Write $`M=|\mathrm{Sp}(2n,2)|`$ for the number of possible single-gate actions. [Model and symplectic-group count](axis-learning.md)

Write $`d=2^n`$ and let $`\eta`$ be training visibility. The ideal test uses a single full-contrast register in either word order. The models in this section store a classical hypothesis after training.

## Adaptive measurements with a classical record between pairs

Suppose the learner may retain up to $`k`$ qubits from the first arrival until the second, with arbitrary local quantum operations and unrestricted classical records. At the end of each pair the persistent record is classical. Put $`D=2^k`$, $`0\le k\le n`$. Any effect $`F`$ of a resulting two-arrival POVM, when normalized by its trace, is a mixture of pure states of Schmidt rank at most $`D`$ across the arrivals. One can refine every branch into Kraus outcomes and rank-one terminal effects. The vector of a refined effect factors through the transmitted $`D`$-dimensional register. Coarse graining gives the asserted mixture.

Compare the training distribution with a source emitting the maximally mixed state on every arrival. For effect $`F`$ the ratio of its probability to its probability under the white pair is $`1+\eta^2t_F(s)`$, where

```math
t_F(s)=\operatorname{tr}(F(P_s\otimes P_s))/\operatorname{tr}(F) .
```

For $`s`$ uniform among nonzero directions,

```math
\mathbb{E}_s|t_F(s)|\le \frac{dD}{d^2-1}.
```

Indeed, write the vector of a normalized pure effect as $`\sum_i\sqrt{\lambda_i}|u_i\rangle|v_i\rangle`$. Pauli orthogonality gives $`\sum_s|\langle u_i|P_s|u_j\rangle|^2=d`$. Cauchy–Schwarz bounds the average absolute value of a product of its $`u`$ and $`v`$ matrix elements by $`d/(d^2-1)`$. Summing the Schmidt coefficients with weights $`\sqrt{\lambda_i\lambda_j}`$ contributes at most $`D`$, and convexity handles mixed effects. For $`k=0`$ the sharper estimate is $`1/(d+1)`$, since removing $`s=0`$ subtracts one on diagonal matrix elements of pure local states.

Under white training, preceding outcomes, settings and public labels are independent of $`A,B`$. Therefore, for each fixed nonzero prompt, its true direction is uniform by transitivity of the symplectic group. The average total variation added by one conditional pair experiment is at most $`\eta^2dD/[2(d^2-1)]`$. The hybrid with a white prefix and a true suffix gives the following bound after $`T`$ pairs.

```math
\mathbb{E}_{A,B}\operatorname{TV}(\mathrm{record}_{A,B},\mathrm{record}_{\mathrm{white}})
\le \frac{T\eta^2dD}{2(d^2-1)}.
```

This bound compares distributions of the entire record, including chosen settings. It allows the entire past classical record to control each next measurement. It also allows training prompts to be chosen from prior records independently of the dictionary except through those records.

After white training and for each word and nonzero test prompt, the unseen product direction $`s=BAx`$ or $`ABx`$ is uniform nonzero. A fixed test measurement has an observable $`W`$ with $`-I\le W\le I`$. The test-sign success for a given direction is $`(1+d^{-1}\operatorname{tr}(WP_s))/2`$. Pauli Parseval gives $`\sum_s(d^{-1}\operatorname{tr}(WP_s))^2=d^{-1}\operatorname{tr}(W^2)\le 1`$. After averaging over directions and the independent white record the success is at most $`1/2+1/(2\sqrt{d^2-1})`$. Replacing the white training record by the true one raises success by at most its total variation distance. Consequently any constant asymptotic advantage in this single held-out sign test requires $`\Omega(2^{n-k}/\eta^2)`$ training pairs. In particular, measuring each arrival immediately costs $`\Omega(2^n)`$ pairs at full contrast, even with arbitrary classical adaptation and unlimited postprocessing. This lower bound addresses test accuracy directly. It does not assume that the learner outputs the dictionary. A persistent quantum register spanning several *different* training pairs is a broader model for $`k\gt 0`$.

## A tight restricted-memory law for nonadaptive full recovery

If the pair experiment may depend on the disclosed token, the prompt, and independent public random settings, but its choice cannot depend on earlier pair outcomes, the sample complexity of recovering the full dictionary with constant probability is

```math
\Theta(n^2 2^{n-k}/\eta^4).
```

Feedforward from the first arrival to the second within each pair is allowed.

For the lower bound, $`|t_F(s)|\le 1`$. The mean chi-squared divergence per pair relative to its white distribution is at most $`\eta^4 dD/(d^2-1)`$ by the preceding estimate. Relative entropy is bounded by chi-squared divergence, with a factor $`1/\ln 2`$ for bits. Thus the mutual information about $`A,B`$ per pair, averaged under their uniform prior, is $`O(\eta^4D/d)`$. Conditional independence of the records given the dictionary and the public design bounds total information by the sum of these marginal informations. Apply Fano's inequality to the $`M^2`$ hypotheses.

For the upper bound, choose a fresh uniform Clifford $`C`$ for each pair and apply it to both copies. On the first $`k`$ positions make matched Bell measurements across the two copies. On the other $`n-k`$ positions separately measure each copy in the $`Z`$ basis. A candidate direction $`u`$ is eligible when $`Cu`$ has only $`I,Z`$ at the latter positions. Here $`Cu`$ denotes the symplectic action. For every nonzero $`u`$ this event has probability

```math
r=\frac{2^{n+k}-1}{2^{2n}-1}=\Theta(2^{k-n}).
```

If eligible, the recorded outcomes determine the sign of $`P_u\otimes P_u`$. Read its Bell parity on the retained positions and multiply the two recorded eigenvalues elsewhere. Clifford orientation phases cancel between the copies. For a candidate dictionary, score an ineligible example by zero and an eligible example by this sign. Under a pair with true direction $`s`$, its expected score, averaged over the random Clifford, equals $`r\eta^2`$ if $`u=s`$, and zero if $`u\ne s`$. This follows from orthogonality of distinct Pauli products and does not require eligibility of $`s`$. The second moment of any candidate score is at most $`r`$. For a specific token, any wrong candidate symplectic matrix differs on at least half of nonzero $`x`$. Score the two tokens separately. Bernstein's inequality and a union bound over $`M`$ matrices per token give recovery by maximal total score using $`O((n^2+\log(1/\delta))/(r\eta^4))`$ pairs at confidence $`1-\delta`$. This enumeration can take exponential time. The [Gaussian-elimination algorithm](axis-learning.md) provides efficient postprocessing for $`k=n,\eta=1`$.

## Why modest accuracy on a held-out composition already carries quadratic information

Assume a uniformly random nonzero test prompt $`x`$. The nonadaptive rate for full recovery also holds for reaching any constant sign advantage $`0\lt\gamma\lt 1/2`$ on one fixed unseen word. Its upper bound follows by recovery. To prove the prediction lower bound, put $`C=BA`$ for word $`ab`$. This product alone is uniform on $`\mathrm{Sp}(2n,2)`$. For a classical hypothesis $`h`$, write $`a_{h,x}(s)=d^{-1}\operatorname{tr}(W_{h,x}P_s)`$ for its test observable. By Parseval its squared coefficients sum to at most one. Define $`b_h(C)=\mathbb{E}_x a_{h,x}(Cx)`$. Whenever $`b_h(C)\ge\gamma`$, at least an $`\alpha=\gamma/(2-\gamma)`$ fraction of nonzero $`x`$ satisfy $`a_{h,x}(Cx)\ge\gamma/2`$. For each $`x`$, its list of directions whose coefficient exceeds or equals $`\gamma/2`$ has size at most $`\ell=\lfloor 4/\gamma^2\rfloor`$.

For fixed $`h`$, the probability over uniform $`C`$ of $`b_h(C)\ge\gamma`$ is at most $`2^{-\log_2 M+O_\gamma(n)}`$. To check this, draw $`r=2n-c`$ uniformly random linearly independent input vectors successively, where $`c`$ is a fixed integer large enough that $`2^{-c}\le\alpha/4`$. Conditional on any $`C`$ with $`b_h(C)\ge\gamma`$, each next vector lies in its good set with probability at least $`\alpha/2`$, since previous vectors span at most $`2^{r-1}`$ points. Conversely, for any fixed independent tuple, at most $`\ell^r 2^{2nc}`$ linear maps send every one of the tuple vectors into its respective list. This follows by extending the tuple to a full basis and allowing unrestricted images for the remaining $`c`$ vectors. Counting all linear maps gives an upper bound for symplectic maps. Comparing the two ways of sampling the tuple and $`C`$ proves the bound.

If the joint law of $`C,h`$ gives mean sign success at least $`1/2+\gamma`$, then $`\mathbb{E} b_h(C)\ge2\gamma`$, so the event $`b_h(C)\ge\gamma`$ has probability at least $`\gamma/(1-\gamma)`$. Under the product of the marginals its probability is at most $`2^{-\log_2 M+O_\gamma(n)}`$. Binary data processing for relative entropy bounds $`I(C;h)`$ below by the joint event probability times $`\log_2 M-O_\gamma(n)`$, minus one bit. Thus $`I(C;h)=\Omega_\gamma(n^2)`$. The per-pair information bound for a nonadaptive design gives $`\Omega_\gamma(n^2 2^{n-k}/\eta^4)`$ examples for this test. Reversing the product gives the same argument for $`ba`$. For a fair choice between those two words, average success implies the same advantage on at least one fixed word. The argument uses average predictive accuracy and does not assert that an individual trained hypothesis uniquely determines both generators. The count applies for $`2n\gt c`$.

[Signed examples and adaptive early measurement](signed-composition.md) · [Scientific overview](README.md)
