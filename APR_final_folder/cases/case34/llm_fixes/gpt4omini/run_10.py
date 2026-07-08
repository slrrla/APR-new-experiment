from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_state_qsphere

# Initialize the statevector to |01⟩
sv = Statevector.from_label('01')

# Create a quantum circuit with 2 qubits
mycircuit = QuantumCircuit(2)

# Apply a Hadamard gate on qubit 0
mycircuit.h(0)

# Apply a CNOT gate with qubit 0 as control and qubit 1 as target
mycircuit.cx(0, 1)

# Evolve the statevector with the quantum circuit
new_sv = sv.evolve(mycircuit)

# Plot the evolved statevector on a Q-sphere
plot_state_qsphere(new_sv)