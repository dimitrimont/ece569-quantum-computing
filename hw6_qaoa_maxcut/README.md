# HW6: QAOA for Max-Cut (Simulator and IBM Hardware)

- `qaoa.ipynb`: Builds `rustworkx` graph instances and runs `QAOAAnsatz` / `SparsePauliOp` cost Hamiltonians with COBYLA variational optimization and `ibm_kingston` / `ibm_fez` sampling (`1000` shots).
- Graph inputs: `triangle.in` (3 nodes, 3 edges), `square.in` (4 nodes, 4 edges), `hexagon.in` (6 nodes, 6 edges), `hex-w-rec.in` (6 nodes, 8 edges).
- **NISQ Depth vs Noise Trade-off (`hex-w-rec.in`, `ibm_kingston`)**: `P(max cut = 6)` improves from `0.367` (`reps=1`) to `0.434` (`reps=2`), then degrades to `0.280` (`reps=4`) as two-qubit gate noise overtakes ansatz expressiveness.
