# QUBO Formulations for Standard Logic Gates

In quantum annealing, we do not have traditional logic gates (like in a classical CPU). Instead, we must define an **Energy Penalty Equation (Hamiltonian)** that mathematically forces the qubits to settle into the correct truth table states by assigning them the lowest possible energy (usually `0`).

Because QUBO (Quadratic Unconstrained Binary Optimization) equations can only have linear terms (e.g., $a$) and quadratic terms (e.g., $ab$), we are limited to 2-body interactions. We cannot use 3-body terms like $abc$.

Here is the "standard library" of QUBO logic gates, the plain-English logic they follow, and how their math is derived.

---

## 1. The NOT Gate (2 Qubits)
* **Logic:** The output is always the exact opposite of the input. If input is 1, output is 0.
* **Inputs:** $a$
* **Output:** $c$

**Truth Table:**
| a | c | Energy |
|---|---|---|
| 0 | 1 | 0 |
| 1 | 0 | 0 |

**Derivation:**
We want a penalty when $a$ and $c$ are the same. A simple penalty equation is $(a + c - 1)^2$. 
If we expand this and apply the QUBO binary rule ($a^2 = a$), we get:
$E = a^2 + c^2 + 1 + 2ac - 2a - 2c$
$E = a + c + 1 + 2ac - 2a - 2c$

**Final QUBO Equation:**
$$E = 1 - a - c + 2ac$$

---

## 2. The AND Gate (3 Qubits)
* **Logic:** The output is `1` ONLY if BOTH input `a` AND input `b` are `1`. If either input is `0`, the output is `0`.
* **Inputs:** $a, b$
* **Output:** $c$

**Truth Table:**
| a | b | c | Energy |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 |

**Derivation:**
If we tried to write this as $E = (c - ab)^2$, expanding it creates a $abc$ term, which is physically impossible to map to a 2-qubit coupler. 
Instead, we solve a system of linear equations to find coefficients that make the valid states equal $0$ and invalid states $> 0$.

**Final QUBO Equation:**
$$E = ab - 2ac - 2bc + 3c$$

---

## 3. The NAND Gate (3 Qubits)
* **Logic:** The exact opposite of an AND gate (Not-AND). The output is `0` ONLY if BOTH inputs are `1`. Otherwise, the output is `1`.
* **Inputs:** $a, b$
* **Output:** $c$

**Truth Table:**
| a | b | c | Energy |
|---|---|---|---|
| 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 |

**Derivation:**
To flip the output of the AND gate, we take the AND QUBO equation and mathematically substitute the output variable $c$ with $(1 - c)$.
$E = ab - 2a(1-c) - 2b(1-c) + 3(1-c)$
Expanding and grouping the terms gives us the final equation.

**Final QUBO Equation:**
$$E = ab + 2ac + 2bc - 2a - 2b - 3c + 3$$

---

## 4. The OR Gate (3 Qubits)
* **Logic:** The output is `1` if AT LEAST ONE of the inputs is `1`. It only outputs `0` if both inputs are `0`.
* **Inputs:** $a, b$
* **Output:** $c$

**Truth Table:**
| a | b | c | Energy |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 |

**Derivation:**
Similar to the AND gate, we use linear algebra to find coefficients that satisfy the 4 valid states without requiring any 3-body $abc$ terms. 

**Final QUBO Equation:**
$$E = a + b + c + ab - 2ac - 2bc$$

---

## 5. The NOR Gate (3 Qubits)
* **Logic:** The exact opposite of an OR gate (Not-OR). The output is `1` ONLY if BOTH inputs are `0`. If any input is a `1`, the output is `0`.
* **Inputs:** $a, b$
* **Output:** $c$

**Truth Table:**
| a | b | c | Energy |
|---|---|---|---|
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 0 |

**Derivation:**
Just like the NAND gate, we take the OR QUBO equation and mathematically substitute the output variable $c$ with $(1 - c)$.
$E = a + b + (1-c) + ab - 2a(1-c) - 2b(1-c)$
Expanding and grouping the terms flips the output logic.

**Final QUBO Equation:**
$$E = ab + 2ac + 2bc - a - b - c + 1$$

---

## 6. The XOR / CNOT Gate (4 Qubits)
* **Logic:** The "Exclusive OR" gate. The output is `1` if the inputs are DIFFERENT (one is `1`, the other is `0`). The output is `0` if the inputs are THE SAME (both `0` or both `1`).
* **Inputs:** $a, b$
* **Output:** $c$

**Truth Table:**
| a | b | c | Energy |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 |

**The Linearity Problem (Why it needs 4 qubits):**
Notice the symmetry in the XOR truth table. If you try to solve a system of linear equations for these 4 states using only 3 variables ($a, b, c$), the equations contradict each other. **It is mathematically impossible to write a 2-body QUBO equation for XOR using only 3 qubits.**

To fix this, we introduce a hidden **Ancilla (helper) qubit**, $d$. Its only job is to act as a mathematical shock-absorber.

**Derivation:**
We use the base equation $E = (a + b - c - 2d)^2$. 
If we expand this polynomial:
$E = a^2 + b^2 + c^2 + 4d^2 + 2ab - 2ac - 4ad - 2bc - 4bd + 4cd$

Apply the QUBO rule ($x^2 = x$):
**Final QUBO Equation:**
$$E = a + b + c + 4d + 2ab - 2ac - 4ad - 2bc - 4bd + 4cd$$

By adding the 4th qubit ($d$), we successfully mapped a non-linear logic gate into a linear QUBO system!
