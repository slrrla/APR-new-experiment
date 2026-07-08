plot_state_qsphere(new_sv.data)
  

  plot_state_qsphere(new_sv)
  

from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_state_qsphere
import matplotlib.pyplot as plt

# Initial 2-qubit state |01>
sv = Statevector.from_label('01')

# Build circuit
mycircuit = QuantumCircuit(2)
mycircuit.h(0)
mycircuit.cx(0, 1)

# Evolve the statevector through the circuit
new_sv = sv.evolve(mycircuit)

# Plot the resulting state on the qsphere
fig = plot_state_qsphere(new_sv)
plt.show()