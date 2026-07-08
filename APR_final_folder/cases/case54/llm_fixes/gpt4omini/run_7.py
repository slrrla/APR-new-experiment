from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

# Create a statevector simulator instance
sim = AerSimulator(method='statevector')

# Create a quantum circuit with 3 qubits
circ = QuantumCircuit(3)

# Initialize the qubits to the state |+++⟩ (which is an equal superposition)
# The correct initialization for |+++⟩ is [1/sqrt(8), 1/sqrt(8), 1/sqrt(8), 1/sqrt(8), 1/sqrt(8), 1/sqrt(8), 1/sqrt(8), 1/sqrt(8)]
circ.initialize([1/sqrt(8)] * 8, [0, 1, 2])

# Save the statevector
circ.save_statevector()

# Run the circuit and get the statevector
sv = sim.run(circ).result().get_statevector(circ)

# Output the statevector
print(sv)