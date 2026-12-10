# ECE 569: Quantum Computing Algorithms, Annealing, and Hardware Experiments

Coursework portfolio covering QUBO formulations, D-Wave simulated annealing, Clifford+T gate decomposition, quantum arithmetic, foundational oracle algorithms, quantum teleportation, and NISQ hardware QAOA benchmarks on IBM Quantum (`ibm_kingston`, `ibm_marrakesh`, `ibm_fez`).

For the team capstone comparing physical qubits, Steane `[[7,1,3]]`, and rotated surface `[[9,1,3]]` codes across 12.2M+ simulated shots and 592 passing tests, see the companion repository `quantum-error-detection`.

## Modules

| Directory | Topics | Key Results & Engineering Highlights |
|---|---|---|
| [hw1_qubo_cnot_and_map_coloring/](hw1_qubo_cnot_and_map_coloring/README.md) | 4-qubit CNOT QUBO, 3-qubit impossibility proof, 21-region Map Coloring | Verified 3-qubit XOR impossibility proof; `99/99` ground-state CNOT hits; chromatic number `3` across 21 US/Canada border states/provinces (`37` edges) |
| [hw2_qubo_chaining_and_gates/](hw2_qubo_chaining_and_gates/README.md) | Chained 4-CNOT QUBO (13 vars), 5-NAND XOR QUBO, Bell state | Exact solver verification (`energy == 0.0`) across all valid chained CNOT states and the 4 XOR truth-table rows |
| [hw3_circuits_adders_and_kickback/](hw3_circuits_adders_and_kickback/README.md) | Clifford+T Toffoli, 4-bit ripple-carry & 32-qubit parallel adders, Phase Kickback, `HZH = X` | `1e-16` Toffoli unitary match; `StatevectorSampler` ~64 GB RAM crash on 32 qubits + `matrix_product_state` recovery (`test_mps.py`); `ibm_kingston` phase kickback run |
| [hw4_bv_and_simons/](hw4_bv_and_simons/README.md) | Bernstein-Vazirani (`bv`), Simon's algorithm (`oracle`, Qiskit little-endian alignment) | 1024/1024 exact BV secret recovery; 10-qubit Simon's run recovering all 16 bitstrings orthogonal to `10111` |
| [hw5_grover_and_teleportation/](hw5_grover_and_teleportation/README.md) | Grover search + IPE Quantum Counting, Quantum Teleportation with eavesdropper | IPE counts `M = 4` marked states; `ibm_marrakesh` (`8192` shots) achieves `0.7864` Hellinger fidelity; Eve interception corrupts teleported text (~50% bit flip rate) |
| [hw6_qaoa_maxcut/](hw6_qaoa_maxcut/README.md) | QAOA for Max-Cut (`triangle`, `square`, `hexagon`, `hex-w-rec`) | COBYLA angle tuning + `ibm_kingston` / `ibm_fez` depth sweep (`reps = 1, 2, 4`): `P(max cut)` peaks at `0.434` (`reps=2`) before falling to `0.280` (`reps=4`) under NISQ noise |
