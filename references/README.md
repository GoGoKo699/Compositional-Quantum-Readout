# Related work and bibliography

The source supplies individual-gate outputs in high-rank Pauli eigenspaces. The input setting is public, and the two preparations of each pair share a private sign. At test the bit is carried by one newly prepared register that has passed through a sequence of gates. These access conditions determine how closely earlier results apply. [Physical model](../science/README.md)

## Educational anchor

**Daniel Gottesman.** “The Heisenberg Representation of Quantum Computers” (1998 preprint). Sections 2–4 and Table 1 develop conjugation of Pauli operators by elementary Clifford gates. Section 5 introduces stabilizer eigenspaces. A gate description makes these updates classically computable. In this benchmark training supplies physical states, and the reader must first acquire that description from them. [1998 version](https://arxiv.org/abs/quant-ph/9807006v1) · [Worked bridge](../learning/bridge.md)

## Learning directions and processes

1. **Jeroen Dehaene and Bart De Moor.** “Clifford group, stabilizer states, and linear and quadratic operations over GF(2).” *Physical Review A* **68**, 042318 (2003). The binary symplectic action and its extra sign data are the algebra behind the local reconstruction and calibration proofs. [Paper](https://doi.org/10.1103/PhysRevA.68.042318)

2. **Ashley Montanaro.** “Learning stabilizer states by Bell sampling” (2017). Bell measurements on pairs of copies identify an unknown pure stabilizer state from a linear number of copies. In this experiment the disclosed direction varies across pairs. Each pair provides one constraint on the same unknown transformation. [Paper](https://arxiv.org/abs/1707.04012)

3. **Matthias C. Caro.** “Learning Quantum Processes and Hamiltonians via the Pauli Transfer Matrix.” *ACM Transactions on Quantum Computing* **5**, Article 14 (2024). Choi-state copies enable learning Pauli transfer matrices and predicting output expectations in several regimes. The paired-output model here gives access only to the specified physical preparations, and asks the trained reader to measure a new signal. [Paper](https://doi.org/10.1145/3670418)

4. **Timothy Skaras and Paul Ginsparg.** “Process Tomography for Clifford Unitaries.” *Physical Review A* **113**, 012414 (2026). Their protocol recovers a full Clifford with a linear number of chosen forward queries. A learner supplied with passive paired examples cannot choose such query states. The sample costs of these two models count different physical resources. [Paper](https://arxiv.org/abs/2505.08069)

## Memory, test information and noise

5. **Sitan Chen, Jordan Cotler, Hsin-Yuan Huang and Jerry Li.** “Exponential separations between learning with and without quantum memory” (2021). This work gives memory-dependent separations for learning properties of states and processes. The comparison includes experiments with adaptive classical records. Our test uses two separately learned gates and one binary decision on a fresh specimen. [Paper](https://arxiv.org/abs/2111.05881)

6. **Sitan Chen, Weiyuan Gong and Qi Ye.** “Optimal tradeoffs for estimating Pauli observables” (FOCS 2024). Bell measurements and bounded-memory lower bounds characterize the cost of estimating many observables of a fixed state. In the present model every pair can have a different Pauli direction, related by a common gate. Here quantum memory resets after each pair. The tight result concerns pair settings chosen independently of preceding outcomes. Different tasks and memory models prevent using the fixed-state lower bound as a converse for this held-out composition. [Paper](https://arxiv.org/abs/2404.19105) · [Sample bounds](../science/memory-sample-tradeoff.md)

7. **Hsin-Yuan Huang, Richard Kueng and John Preskill.** “Information-theoretic bounds on quantum advantage in machine learning.” *Physical Review Letters* **126**, 190505 (2021). They compare prediction of properties of a physical experiment at classical settings under worst-case and average-case criteria. In the held-out test here, the same classical setting is compatible with either bit. The test specimen supplies the additional information. [Paper](https://arxiv.org/abs/2101.02464)

8. **Senrui Chen et al.** “The learnability of Pauli noise.” *Nature Communications* **14**, 52 (2023). The authors characterize identifiable parameters and gauge freedoms in Pauli noise associated with Clifford gates. The sign uncertainty in our calibration problem comes from ideal Clifford lifts sharing a symplectic action. [Paper](https://doi.org/10.1038/s41467-022-35759-4) · [Sign calibration](../science/order-calibration.md)

9. **Jordan Cotler, Weiyuan Gong and Ishaan Kannan.** “Noisy quantum learning theory.” *Nature Communications* **17**, 6979 (2026). Their physical noise model quantifies how imperfect copies affect Pauli-learning separations. Our visibility parameter controls the amplitude of one Pauli direction in a prepared specimen. Translating per-qubit device noise and coherent-storage time into that parameter requires a noise model for the implementation. [Paper](https://doi.org/10.1038/s41467-026-73693-x)

The primary literature establishes the Clifford representation, Bell sampling and memory advantages for related tasks. The proofs here combine a passive, labelled source with an unseen composed measurement and derive exact calibration costs for either possible order. This comparison does not establish priority for that combination.
