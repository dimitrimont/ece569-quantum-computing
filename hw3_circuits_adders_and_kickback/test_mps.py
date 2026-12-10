from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
from qiskit_aer.primitives import SamplerV2
import sys

def toffoli(circ, control_1, control_2, target):
    circ.h(target)
    circ.cx(control_2, target)
    circ.tdg(target)
    circ.cx(control_1, target)
    circ.t(target)
    circ.cx(control_2, target)
    circ.tdg(target)
    circ.cx(control_1, target)
    circ.t(target)
    circ.h(target)
    circ.t(control_1)
    circ.t(control_2)
    circ.cx(control_1, control_2)
    circ.tdg(control_2)
    circ.cx(control_1, control_2)

def full_adder(circ, a, b, c, cout):
    toffoli(circ, a, b, cout)
    circ.cx(a, b)
    toffoli(circ, b, c, cout)
    circ.cx(b, c)

def n_bit_adder(circ, a_reg, b_reg, c_reg):
    n = len(a_reg)
    for i in range(n):
        full_adder(circ, a_reg[i], b_reg[i], c_reg[i], c_reg[i+1])

def parallel_adder(circ, num1, num2, num3, num4, sum12, sum34, final_sum):
    n_bit_adder(circ, num1, num2, sum12)
    n_bit_adder(circ, num3, num4, sum34)
    n_bit_adder(circ, sum12, sum34, final_sum)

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
    circ.h(n3[i])
    circ.h(n4[i])

parallel_adder(circ, n1, n2, n3, n4, s12, s34, final_s)
circ.measure(final_s, cr)

print("Starting simulation...")
try:
    backend = AerSimulator(method='matrix_product_state')
    sampler = SamplerV2(backend=backend)
    job = sampler.run([circ], shots=100) # test with 100 first
    res = job.result()
    print("Success with MPS!")
except Exception as e:
    print(f"Error: {e}")
from qiskit import transpile
from qiskit_aer import AerSimulator
print("Transpiling and running...")
backend = AerSimulator(method='matrix_product_state')
t_circ = transpile(circ, backend)
job = backend.run(t_circ, shots=4096)
counts = job.result().get_counts()
print(f"Success! Keys found: {len(counts)}")
