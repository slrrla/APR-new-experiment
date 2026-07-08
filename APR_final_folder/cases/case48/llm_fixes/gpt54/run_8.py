from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Build the circuit
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)   # cancels with previous X on qubit 0
circ.x(1)
circ.measure([0, 1], [0, 1])

# Use a circuit simulator instead of deprecated pulse simulation APIs
backend = AerSimulator()

# Transpile for the simulator backend
tcirc = transpile(circ, backend)

# Run the simulation
result = backend.run(tcirc, shots=1024).result()
counts = result.get_counts()

print(counts)