from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Diagonal

qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])

backend = Aer.get_backend("unitary_simulator")

# Transpile to supported basis gates before simulation
tqc = transpile(qc, backend)

job = backend.run(tqc)
unitary = job.result().get_unitary(tqc, decimals=3)
print(unitary)


from qiskit import QuantumCircuit
from qiskit.circuit.library import Diagonal
from qiskit.quantum_info import Operator

qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])

print(Operator(qc).data)