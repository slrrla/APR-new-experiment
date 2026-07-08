[1, 1, -1, 1, 1, 1, 1, 1]


from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.circuit.library import Diagonal

# 3-qubit phase oracle: all entries must be unit-modulus
diag = [1, 1, -1, 1, 1, 1, 1, 1]

qc = QuantumCircuit(3)
qc.append(Diagonal(diag), [0, 1, 2])

# Use AerSimulator in unitary mode
backend = AerSimulator(method="unitary")

# Transpile for the backend to ensure supported decomposition
tqc = transpile(qc, backend)

result = backend.run(tqc).result()
unitary = result.get_unitary(tqc)

print(unitary.round(3))