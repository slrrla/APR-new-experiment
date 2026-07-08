from qiskit import *
from qiskit.visualization import *
from qiskit.quantum_info import *

# Initialize state vector to '00'
sv = Statevector.from_label('00')
mycircuit = QuantumCircuit(2)
mycircuit.h(0)   # Apply Hadamard gate to qubit 0
mycircuit.cx(0, 1)  # Apply CNOT gate with control qubit 0 and target qubit 1
new_sv = sv.evolve(mycircuit)  # Evolve the state vector using the circuit
plot_state_qsphere(new_sv.data)  # Visualize the resulting state