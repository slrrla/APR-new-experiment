from qiskit import QuantumCircuit, Aer
from qiskit.circuit.library import Diagonal

qc = QuantumCircuit(3)
# Valid unitary diagonal entries
qc.append(Diagonal([1, 0, 0, 1, 0, 1, 1, 0]), [0, 1, 2])  # Example of a valid unitary diagonal matrix
backend = Aer.get_backend('unitary_simulator')
job = backend.run(qc)
print(job.result().get_unitary(qc, decimals=3))