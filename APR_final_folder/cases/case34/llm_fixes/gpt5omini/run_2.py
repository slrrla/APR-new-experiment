
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, Operator
from qiskit.visualization import plot_state_qsphere
# create initial statevector |01>
sv = Statevector.from_label('01')
# build circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
# evolve using the Operator form of the circuit (robust)
new_sv = sv.evolve(Operator(qc))
# plot by passing the Statevector (not just .data)
plot_state_qsphere(new_sv)
