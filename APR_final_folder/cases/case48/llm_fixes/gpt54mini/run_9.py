from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Build the circuit
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# Use a circuit simulator instead of the deprecated pulse workflow
backend = AerSimulator()

# Transpile for the simulator and run
tcirc = transpile(circ, backend)
result = backend.run(tcirc, shots=1).result()

print(result.get_counts())