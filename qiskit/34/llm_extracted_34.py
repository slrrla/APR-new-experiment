from qiskit import QuantumCircuit
from qiskit.visualization import plot_state_qsphere
from qiskit.quantum_info import Statevector

# Create initial state |01>
sv = Statevector.from_label('01')

# Create a Quantum Circuit with 2 qubits
mycircuit = QuantumCircuit(2)

# Apply H and CX gates
mycircuit.h(0)
mycircuit.cx(0, 1)

# Evolve the initial state by applying the circuit
new_sv = sv.evolve(mycircuit)

# Visualize the resulting state vector
plot_state_qsphere(new_sv.data)