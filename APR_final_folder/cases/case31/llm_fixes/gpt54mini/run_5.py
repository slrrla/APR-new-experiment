from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

# Use Aer simulator
simulator = AerSimulator()

# Create a Quantum Circuit with 3 qubits and 3 classical bits
circuit = QuantumCircuit(3, 3)

# Apply gates
circuit.x(0)
circuit.cx(0, 1)

circuit.barrier()

# Measure all qubits into all classical bits
circuit.measure([0, 1, 2], [0, 1, 2])

# Transpile for the simulator and run
compiled_circuit = transpile(circuit, simulator)
job = simulator.run(compiled_circuit, shots=1000)

# Get results
result = job.result()
counts = result.get_counts()

print("\nTotal count:", counts)

# Draw the circuit
print(circuit.draw())
