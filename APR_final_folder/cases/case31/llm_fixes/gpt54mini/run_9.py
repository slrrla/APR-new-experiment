from qiskit import QuantumCircuit
from qiskit_aer import Aer

# Get the Aer qasm simulator backend
backend = Aer.get_backend("qasm_simulator")

# Create a 3-qubit, 3-classical-bit circuit
circuit = QuantumCircuit(3, 3)

# Prepare state
circuit.x(0)
circuit.cx(0, 1)

circuit.barrier()

# Measure all qubits into matching classical bits
circuit.measure([0, 1, 2], [0, 1, 2])

# Run the circuit
job = backend.run(circuit, shots=1000)
result = job.result()

# Get counts
counts = result.get_counts()
print("\nTotal count:", counts)

# Draw circuit
print(circuit.draw())