from qiskit import *
from qiskit.visualization import *
from qiskit.quantum_info import *

# Start from the |00⟩ state
sv = Statevector.from_label('00')
mycircuit = QuantumCircuit(2)
mycircuit.h(0)  # Apply Hadamard to qubit 0
mycircuit.cx(0, 1)  # Apply CNOT with qubit 0 as control and qubit 1 as target
new_sv = sv.evolve(mycircuit)  # Evolve the initial state with the circuit
plot_state_qsphere(new_sv.data)  # Visualize the evolved state