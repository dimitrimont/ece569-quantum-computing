from qiskit import QuantumCircuit

# create a Circuit with 2 qubits and 2 classical bits
qc = QuantumCircuit(2, 2)

# put Qubit 0 into superposition
qc.h(0)

#ntangle Qubit 0 and Qubit 1 using CNOT (creates |00> + |11>)
qc.cx(0, 1)

# use a Z-gate to Qubit 0 to flip the sign (changes it to |00> - |11>)
qc.z(0)

# measure both qubits and store 
qc.measure([0, 1], [0, 1])

print(qc.draw())