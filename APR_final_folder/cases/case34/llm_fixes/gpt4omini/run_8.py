from qiskit import *
from qiskit.visualization import *
from qiskit.quantum_info import *

# Start from |00⟩ state
sv = Statevector.from_label('00')  
mycircuit = QuantumCircuit(2)
mycircuit.h(0)
mycircuit.cx(0, 1)
new_sv = sv.evolve(mycircuit)
plot_state_qsphere(new_sv.data)