from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, Operator
from qiskit.visualization import plot_state_qsphere
import matplotlib.pyplot as plt

# initial state |01>
sv = Statevector.from_label('01')

# circuit to apply
mycircuit = QuantumCircuit(2)
mycircuit.h(0)
mycircuit.cx(0, 1)

# convert circuit to an Operator and evolve the statevector
op = Operator(mycircuit)
new_sv = sv.evolve(op)    # or: new_sv = op @ sv

# plot using the Statevector (not .data)
plot_state_qsphere(new_sv)
plt.show()
