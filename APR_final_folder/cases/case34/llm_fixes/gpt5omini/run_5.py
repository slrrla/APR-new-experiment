
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, Operator
from qiskit.visualization import plot_state_qsphere

# initial state |01>
sv = Statevector.from_label('01')

# circuit
mycircuit = QuantumCircuit(2)
mycircuit.h(0)
mycircuit.cx(0, 1)

# convert circuit to Operator (unitary) and evolve the state
unitary = Operator(mycircuit)
new_sv = sv.evolve(unitary)

# visualize (passing the Statevector object is explicit)
plot_state_qsphere(new_sv)
