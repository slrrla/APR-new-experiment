from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method='statevector')

# Correctly initialize the circuit with a state vector
circ = QuantumCircuit(3)
circ.initialize([1/2**0.5, 1/2**0.5, 1/2**0.5, 0, 0, 0, 0, 0], [0, 1, 2])  # |+++> state
circ.save_statevector()

# Run the simulation
result = sim.run(circ).result()
sv = result.get_statevector(circ)

print(sv)