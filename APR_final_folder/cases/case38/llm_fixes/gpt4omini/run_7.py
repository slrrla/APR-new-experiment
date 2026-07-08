from qiskit import QuantumCircuit, Aer, execute

# Create quantum circuit with 2 qubits
q1 = QuantumCircuit(2)

# Save initial state
q1.save_statevector(label='initial_state')

# Apply Hadamard gate
q1.h(0)
# Save state after Hadamard
q1.save_statevector(label='after_hadamard')

# Apply CNOT gate
q1.cx(0, 1)
# Save final state
q1.save_statevector(label='final_state')

# Execute the circuit using the Aer simulator
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)
statevectors = job.result().get_statevector()

# Retrieve and print the statevectors
initial_state = job.result().get_statevector('initial_state')
after_hadamard_state = job.result().get_statevector('after_hadamard')
final_state = job.result().get_statevector('final_state')

print("Initial state:", initial_state)
print("State after Hadamard:", after_hadamard_state)
print("Final state:", final_state)