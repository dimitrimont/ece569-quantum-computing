# HW4: Bernstein-Vazirani and Simon's Algorithms

- `BV.ipynb`: Generalized `bv(s)` circuit generator reversing `s` for Qiskit little-endian qubit indexing (`AerSimulator`, `1024/1024` shots recovering `"010101"` and `"10011"`).
- `simons.ipynb` & `simon.py`: Generalized Simon's oracle `oracle(circ, b)` for arbitrary hidden strings `b`. Executed on `b = '10111'` (`2n = 10` qubits, `1024` shots via Aer `SamplerV2`), recovering all 16 bitstrings satisfying `(b . y) mod 2 = 0` (`plot.jpg`).
- `gates/BV.png`, `gates/simons.png`: Circuit diagrams.
