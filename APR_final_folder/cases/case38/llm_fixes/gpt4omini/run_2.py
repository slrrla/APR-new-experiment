from qiskit import *
from qiskit.providers.aer import Aer

# Create a Quantum Circuit with 2 qubits
q1 = QuantumCircuit(2)

# Save initial state
q1.save_statevector('initial_state')
q1.h(0)  # Apply Hadamard gate to qubit 0
q1.save_statevector('after_hadamard')  # Save state after Hadamard
q1.cx(0, 1)  # Apply CNOT gate
q1.save_statevector('final_state')  # Save final state

# Execute the circuit on the Aer simulator
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)

# Retrieve the saved statevectors
result = job.result()
statevectors = result.get_memory()

# Print the saved statevectors
print(statevectors)