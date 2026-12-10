# Question 6: Proof that a 3-Qubit CNOT (XOR) QUBO is Impossible

We can prove this is mathematically impossible in just three lines by using a universal algebra rule for quadratic equations.

### The Universal Rule
For any 3-variable QUBO equation $E(a,b,c)$, if you completely expand the algebra, the sum of these four specific states will *always* identically equal the sum of the other four states:
`E(1,1,1) + E(0,0,1) + E(1,0,0) + E(0,1,0) == E(0,1,1) + E(1,0,1) + E(1,1,0) + E(0,0,0)`

**Where does this rule come from? (The Algebraic Proof)**
You can prove this identity by simply plugging the states into the standard QUBO polynomial: $E = h_a a + h_b b + h_c c + J_{ab} ab + J_{ac} ac + J_{bc} bc$.

If you sum the Left Side:
* $E(1,1,1) = h_a + h_b + h_c + J_{ab} + J_{ac} + J_{bc}$
* $E(0,0,1) = h_c$
* $E(1,0,0) = h_a$
* $E(0,1,0) = h_b$
* **Left Side Total = $2h_a + 2h_b + 2h_c + J_{ab} + J_{ac} + J_{bc}$**

If you sum the Right Side:
* $E(0,1,1) = h_b + h_c + J_{bc}$
* $E(1,0,1) = h_a + h_c + J_{ac}$
* $E(1,1,0) = h_a + h_b + J_{ab}$
* $E(0,0,0) = 0$
* **Right Side Total = $2h_a + 2h_b + 2h_c + J_{ab} + J_{ac} + J_{bc}$**

Because the algebra of both sides sums to the exact same terms, the identity is mathematically guaranteed for *any* 3-qubit system, regardless of what the $h$ and $J$ variables actually are!

### The Proof by Contradiction
To program an XOR gate into a quantum computer, we require the 4 **VALID** states (the right side of the equation) to drop to an energy of `0`. We require the 4 **INVALID** states (the left side of the equation) to be pushed to a higher energy (`>0`) so the computer avoids them.

If we plug those requirements into our universal rule, we get:
`(>0) + (>0) + (>0) + (>0) = 0 + 0 + 0 + 0`

Which simplifies to:
`[A strictly positive number] = 0`

**Conclusion:**
This is an immediate mathematical contradiction (e.g., asserting that $4 = 0$). It is physically impossible to satisfy this equation. Therefore, we have proven that a 3-qubit QUBO cannot represent an XOR gate without introducing a 4th helper qubit to break the symmetry.
