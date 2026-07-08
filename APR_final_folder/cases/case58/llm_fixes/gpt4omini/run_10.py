import qiskit
from qiskit import QuantumCircuit, Aer
from qiskit.circuit.library import Diagonal

# Define a valid diagonal matrix for 3 qubits
qc = QuantumCircuit(3)
# Example diagonal gate with 8 elements (2^3 = 8)
qc.append(Diagonal([1, 1, 1, 1, 1, -1, 1, 1]), [0, 1, 2])  
backend = Aer.get_backend('aer_simulator')  # Updated backend name
job = backend.run(qc)
print(job.result().get_unitary(qc, decimals=3))