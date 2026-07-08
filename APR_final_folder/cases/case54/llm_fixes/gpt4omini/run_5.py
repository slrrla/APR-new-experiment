from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector
import numpy as np

sim = AerSimulator(method='statevector')

circ = QuantumCircuit(3)
# Correctly initialize to |+++> state using the appropriate statevector
circ.initialize([1/np.sqrt(8)] * 8, [0, 1, 2])  # Initializes all three qubits to |+>

circ.save_statevector()
sv = sim.run(circ).result().get_statevector(circ)

print(sv)  # Output the statevector