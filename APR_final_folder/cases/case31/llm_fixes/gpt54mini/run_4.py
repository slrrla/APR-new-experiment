from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram

# Use Aer simulator
backend = Aer.get_backend("qasm_simulator")

# Create a Quantum Circuit with 3 qubits and 3 classical bits
circuit = QuantumCircuit(3, 3)

# Apply gates
circuit.x(0)
circuit.cx(0, 1)
circuit.barrier()

# Measure qubits into classical bits
circuit.measure([0, 1, 2], [0, 1, 2])

# Transpile for the backend and run
transpiled_circuit = transpile(circuit, backend)
job = backend.run(transpiled_circuit, shots=1000)

# Get results
result = job.result()
counts = result.get_counts()

print("\nTotal count:", counts)

# Draw the circuit
print(circuit.draw())

# Optional histogram if running in notebook or GUI environment
# plot_histogram(counts)
