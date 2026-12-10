# Question 2
#Dimitri Montgomery
# ECE 569


from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

sim = AerSimulator()


def teleport(bit, eve=False):
    qc = QuantumCircuit(3, 3)
    if bit:
        qc.x(0)              # alice's bit on q0
    qc.h(1)
    qc.cx(1, 2)              # bell pair: q1 Alice, q2 Bob
    qc.cx(0, 1)
    qc.h(0)
    qc.measure([0, 1], [0, 1])
    if eve:
        qc.measure(2, 2)     # eve measures Bobs qubit
        qc.reset(2)
    with qc.if_test((qc.clbits[1], 1)):
        qc.x(2)
    with qc.if_test((qc.clbits[0], 1)):
        qc.z(2)
    qc.measure(2, 2)
    result = sim.run(qc, shots=1).result().get_counts()
    return int(list(result)[0][0])


def send(text, eve=False):
    bits = ''.join(format(ord(c), '08b') for c in text)
    out = ''.join(str(teleport(int(b), eve and i % 10 == 9)) for i, b in enumerate(bits))
    return ''.join(chr(int(out[i:i + 8], 2)) for i in range(0, len(out), 8))


print("Input by Alice (string): ")
print(send(input()))
print("Input by Alice (string): ")
print(send(input(), eve=True))
print("X=50% because Eves measurement makes Bobs bit random.")
