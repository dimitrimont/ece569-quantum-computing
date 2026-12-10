# HW2: QUBO Gate Chaining, 5-NAND XOR, and Bell State Preparation

- `hw2_quantum_gates.ipynb`:
  - `add_cnot(Q, c, t_in, t_out, a)`: Chains 4 CNOT gates into a 13-variable BQM verified via `dimod.ExactSolver()`.
  - `add_nand(Q, in1, in2, out)`: Chains 5 NAND gates (offset `15.0`) to implement `x XOR y` in QUBO form, verified exhaustively at `energy == 0.0` exclusively on the 4 XOR truth-table inputs.
  - Dirac notation and entanglement verification (`(|00> - |01> - |10> + |11>)/2 = |-> (x) |->`).
- `state.py`: Qiskit circuit preparing the Bell state `|Phi-> = (|00> - |11>)/sqrt(2)`.
