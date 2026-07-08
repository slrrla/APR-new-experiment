from qiskit import QuantumCircuit, Aer, execute

# Create a quantum circuit with 2 qubits
q1 = QuantumCircuit(2)

# Save initial state
q1.save_statevector(label='initial_state')

# Apply Hadamard gate
q1.h(0)

# Save state after Hadamard
q1.save_statevector(label='after_hadamard')

# Apply CNOT gate
q1.cx(0, 1)

# Save state after CNOT (also a final state)
q1.save_statevector(label='final_state')

# Execute the circuit
backend = Aer.get_backend('aer_simulator')
job = execute(q1, backend=backend, shots=1024)

# Retrieve the saved statevectors
statevectors = job.result().get_statevector('final_state')