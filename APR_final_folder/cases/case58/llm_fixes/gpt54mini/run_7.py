from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import Diagonal
from qiskit_aer import AerSimulator

# 3-qubit diagonal gate => 2^3 = 8 diagonal entries
qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])

backend = AerSimulator(method="unitary")
tqc = transpile(qc, backend)

result = backend.run(tqc).result()
unitary = result.get_unitary(tqc)

print(unitary)