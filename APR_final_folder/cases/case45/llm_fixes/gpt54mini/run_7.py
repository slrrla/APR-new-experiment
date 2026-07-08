from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Create a 1-qubit circuit
qc = QuantumCircuit(1)

# Use an Aer statevector simulator backend
backend = AerSimulator(method="statevector")

# Transpile for the backend and run
tqc = transpile(qc, backend)
job = backend.run(tqc)
result = job.result()

# Retrieve the statevector
statevector = result.get_statevector(tqc)
print(statevector)