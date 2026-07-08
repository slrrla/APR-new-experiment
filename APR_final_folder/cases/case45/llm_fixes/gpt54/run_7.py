from qiskit import QuantumCircuit
from qiskit_aer import Aer

# Create a 1-qubit circuit
qc = QuantumCircuit(1)

# Get the statevector simulator backend
backend = Aer.get_backend("statevector_simulator")

# Run the circuit
job = backend.run(qc)
result = job.result()

# Retrieve the statevector
statevector = result.get_statevector(qc)
print(statevector)