
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_state_qsphere
import matplotlib.pyplot as plt

sv = Statevector.from_label('01')
mycircuit = QuantumCircuit(2)
mycircuit.h(0)
mycircuit.cx(0, 1)

new_sv = sv.evolve(mycircuit)

# Pass the Statevector (not .data) to the plotting function
plot_state_qsphere(new_sv)

# If running in a script (non-notebook), show the figure
plt.show()
