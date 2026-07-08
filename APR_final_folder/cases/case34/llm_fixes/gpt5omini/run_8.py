
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, Operator
from qiskit.visualization import plot_state_qsphere

sv = Statevector.from_label('01')
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Convert circuit to an Operator and evolve the statevector
new_sv = sv.evolve(Operator(qc))

# Pass the Statevector to the visualizer (not new_sv.data)
plot_state_qsphere(new_sv)
