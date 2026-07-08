from qiskit import *
from qiskit.visualization import *
from qiskit.quantum_info import *

# Create a new state vector initialized to |00⟩
sv = Statevector.from_label('00')

# Create a quantum circuit with 2 qubits
mycircuit = QuantumCircuit(2)
mycircuit.h(0)  # Apply Hadamard gate to qubit 0
mycircuit.cx(0, 1)  # Apply CNOT gate with qubit 0 as control and qubit 1 as target

# Evolve the initial state |00⟩ with the circuit
new_sv = sv.evolve(mycircuit)

# Visualize the resulting state on the Q-sphere
plot_state_qsphere(new_sv.data)