from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector
import numpy as np

sim = AerSimulator(method='statevector')

# Create a quantum circuit with 3 qubits
circ = QuantumCircuit(3)

# Initialize the qubits to the state |+>|+>|+
circ.initialize([1/np.sqrt(8), 0, 0, 0, 0, 0, 0, 1/np.sqrt(8)], [0, 1, 2])
circ.save_statevector()

# Run the simulation
sv = sim.run(circ).result().get_statevector(circ)
print(sv)