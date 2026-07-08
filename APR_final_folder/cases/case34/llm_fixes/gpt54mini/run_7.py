from qiskit import QuantumCircuit
from qiskit.visualization import plot_state_qsphere
from qiskit.quantum_info import Statevector

# Initialize the state vector to |00⟩ instead of |01⟩
sv = Statevector.from_label('00')
mycircuit = QuantumCircuit(2)
mycircuit.h(0)
mycircuit.cx(0, 1)

# Evolve the state vector with the circuit
new_sv = sv.evolve(mycircuit)
plot_state_qsphere(new_sv.data)