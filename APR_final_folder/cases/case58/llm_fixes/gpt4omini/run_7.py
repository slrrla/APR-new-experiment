from qiskit import QuantumCircuit, Aer
from qiskit.circuit.library import Diagonal

qc = QuantumCircuit(3)
# Create a proper Diagonal gate with the correct size
diagonal_gate = Diagonal([1, 1, -1, 1, 1, 1, 1, 1])
qc.append(diagonal_gate, [0, 1, 2])
backend = Aer.get_backend('unitary_simulator')
job = backend.run(qc)
print(job.result().get_unitary(qc, decimals=3))