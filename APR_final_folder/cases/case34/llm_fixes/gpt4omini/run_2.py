from qiskit import *
from qiskit.visualization import *
from qiskit.quantum_info import *

# Define the initial state for 2 qubits (|01⟩)
sv = Statevector.from_label('01')
mycircuit = QuantumCircuit(2)
mycircuit.h(0)  # Apply a Hadamard gate to the first qubit
mycircuit.cx(0, 1)  # Apply a CNOT gate with the first qubit as control and second as target

# Evolve the state vector using the circuit
new_sv = sv.evolve(mycircuit)

# Visualize the new state vector in Q-sphere
plot_state_qsphere(new_sv)