from qiskit import *
from qiskit.visualization import *
from qiskit.quantum_info import *

# Initialize the state vector in the |00> state
sv = Statevector.from_label('00')  
mycircuit = QuantumCircuit(2)
mycircuit.h(0)  # Apply Hadamard gate to the first qubit
mycircuit.cx(0, 1)  # Apply CNOT gate with qubit 0 as control and qubit 1 as target
new_sv = sv.evolve(mycircuit)  # Evolve the state vector with the circuit
plot_state_qsphere(new_sv.data)  # Visualize the resulting state