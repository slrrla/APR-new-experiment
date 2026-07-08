from qiskit import QuantumCircuit, Aer

# Create a Quantum Circuit with 3 qubits
qc = QuantumCircuit(3)

# Create a Diagonal gate with the specified diagonal elements
diagonal_gate = Diagonal([1, 1, -1, 1, 1, 1, 1, 1])

# Append the Diagonal gate to the circuit on the specified qubits
qc.append(diagonal_gate, [0, 1, 2])

# Use the Aer simulator to run the quantum circuit
backend = Aer.get_backend('unitary_simulator')
job = backend.run(qc)

# Print the unitary matrix of the circuit
print(job.result().get_unitary(qc, decimals=3))