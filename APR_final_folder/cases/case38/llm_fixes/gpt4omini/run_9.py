from qiskit import QuantumCircuit, Aer, execute

# Create a quantum circuit with 2 qubits
q1 = QuantumCircuit(2)

# Apply a Hadamard gate to the first qubit
q1.h(0)

# Apply a CNOT gate with the first qubit as control and the second as target
q1.cx(0, 1)

# Use save_statevector to save the state after the operations
q1.save_statevector()

# Execute the circuit using the Aer simulator backend
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)

# Retrieve the saved statevector from the results
statevectors = job.result().get_statevector(q1)

print(statevectors)