# HW5: Grover's Search with Quantum Counting and Quantum Teleportation

- `grover.ipynb`:
  - Applies Iterative Phase Estimation (IPE) quantum counting (`200` shots) to determine `M = 4` marked states out of `N = 8` (`theta = pi/2`).
  - Expands the search register (`2N = 16`, `theta = pi/3`) so `R = 1` Grover iteration achieves `100%` ideal hit probability across `{0000, 0011, 0100, 0111}` (and demonstrates over-rotation at `R = 2`).
  - Hardware run on `ibm_marrakesh` (`8192` shots) achieves **Hellinger fidelity `0.7864`**.
- `tele_hello.py` & `tele_hello_output.txt`: Teleports ASCII text bit-by-bit over 3-qubit Bell pairs with classical feedforward (`if_test`). Clean transmission reproduces `"hello, quantum"`; intercepting every 10th bit with an eavesdropper (`eve=True`) yields `"h%lln,\`aq\`ntui"` due to ~50% random bit corruption.
