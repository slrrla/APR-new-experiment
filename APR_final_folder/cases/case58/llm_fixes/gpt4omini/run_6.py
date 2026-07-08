from qiskit import QuantumCircuit, Aer
from qiskit.circuit.library import Diagonal

qc = QuantumCircuit(3)
# Correcting the diagonal values to have 8 entries
qc.append(Diagonal([1, 1, -1, 1, 1, -1, -1, 1]), [0, 1, 2])
backend = Aer.get_backend('unitary_simulator')  # Ensure the backend is correct
job = backend.run(qc)
print(job.result().get_unitary(qc, decimals=3))