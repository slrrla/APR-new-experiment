from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Build the circuit
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# Use a circuit simulator
backend = AerSimulator()

# Transpile for the simulator
tcirc = transpile(circ, backend)

# Run
result = backend.run(tcirc, shots=1024).result()
counts = result.get_counts()

print(counts)