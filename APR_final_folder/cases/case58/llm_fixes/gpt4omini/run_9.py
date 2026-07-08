from qiskit import QuantumCircuit, Aer, transpile

# Create a quantum circuit with 3 qubits
qc = QuantumCircuit(3)

# Correctly instantiate the Diagonal gate with 8 parameters for 3 qubits
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])

# Get the unitary simulator backend
backend = Aer.get_backend('unitary_simulator')

# Transpile the circuit for the backend and run the job
job = backend.run(transpile(qc, backend))

# Print the unitary matrix of the circuit
print(job.result().get_unitary(qc, decimals=3))