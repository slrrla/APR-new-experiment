from qiskit import QuantumCircuit
from qiskit.visualization import plot_state_qsphere
from qiskit.quantum_info import Statevector

# Qiskit basis-state label uses little-endian ordering:
# '01' means q1=0, q0=1
sv = Statevector.from_label('01')

mycircuit = QuantumCircuit(2)
mycircuit.h(0)
mycircuit.cx(0, 1)

new_sv = sv.evolve(mycircuit)

# Pass the Statevector object directly
plot_state_qsphere(new_sv)
