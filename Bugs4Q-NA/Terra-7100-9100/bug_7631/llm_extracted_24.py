from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

sim = AerSimulator(method='statevector')

# Initialize a quantum circuit with 3 qubits
circ = QuantumCircuit(3)
# Correct initialization with an actual state vector
circ.initialize([1/2**0.5, 1/2**0.5, 0, 0, 0, 0, 0, 0]) # This represents |0> + |1> state, for example
circ.save_statevector()

# Execute the circuit and retrieve the statevector
sv = sim.run(circ).result().get_statevector(circ)