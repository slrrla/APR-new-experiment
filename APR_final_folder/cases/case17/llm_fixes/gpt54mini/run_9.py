from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Build circuit
qc = QuantumCircuit(3, 3, name="circuit")
qc.x(0)
qc.measure([1, 0, 2], [1, 0, 2])

# Use a shot-based simulator backend
backend = AerSimulator()
result = backend.run(qc, shots=1).result()

print("counts =", result.get_counts())