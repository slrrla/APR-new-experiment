from qiskit import QuantumCircuit, Aer, execute
from qiskit.circuit.library import Diagonal

qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1]), [0, 1, 2])  # Adjusted to 4 elements for 3 qubits
backend = Aer.get_backend('unitary_simulator')
job = execute(qc, backend)  # Fixed the execution method
print(job.result().get_unitary(qc, decimals=3))