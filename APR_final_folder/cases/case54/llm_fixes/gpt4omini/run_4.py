from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method='statevector')

# Create a quantum circuit with 3 qubits
circ = QuantumCircuit(3)
# Initialize to the |+++> state, which corresponds to the state vector 
# with equal amplitudes, [1/sqrt(8), 1/sqrt(8), 1/sqrt(8), 1/sqrt(8), ...]
circ.initialize([1/2**0.5, 1/2**0.5, 1/2**0.5, 0, 0, 0, 0, 0], [0, 1, 2])
circ.save_statevector()
sv = sim.run(circ).result().get_statevector(circ)

print(sv)