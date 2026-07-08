from qiskit import QuantumCircuit
from qiskit.visualization import plot_state_qsphere
from qiskit.quantum_info import Statevector

# Qiskit label ordering is little-endian: the rightmost bit is qubit 0
sv = Statevector.from_label('01')

mycircuit = QuantumCircuit(2)
mycircuit.h(0)
mycircuit.cx(0, 1)

new_sv = sv.evolve(mycircuit)

plot_state_qsphere(new_sv)
