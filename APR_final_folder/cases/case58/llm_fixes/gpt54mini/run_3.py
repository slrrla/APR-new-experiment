from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.circuit.library import Diagonal

qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])

# Decompose before simulation to avoid unitary-simulator compatibility issues
qc = qc.decompose()

backend = Aer.get_backend('unitary_simulator')
result = backend.run(qc).result()

print(result.get_unitary(qc, decimals=3))
