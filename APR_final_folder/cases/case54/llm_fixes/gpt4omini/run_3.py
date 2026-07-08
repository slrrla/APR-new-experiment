from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method='statevector')

# Correctly initialize qubits to the |+> state
circ = QuantumCircuit(3)
circ.initialize([1/2**0.5, 1/2**0.5, 1/2**0.5], [0, 1, 2])  # Initialize all three qubits to |+>
circ.save_statevector()
result = sim.run(circ).result()
sv = result.get_statevector(circ)

print(sv)