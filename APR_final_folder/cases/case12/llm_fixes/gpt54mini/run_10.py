from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Create a 2-qubit circuit
qc = QuantumCircuit(2, 2)

# Put both qubits into superposition
qc.h([0, 1])

# Measure qubits into the existing classical bits
qc.measure([0, 1], [0, 1])

# Simulate
backend = AerSimulator()
result = backend.run(qc).result()

print(result.get_counts())