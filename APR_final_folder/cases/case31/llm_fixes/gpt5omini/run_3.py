
from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator
from qiskit.visualization import plot_histogram

# Use AerSimulator
simulator = AerSimulator()

# Create a Quantum Circuit acting on the q register
circuit = QuantumCircuit(3, 3)

# Add gates
circuit.x(0)
circuit.cx(0, 1)
circuit.barrier()

# Map the quantum measurement to the classical bits
circuit.measure([0, 1, 2], [0, 1, 2])

# Transpile the circuit for the simulator backend
compiled = transpile(circuit, simulator)

# Execute the circuit on the simulator
job = simulator.run(compiled, shots=1000)
result = job.result()

# Get counts and print
counts = result.get_counts()
print("\nTotal count:", counts)

# Draw the circuit (print to console)
print(circuit.draw(output='text'))
