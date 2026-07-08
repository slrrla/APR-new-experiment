
from qiskit import QuantumCircuit
from qiskit.visualization import plot_state_qsphere
from qiskit.quantum_info import Statevector

sv = Statevector.from_label('01')
mycircuit = QuantumCircuit(2)
mycircuit.h(0)
mycircuit.cx(0, 1)
new_sv = sv.evolve(mycircuit)

# Pass the Statevector object (not new_sv.data)
plot_state_qsphere(new_sv)
