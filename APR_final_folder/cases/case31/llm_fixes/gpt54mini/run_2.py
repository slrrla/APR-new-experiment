from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram

# Use Aer simulator
simulator = Aer.get_backend('qasm_simulator')

# Create a Quantum Circuit acting on 3 qubits and 3 classical bits
circuit = QuantumCircuit(3, 3)

# Apply gates
circuit.x(0)
circuit.cx(0, 1)

circuit.barrier()

# Measure qubits into classical bits
circuit.measure([0, 1, 2], [0, 1, 2])

# Transpile for the simulator
compiled_circuit = transpile(circuit, simulator)

# Run the circuit
job = simulator.run(compiled_circuit, shots=1000)
result = job.result()

# Get counts
counts = result.get_counts()
print("\nTotal count:", counts)

# Draw the circuit
print(circuit.draw())
