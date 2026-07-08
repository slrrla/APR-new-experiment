from qiskit import *
from qiskit.visualization import *
from qiskit.quantum_info import *

# Initialize state |00⟩ instead of |01⟩
sv = Statevector.from_label('00')  
mycircuit = QuantumCircuit(2)
mycircuit.h(0)        # Apply Hadamard to qubit 0
mycircuit.cx(0, 1)    # Apply CNOT with control on qubit 0 and target on qubit 1
new_sv = sv.evolve(mycircuit)  # Evolve the state
plot_state_qsphere(new_sv.data)  # Plot the evolved state