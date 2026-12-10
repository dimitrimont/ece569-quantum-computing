from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
import sys

# ... omitting function defs for brevity, I can just build a dummy 32 qubit circuit with H gates
n1 = QuantumRegister(4, 'n1')
n2 = QuantumRegister(4, 'n2')
n3 = QuantumRegister(4, 'n3')
n4 = QuantumRegister(4, 'n4')
s12 = QuantumRegister(5, 'sum12')
s34 = QuantumRegister(5, 'sum34')
final_s = QuantumRegister(6, 'final')
cr = ClassicalRegister(6, 'output')

circ = QuantumCircuit(n1, n2, n3, n4, s12, s34, final_s, cr)
for i in range(4):
    circ.h(n1[i])
    circ.h(n2[i])
circ.measure(final_s, cr)

print("Starting simulation...")
try:
    backend = AerSimulator(method='matrix_product_state')
    t_circ = transpile(circ, backend)
    job = backend.run(t_circ, shots=100)
    res = job.result()
    print("Success with MPS!")
except Exception as e:
    print(f"Error: {e}")
