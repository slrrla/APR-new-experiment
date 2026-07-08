
from qiskit import QuantumCircuit
from qiskit.visualization import plot_state_qsphere
from qiskit.quantum_info import Statevector

sv = Statevector.from_label('01')
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
new_sv = sv.evolve(qc)

# Pass the Statevector itself to the plot routine (not new_sv.data)
plot_state_qsphere(new_sv)
