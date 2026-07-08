
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, Operator
from qiskit.visualization import plot_state_qsphere

sv = Statevector.from_label('01')
mycircuit = QuantumCircuit(2)
mycircuit.h(0)
mycircuit.cx(0, 1)

# convert circuit to an Operator and evolve the statevector
op = Operator(mycircuit)
new_sv = sv.evolve(op)

# plot using the Statevector (plot_state_qsphere accepts a Statevector or an array)
plot_state_qsphere(new_sv)
