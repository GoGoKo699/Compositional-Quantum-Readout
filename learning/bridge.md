# A measurement for a sequence you have never seen

A sender chooses an $`X`$-eigenstate of one qubit and calls its eigenvalue the message. Two devices process the qubit before you get it. Both devices are Clifford gates, which means that they carry each Pauli observable into another signed Pauli observable. If you know how each device acts, you can decide which measurement to perform and how to interpret its two outcomes. Here you have to learn the devices from examples of their separate actions. [Experiment and scientific results](../science/README.md)

## From a known gate to a learned measurement

Daniel Gottesman’s *The Heisenberg Representation of Quantum Computers*, arXiv:quant-ph/9807006v1 (1998), is the educational anchor. Section 2, especially equations (1) and (2), follows an operator through a gate. Section 3 and Table 1 give the actions of the Hadamard, phase and controlled-NOT gates. The first example in Section 4 follows an operator through a sequence. Section 5 introduces a stabilizer, an operator with a prescribed positive eigenvalue on the relevant states. The following table translates these ingredients to the experiment. [Anchor and version](https://arxiv.org/abs/quant-ph/9807006v1) · [Sections 2–5](https://arxiv.org/pdf/quant-ph/9807006#page=3)

| In Gottesman’s account | Here | What the receiver has to determine |
| --- | --- | --- |
| An operator is carried to $`UNU^\dagger`$ | A Hermitian Pauli $`P_x`$ is carried to $`\pm P_{Sx}`$ | The binary map $`S`$ specifies the axis. The preceding sign orients its two outputs. |
| $`R`$ is Hadamard and $`P`$ is the phase gate | Write $`H`$ and $`S_{\rm ph}`$ for these two physical gates | The labels $`a,b`$ in the learning experiment conceal which transformations the devices implement. |
| A stabilizer specifies an eigenspace | A specimen is the normalized projector onto the chosen Pauli eigenspace at full contrast | For several qubits there can be many orthogonal states in that eigenspace. The receiver gets the mixed state. |

## Which detector reads the sender’s bit?

For this example, take $`a=H`$ and $`b=S_{\rm ph}`$. The word $`ab`$ means apply $`a`$ first and $`b`$ second. Suppose the sender encodes $`+1`$ in the positive eigenspace of $`X`$. Track the observable whose eigenvalue remains $`+1`$ on the traveling state.

| Word on the device | After the first gate | After the second gate | Outcome of the canonical measurement |
| --- | --- | --- | --- |
| $`ab`$ | $`X`$ becomes $`Z`$ | $`Z`$ stays $`Z`$ | Measuring $`Z`$ gives $`+1`$. |
| $`ba`$ | $`X`$ becomes $`Y`$ | $`Y`$ becomes $`-Y`$ | Measuring $`Y`$ gives $`-1`$. |

For input sign $`-1`$ the two detector readings reverse. In the second row, reversing the sign reported by the $`Y`$ detector recovers the sender’s original message. The binary axis data distinguish $`Z`$ from $`Y`$. To decide whether to reverse the reading, the receiver also needs the orientation. [Signed-composition model](../science/signed-composition.md)

## What can a training pair teach?

In a training example the source discloses which single device it used and the input axis. It draws a fair sign and makes two specimens with that same sign. All remaining preparation randomness is independent between the two. The first specimen can arrive before the second. Looking at either one in isolation and averaging over the hidden sign gives the maximally mixed state. A pair still remembers which axis agrees between the two specimens. [Source and training model](../science/axis-learning.md)

Suppose the hidden output axis is $`Z`$ on one qubit. The pair is an equal mixture of the states with computational outcomes 00 and 11. A Bell measurement therefore gives either $`(|00\rangle+|11\rangle)/\sqrt{2}`$ or $`(|00\rangle-|11\rangle)/\sqrt{2}`$, each with probability one half. It assigns probability zero to both Bell states made from 01 and 10. One outcome excludes possibilities. Many examples with different, disclosed input axes can identify the device’s action. Reversing both private signs before each pair leaves this entire experiment unchanged. [Bell-label equation and recovery proof](../science/axis-learning.md)

For many qubits, record two bits per site for the presence of an $`X`$ and a $`Z`$ factor. The pairs 00, 10, 01 and 11 represent $`I,X,Z,Y`$, respectively. Use $`x`$ for the input string and $`Sx`$ for its output under the device. A Bell outcome imposes one parity equation on $`Sx`$. A transpose sign enters whenever the string contains an odd number of $`Y`$ factors. A Clifford preserves Pauli commutation, which makes the change in this transpose sign linear in $`x`$ when expressed as a bit. The learner can therefore pool the parity equations from different input strings into one binary linear system. At full contrast, sufficiently many independent training pairs identify the map with high probability. The stored result is an ordinary classical matrix. [The learning algorithm](../science/axis-learning.md)

## Two calibrations and a choice of order

Now grant the receiver both unsigned axis maps. Allow an unknown Pauli after each reference gate. It can reverse the orientation measured for an individual axis while preserving its name. A calibration uses a positive input eigenstate and an individual gate. Measuring the known output axis reveals one orientation bit. The future input is still concealed and is uniform over $`X,Y,Z`$. Each future word is disclosed before its single test specimen is measured. [Calibration rules](../science/order-calibration.md)

Suppose two calibrations are available. For a preannounced word $`ab`$, choose them to cover one common output direction. Its sign is certain with probability one third. The remaining two directions require a fair guess. Overall success is $`1/3+(2/3)(1/2)=2/3`$.

When either word might arrive, the same two calibrations could cover one direction in each order only if their transported direction returned to itself around the product $`AB`$. In this example the unsigned Hadamard swaps $`X`$ and $`Z`$, and the phase gate swaps $`X`$ and $`Y`$. Their product cycles all three. A pair of calibrations can therefore cover one direction for one order and zero for the other. For equally probable orders the success is $`(2/3+1/2)/2=7/12`$. A third calibration covers one direction in each order, giving $`2/3`$ again. A fourth determines both complete frames. The one-qubit exhaustive calculation searches all adaptive calibration choices and confirms all four scores. [General theorem](../science/order-calibration.md) · [Reproduce the example](../verification/README.md)

## From the example to the resource claim

When a whole first register can wait for its partner, the Bell measurement gives joint evidence about an unknown axis in every ideal training pair. Immediate measurement forces the receiver to commit to a measurement with incomplete knowledge of that axis. Classical records may retain every earlier result. The sample lower bound averages over uniformly random gate dictionaries and bounds the information those records can supply about a fresh composed readout. Separately, the known-axis calibration calculation counts exactly which output orientations the training has fixed. These two arguments explain different stages of the receiver. [Inter-arrival memory and samples](../science/memory-sample-tradeoff.md) · [Original-bit lower bound](../science/signed-composition.md) · [Thirty milestones](milestones.md)

Counting training pairs measures physical acquisition cost. Computing products of the learned binary matrices is classical. The efficient binary elimination algorithm uses unit training contrast. At reduced contrast the stated sample rate for nonadaptive recovery can be attained by candidate enumeration, whose running time can grow exponentially. The papers supplying related results and the finite checks have their own reading routes. [Scientific references](../references/README.md) · [Verification scope](../verification/README.md)
