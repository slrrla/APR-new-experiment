import qiskit
from qiskit import QuantumCircuit, Aer
from qiskit.circuit.library import Diagonal

# Create a 3-qubit quantum circuit
qc = QuantumCircuit(3)

# Proper diagonal matrix, ensuring it has 2^3 = 8 entries
# Example: Identity matrix for 3 qubits (you can modify the values as per your requirement)
diagonal_values = [1, 1, 1, 1, 1, -1, 1, 1]
qc.append(Diagonal(diagonal_values), [0, 1, 2])

# Use the Aer simulator backend
backend = Aer.get_backend('unitary_simulator')
job = backend.run(qc)
print(job.result().get_unitary(qc, decimals=3))