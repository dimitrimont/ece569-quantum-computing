# HW3: Clifford+T Toffoli, Quantum Adders, MPS Simulation, and Phase Kickback

- `toffoli.ipynb`: 15-gate Clifford+T Toffoli decomposition (`2 H, 6 CX, 4 T, 3 Tdg`) verified against `qiskit.quantum_info.Operator` up to `1e-16` floating tolerance and `StatevectorSampler` (`100/100` shots per computational input).
- `add.ipynb`: 4-bit + 4-bit ripple-carry quantum adder (`13` qubits) evaluated in equal superposition (`4096` shots, all 31 sum states `0..30`).
- `padd.ipynb`, `test_mps.py`, `test_mps2.py`: 4-operand 4-bit parallel tree adder (`32` qubits). Executing `StatevectorSampler` in `padd.ipynb` triggered a kernel crash from the ~$2^{32}$ complex128 statevector memory footprint (~64 GB); `test_mps.py` and `test_mps2.py` resolve this using `AerSimulator(method='matrix_product_state')`.
- `phase.ipynb`: Compares `CX(0,1)` vs `CP(-pi/2, 0, 1)` phase kickback using Bloch sphere visualization, `StatevectorSampler` (`500` shots), and real IBM Quantum hardware (`ibm_kingston`).
- `equiv.ipynb`: Matrix proof of `H Z H = X`.
