
from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator
from qiskit.visualization import plot_histogram

# create simulator object
simulator = AerSimulator()

# Create a Quantum Circuit acting on the q register
circuit = QuantumCircuit(3, 3)

# prepare state
circuit.x(0)
circuit.cx(0, 1)
circuit.barrier()

# Map the quantum measurement to the classical bits
circuit.measure([0, 1, 2], [0, 1, 2])

# Transpile for the simulator and run
compiled = transpile(circuit, simulator)
job = simulator.run(compiled, shots=1000)
result = job.result()

# Get counts and print
counts = result.get_counts()  # for a single circuit this is sufficient
print("\nTotal count:", counts)

# Draw the circuit (print for ASCII output)
print(circuit.draw())
