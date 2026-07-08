from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector
import numpy as np

sim = AerSimulator(method='statevector')

# Initialize the circuit with a valid state vector
circ = QuantumCircuit(3)
circ.initialize([1/np.sqrt(2), 1/np.sqrt(2), 0, 0, 0, 0, 0, 0], [0, 1, 2])  # Example state |00⟩ + |01⟩

circ.save_statevector()
sv = sim.run(circ).result().get_statevector(circ)

print(sv)