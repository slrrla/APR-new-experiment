from qiskit import *
from qiskit.visualization import *
from qiskit.quantum_info import *

# Initialize the state vector correctly for a two-qubit system
sv = Statevector.from_label('01')
mycircuit = QuantumCircuit(2)
mycircuit.h(0)  # Apply Hadamard gate to qubit 0
mycircuit.cx(0, 1)  # Apply CNOT gate with qubit 0 as control and qubit 1 as target

# Evolve the state vector using the circuit
new_sv = sv.evolve(mycircuit)
# Plot the resulting state on a Q-sphere
plot_state_qsphere(new_sv)