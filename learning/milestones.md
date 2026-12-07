# Thirty milestones in learning a composed measurement

The first ten milestones build a complete one-qubit readout from the sender’s bit to the receiver’s answer. The remaining twenty explain how training identifies a measurement, how much evidence a restricted receiver can acquire, and how signed calibrations must cover two possible orders. The [worked example][bridge] uses Daniel Gottesman’s *The Heisenberg Representation of Quantum Computers* as the educational anchor. Each milestone points to the relevant argument or example.

## Background and preliminaries

### M01 · What physical quantity carries the bit?

Choose a one-qubit observable $`Z`$. The sender prepares its positive or negative eigenstate according to a fair bit. Measuring $`Z`$ returns exactly that eigenvalue. Identify the prepared specimen, the public name of the observable, and the private bit. This defines the score for an experiment with no gates. [One-qubit readout][bridge] · [Gottesman §2][basics]

### M02 · How can two detectors read the same axis with opposite signs?

The operators $`X`$ and $`-X`$ have the same two eigenspaces, with their labels exchanged. Use M01 to distinguish selecting the two physical outcomes from assigning a bit value to each. This distinction will survive even when the direction itself is learned perfectly. [Detector example][bridge] · [Signed observables][signed]

### M03 · Which states can carry a Pauli sign on several qubits?

Extend M01 to a tensor product of local Pauli operators. A nonidentity product has two equally large eigenspaces. Preparing the normalized projector on one eigenspace fixes its sign and leaves all other available degrees of freedom mixed. Explain why multiplying local measurement outcomes reads the sign even for this mixed input. [Source ensemble][axes] · [Gottesman §5][stabilizers]

### M04 · What does a binary Pauli label remember?

Write two strings $`u,v`$ for the sites carrying $`X`$ and $`Z`$ factors. Both bits set at a site specify $`Y`$ under the project’s Hermitian phase convention. The zero label specifies the identity and is excluded from prompts. Link these labels to the unsigned directions of M02 and the many-qubit products of M03. [Pauli conventions][axes]

### M05 · How does the receiver recognize anticommuting directions?

Two one-qubit Pauli operators along different axes anticommute. Across several sites each local anticommutation contributes a minus sign, so only the parity of those sites matters. Use the labels of M04 to read this parity as the binary symplectic pairing. It also tells when conjugating by a Pauli flips an eigenvalue label. [Gottesman §2][basics] · [Symplectic convention][axes]

### M06 · Why does a Clifford have a binary matrix?

Following an observable through a gate means conjugating it by that gate. Clifford conjugation sends each Pauli product to a signed Pauli product and preserves commutation. Track the binary images of the single-site $`X`$ and $`Z`$ generators from M04–M05. They form the columns of one invertible symplectic matrix. [Gottesman §3 and Table 1][gates] · [Axis model][axes]

### M07 · Which matrix acts first in a two-token word?

Use column vectors from M06. If $`a`$ acts by $`A`$ and $`b`$ acts by $`B`$, word $`ab`$ carries $`x`$ to $`BAx`$. Trace the reverse order on the same $`x`$ and explain why observing the two single devices can, in principle, determine a direction for their unseen composition. [Gottesman §4][sequence] · [Worked order comparison][bridge]

### M08 · What is hidden when training samples share a sign?

For each training pair the source discloses a token and a nonzero input direction. Two fresh preparations use the same fair private sign and independent remaining randomness. Use M03 to average one specimen and then the pair. The first average erases the direction. The second retains a Pauli product correlation. [Training ensemble][axes] · [Bell experiment][bridge]

### M09 · What survives between specimen arrivals?

Use M08 to distinguish the first specimen, a finite coherent register that can wait for its partner, and a classical measurement record. Charge two preparations and two single-gate applications for each pair. A final test consumes one new specimen. This defines the two physical receivers used in the resource comparison. [Training access][axes] · [Memory models][memory]

### M10 · How does the entire one-qubit task work?

Follow an $`X`$-eigenstate through Hadamard and the phase gate in both orders. Use M02–M09 to identify the setting, observed sign, and answer to the sender for each order. Then place an unlabelled training pair, a known-sign calibration, and a held-out test in their correct roles. [Complete worked example][bridge] · [Scientific route][science]

