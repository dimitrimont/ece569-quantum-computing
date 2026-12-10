# HW1: CNOT QUBO, 3-Qubit XOR Impossibility, and North America Border Map Coloring

- `proof.tex` / `three_qubit_xor_impossibility.md`: Formal proof that no 3-variable quadratic binary polynomial can represent `c = a XOR b` (`E(1,1,1) < 0` contradiction via sum-of-energies parity identity), motivating the 4-qubit ancilla formulation `E = (a + b - c - 2d)^2`.
- `qubo_logic_gates.md`: Penalty Hamiltonians for NOT, AND, NAND, OR, NOR, and 4-qubit XOR/CNOT.
- `cnot_sim.py`: Runs `neal.SimulatedAnnealingSampler` (`99` reads) on the 4-qubit CNOT QUBO, hitting `energy == 0.0` on all 99 samples across the 4 valid truth-table states.
- `cnot_hw.py`: Hardware submission template using `EmbeddingComposite(DWaveSampler())`.
- `map_coloring.py` & `output.txt`: Extends D-Wave's `map-coloring` CSP formulation to **21 US/Canada international border states and provinces** across **37 shared borders**, sweeping `num_colors` from `5` down to `1` and identifying the true chromatic number (`3` colors, `energy == 0.0`; `2` colors fails at `energy == 10.0`).
