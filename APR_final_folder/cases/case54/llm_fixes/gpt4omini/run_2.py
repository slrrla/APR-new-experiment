from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method='statevector')

# Correctly initializing with a valid state vector
circ = QuantumCircuit(3)
circ.initialize([1, 0, 0, 0, 0, 0, 0, 1], [0, 1, 2])  # Example: |000> + |111>
circ.save_statevector()

# Run the circuit and retrieve the statevector
result = sim.run(circ).result()
sv = result.get_statevector()

print(sv)