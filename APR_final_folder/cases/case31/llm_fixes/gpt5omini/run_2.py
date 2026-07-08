
from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator
from qiskit.visualization import plot_histogram

# Create simulator backend (modern API)
simulator = AerSimulator()

# Build circuit
circuit = QuantumCircuit(3, 3)
circuit.x(0)
circuit.cx(0, 1)
circuit.barrier()
circuit.measure([0, 1, 2], [0, 1, 2])

# Transpile circuit for the simulator backend
compiled_circ = transpile(circuit, simulator)

# Run the job on the simulator
job = simulator.run(compiled_circ, shots=1000)
result = job.result()

# Get counts and print
counts = result.get_counts()
print("\nTotal count:", counts)

# Optionally draw or plot
print(circuit.draw(output='text'))
# plot_histogram(counts)  # if you want a plot (requires matplotlib)
