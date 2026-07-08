from qiskit import QuantumCircuit
from qiskit.circuit.library import Diagonal
from qiskit_aer import Aer

qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])

backend = Aer.get_backend("unitary_simulator")
job = backend.run(qc)
unitary = job.result().get_unitary(qc, decimals=3)

print(unitary)
