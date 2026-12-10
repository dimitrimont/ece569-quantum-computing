import dimod
from dwave.system import DWaveSampler, EmbeddingComposite

# QUBO for 4-qubit CNOT (c = a XOR b) using ancilla d
Q = {
    ('a', 'a'): 1,
    ('b', 'b'): 1,
    ('c', 'c'): 1,
    ('d', 'd'): 4,
    ('a', 'b'): 2,
    ('a', 'c'): -2,
    ('a', 'd'): -4,
    ('b', 'c'): -2,
    ('b', 'd'): -4,
    ('c', 'd'): 4
}

# Use EmbeddingComposite to map our logical variables to physical qubits
try:
    sampler = EmbeddingComposite(DWaveSampler())
    response = sampler.sample_qubo(Q, num_reads=100)

    print("Hardware CNOT Results:")
    print(response.aggregate())
except Exception as e:
    print("Failed to run on D-Wave Hardware (Make sure dwave config is set up):")
    print(e)
