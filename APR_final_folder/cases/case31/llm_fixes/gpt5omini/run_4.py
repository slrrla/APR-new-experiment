
from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator
from qiskit.visualization import plot_histogram

# Create simulator (modern API)
simulator = AerSimulator()

# Create a Quantum Circuit acting on the q register
circuit = QuantumCircuit(3, 3)

# Add an X gate on qubit 0 and a CNOT 0->1
circuit.x(0)
circuit.cx(0, 1)
circuit.barrier()

# Map the quantum measurement to the classical bits
circuit.measure([0, 1, 2], [0, 1, 2])

# Transpile for the simulator and run
transpiled = transpile(circuit, simulator)
job = simulator.run(transpiled, shots=1000)
result = job.result()

# Get counts and print
counts = result.get_counts()
print("\nTotal count:", counts)

# Print the circuit diagram
print(circuit.draw(output='text'))
