from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Build the circuit
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)   # cancels with previous X on qubit 0
circ.x(1)
circ.measure([0, 1], [0, 1])

# Use a supported circuit simulator backend
backend = AerSimulator()

# Transpile and run
tcirc = transpile(circ, backend)
result = backend.run(tcirc, shots=1024).result()

# Print counts
counts = result.get_counts()
print(counts)


print(tcirc)


{'10': 1024}