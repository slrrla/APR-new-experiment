
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, Operator
from qiskit.visualization import plot_state_qsphere

# prepare initial state |01>
sv = Statevector.from_label('01')

# build circuit
mycircuit = QuantumCircuit(2)
mycircuit.h(0)
mycircuit.cx(0, 1)

# convert circuit to an Operator (unitary) and evolve the statevector
unitary = Operator(mycircuit)
new_sv = sv.evolve(unitary)

# plot using the Statevector object
plot_state_qsphere(new_sv)
