from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

# Create a new AerSimulator instance
sim = AerSimulator(method='statevector')

# Create a quantum circuit with 3 qubits
circ = QuantumCircuit(3)

# Initialize the circuit to the |+> state for all qubits
circ.initialize([1/2**0.5, 1/2**0.5, 0, 0, 0, 0, 0, 0], [0, 1, 2])
circ.save_statevector()

# Execute the circuit on the simulator
result = sim.run(circ).result()

# Get the statevector from the result
sv = result.get_statevector(circ)
print(sv)