## Narrative and innovation

### M11 · Which correlation can a Bell measurement observe?

In the one-qubit example of M08, two equal $`Z`$ signs put all the weight in the Bell states built from 00 and 11. Extend this observation to a product of Bell measurements on corresponding sites of two registers. Their outcomes jointly give eigenvalues of all the commuting products $`P_s\otimes P_s`$. [Two-copy measurement][axes] · [Bell example][bridge]

### M12 · Why can a Bell label obey an affine parity rule?

The transpose of $`Y`$ introduces a minus sign. Count the $`Y`$ factors modulo two to obtain a bit $`q(s)`$. Combine this transpose with the commutation rule of M05. At full contrast the random Bell label $`z`$ satisfies $`[s,z]=q(s)`$ and is uniform among the labels satisfying it. [Bell hyperplane][axes]

### M13 · How can examples with different prompts constrain one matrix?

In M12 put $`s=Sx`$ for the token’s unknown map $`S`$. The quadratic form $`q`$ has the symplectic pairing as its polar form. Since $`S`$ preserves that pairing, $`q(Sx)+q(x)`$ is linear in $`x`$. Explain how this identity turns each example into one linear equation in shared unknown coefficients even when prompts never repeat. [Linear recovery system][axes]

### M14 · Why can elimination identify the correct map?

Use M13 to compare any candidate matrix and extra linear form against the true system. A false candidate fails a fresh full-contrast equation with probability at least one eighth. Relate this uniform rejection bound to the number of unknown binary coefficients, the failure probability after repeated examples, and the polynomial-time elimination step. [Recovery proof][axes]

### M15 · What does a learned dictionary let a receiver do?

After M14 succeeds for both tokens, multiply the two learned maps in the order of M07. A measurement of that output Pauli reads its canonical sign on one fresh specimen. Apply the same reasoning to a longer word, and identify the remaining orientation information needed to recover its original source bit. [Prediction from the maps][axes] · [Signs at the source][signed]

### M16 · How much information can one complete training pair carry?

At full contrast the pair occupies half of its joint Hilbert space. Use its entropy to understand the one-bit Holevo upper bound about the hidden dictionary. Compare the bound with the logarithm of the number of possible symplectic maps. This establishes the quadratic sample scale for exact recovery even with unrestricted joint measurements. [Counting and information bounds][axes]

### M17 · What changes when the training contrast is reduced?

If a single specimen’s Pauli coefficient is $`\eta`$, the correlation in M11 has coefficient $`\eta^2`$. At $`\eta<1`$ a Bell equation can fail even for the true map. Relate the reduced pair information to the $`\eta^{-4}`$ dependence for recovery and distinguish the efficient noiseless solver from a sample-efficient noisy candidate search. [Pair information][axes] · [Recovery at reduced contrast][memory]

### M18 · How does limited coherent storage constrain a two-part measurement?

Suppose the register carried between the two arrivals has $`k`$ qubits and the record between different pairs is entirely classical. A refined measurement effect across those arrivals has Schmidt rank at most $`2^k`$. Relate this factorization through the stored register to how strongly one outcome can correlate with the unknown product observable of M11. [Memory and measurement effects][memory]

### M19 · Why compare the training records with white noise?

A white source emits the maximally mixed state on every arrival. Its records are independent of the unknown dictionary even if past results choose the next measurement. Starting from M18, replace one white experiment at a time with its true counterpart and bound how far the resulting transcript can move from white. [Adaptive lower bound][memory]

### M20 · How can ignorance of the dictionary spoil a single new answer?

Under white training in M19, one test observable must cover a uniformly random Pauli direction. Orthogonality bounds the total squared weight its coefficients can assign to these directions. Use that bound with the transcript comparison to see why predicting an unseen sign itself requires samples, even when nobody asks for the matrices. [Held-out prediction bound][memory]

### M21 · Which measurements attain the restricted-memory sample rate?

Randomly change the Pauli coordinates. Use Bell measurements on the $`k`$ sites whose first qubits can wait, and separate $`Z`$ measurements on the remaining sites. Determine when a candidate Pauli has a recoverable product sign from this record. Its eligibility probability explains the factor $`2^{n-k}`$ in nonadaptive learning. [Attainability and candidate scores][memory]

