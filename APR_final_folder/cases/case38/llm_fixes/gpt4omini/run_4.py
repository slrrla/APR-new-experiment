from qiskit import QuantumCircuit, Aer, execute

# Create a quantum circuit with 2 qubits
q1 = QuantumCircuit(2)

# Save the initial state
q1.save_statevector(label='initial_state')  # Added label for clarity
q1.h(0)  # Apply Hadamard gate to qubit 0
q1.save_statevector(label='after_hadamard')  # Save state after Hadamard
q1.cx(0, 1)  # Apply CNOT gate with control on qubit 0 and target on qubit 1
q1.save_statevector(label='after_cnot')  # Save state after CNOT

# Execute the circuit on the Aer simulator
job = execute(q1, backend=Aer.get_backend('aer_simulator'))
result = job.result()

# Retrieve the saved statevectors
initial_statevector = result.get_statevector(label='initial_state')
after_hadamard = result.get_statevector(label='after_hadamard')
after_cnot = result.get_statevector(label='after_cnot')

# Print the saved statevectors
print("Initial statevector:", initial_statevector)
print("Statevector after Hadamard:", after_hadamard)
print("Statevector after CNOT:", after_cnot)