import qiskit_aer
from qiskit import QuantumCircuit, Aer
from qiskit.circuit.library import Diagonal

# Correcting the diagonal values to have proper unitary matrix representation
qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, -1, 1]), [0, 1, 2])  # 8 elements for a 3-qubit circuit
backend = Aer.get_backend('unitary_simulator')
job = backend.run(qc)
print(job.result().get_unitary(qc, decimals=3))