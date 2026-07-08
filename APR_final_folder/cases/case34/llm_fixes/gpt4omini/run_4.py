from qiskit import QuantumCircuit, Aer, transpile
from qiskit.visualization import plot_state_qsphere
from qiskit.quantum_info import Statevector

# Create a quantum circuit with 2 qubits
mycircuit = QuantumCircuit(2)

# Apply a Hadamard gate to the first qubit
mycircuit.h(0)

# Apply a CNOT gate with the first qubit as control and second as target
mycircuit.cx(0, 1)

# Initialize the quantum state |01⟩ as the initial state
initial_state = Statevector.from_label('01')

# Evolve the initial state using the created circuit
new_sv = initial_state.evolve(mycircuit)

# Plot the evolved state in a Q-sphere representation
plot_state_qsphere(new_sv.data)