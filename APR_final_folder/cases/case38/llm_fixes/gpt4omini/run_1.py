from qiskit import QuantumCircuit, Aer, transpile, assemble, execute

# Create a Quantum Circuit with 2 qubits
q1 = QuantumCircuit(2)

# Save initial state
q1.save_statevector(label='initial_state')
# Apply Hadamard gate
q1.h(0)
# Save state after Hadamard
q1.save_statevector(label='hadamard_state')
# Apply CNOT gate
q1.cx(0, 1)
# Save state after CNOT (also a final state)
q1.save_statevector(label='final_state')

# Transpile the circuit for the Aer simulator
q1 = transpile(q1, Aer.get_backend('aer_simulator'))

# Assemble the circuit into a quantum job
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)

# Retrieve the results
result = job.result()

# Get each saved statevector
initial_state = result.get_statevector('initial_state')
hadamard_state = result.get_statevector('hadamard_state')
final_state = result.get_statevector('final_state')

print("Initial State:", initial_state)
print("State after Hadamard:", hadamard_state)
print("Final State after CNOT:", final_state)