### M22 · Why does modest prediction accuracy still constrain many entries?

For a given prompt a test observable can put large positive weight on only a short list of directions. A successful hypothesis must cover many prompts simultaneously. Use independence of selected input vectors to bound how many product maps can fit those lists. Together with M16 and M21 this explains the nonadaptive rate for one fixed held-out order. [List counting and prediction][memory]

### M23 · Which part of a physical gate is invisible to all these pairs?

Fix a reference Clifford with the learned unsigned action. The physical gate can differ from it by a Pauli with binary frame $`h`$. On an output direction $`s`$ this changes the orientation by the parity $`[h,s]`$. In the product of the pair’s two signs this factor squares to one. Identify the exact ambiguity left after M14 succeeds. [Pauli frames and sign blindness][signed]

### M24 · What does one signed calibration determine?

Send the positive eigenstate ensemble for a chosen input through one known-axis device. Measure its output Pauli and account for the reference gate’s orientation. By invertibility any desired frame parity in M23 can be queried. Show why $`2n`$ independent calibrations for each device make its signed action available for later sequences. [Signed examples and end-to-end decoder][signed]

### M25 · Can extra signed specimens rescue immediate readout?

Now the axes are initially unknown. An early reader may choose between single signed examples and paired training, always measuring each specimen before the next. Use the bounded conditional second moments of its white-source likelihood updates to interpret the stopped-transcript bound. A fixed advantage on the source bit still costs exponentially many rounds. [Adaptive choice of training examples][signed]

### M26 · How do calibrated parities combine for one held-out order?

Grant the axes and let $`U,V`$ be the spaces of output directions calibrated for the two individual frames. The composite $`ab`$ has frame $`Bh_a+h_b`$ relative to the product reference. Translate both missing parities back to their own coordinates. A final direction has known orientation exactly when it belongs to $`BU\cap V`$. [One-order calibration proof][orders]

### M27 · Why are two separate calibrations worth one composed direction?

Apply M26 to a fresh uniform nonzero input revealed after calibration. A rank-$`j`$ intersection covers $`2^j-1`$ possible output directions. Match the single-device query spaces to maximize that rank and compare with directly calibrating the composite. Conditioning on the observed parities also explains why adaptive query choices cannot improve the optimum. [Exact single-order law][orders]

### M28 · When can the same calibrations support both orders?

For $`ba`$ the corresponding known space is $`AV\cap U`$. With $`2r`$ individual calibration shots, reaching dimension $`r`$ for both intersections in M26 and here forces $`V=BU`$ and $`ABU=U`$. Interpret the existence of an invariant binary subspace as a physical condition for sharing all calibrated directions across the two future orders. [Invariant-subspace criterion][orders]

### M29 · Why can one extra calibration repair the order penalty?

Choose a basis in which all but at most one vector of an $`r`$-dimensional query space stays in that space after applying $`AB`$. The extra direction in the second query space then covers both orders. Relate this construction to the three-cycle on $`X,Y,Z`$ and to the one-qubit change from $`7/12`$ to $`2/3`$. [Odd-budget construction][orders] · [Exact small cases][verify]

### M30 · What determines the cost of reading a message after a new sequence?

Reconstruct the two stages from M08–M29. Pair readout learns where the message can be measured. Signed calibration determines how to interpret that reading. Explain why their costs depend on different resources and why an irreducible product can retain an order penalty approaching $`1/16`$ at $`4n-2`$ calibrations. Identify which claims have analytic proofs, which use full training contrast, and which small instances the verifiers check. [Scientific account][science] · [Large-register calibration example][orders] · [Reproduction][verify]

[bridge]: bridge.md
[science]: ../science/README.md
[axes]: ../science/axis-learning.md
[memory]: ../science/memory-sample-tradeoff.md
[signed]: ../science/signed-composition.md
[orders]: ../science/order-calibration.md
[verify]: ../verification/README.md
[basics]: https://arxiv.org/pdf/quant-ph/9807006#page=3
[gates]: https://arxiv.org/pdf/quant-ph/9807006#page=4
[sequence]: https://arxiv.org/pdf/quant-ph/9807006#page=5
[stabilizers]: https://arxiv.org/pdf/quant-ph/9807006#page=8
