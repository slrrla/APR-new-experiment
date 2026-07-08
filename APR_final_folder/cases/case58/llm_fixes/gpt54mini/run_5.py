from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.circuit.library import Diagonal

qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])

backend = Aer.get_backend("unitary_simulator")
job = backend.run(qc)
result = job.result()

print(result.get_unitary(decimals=3))
