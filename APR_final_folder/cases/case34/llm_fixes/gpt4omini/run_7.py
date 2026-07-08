from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_state_qsphere

# Create the initial state vector |00>
sv = Statevector.from_label('00')  # Correct initial state for the circuit
mycircuit = QuantumCircuit(2)
mycircuit.h(0)  # Apply Hadamard to qubit 0
mycircuit.cx(0, 1)  # Apply CNOT with control on qubit 0 and target on qubit 1
new_sv = sv.evolve(mycircuit)  # Evolve the state vector using the circuit
plot_state_qsphere(new_sv.data)  # Visualize the resulting state