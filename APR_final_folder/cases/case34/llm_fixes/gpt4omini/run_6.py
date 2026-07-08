from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_state_qsphere

# Create a statevector that represents the initial state |01>
sv = Statevector.from_label('01')

# Create a quantum circuit with 2 qubits
mycircuit = QuantumCircuit(2)

# Apply Hadamard gate on qubit 0 and CNOT gate with control on qubit 0 and target on qubit 1
mycircuit.h(0)
mycircuit.cx(0, 1)

# Evolve the initial statevector with the quantum circuit
new_sv = sv.evolve(mycircuit)

# Visualize the resulting statevector on a Q-sphere
plot_state_qsphere(new_sv)