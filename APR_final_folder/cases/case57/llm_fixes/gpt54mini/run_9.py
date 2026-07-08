import math
from qiskit import QuantumCircuit

# Build a 4-qubit circuit
qc = QuantumCircuit(4)

repetition = 1
theta = 2 * math.pi * (1 / 8)

# Apply controlled phase rotations from qubits 0,1,2 onto target qubit 3
for j in range(3):
    qc.cp(theta * repetition, j, 3)
    repetition *= 2

# Export QASM in a version-safe way
qasm_str = qc.qasm()
with open("qpe.qasm", "w") as f:
    f.write(qasm_str)

print(qc)