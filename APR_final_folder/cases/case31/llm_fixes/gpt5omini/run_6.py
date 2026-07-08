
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

# Transpile the circuit for the simulator and run
transpiled = transpile(circuit, simulator)
job = simulator.run(transpiled, shots=1000)

# Grab results from the job
result = job.result()

# Returns counts
counts = result.get_counts()
print("\nTotal count:", counts)

# Draw the circuit (returns diagram object in notebooks / console)
circuit.draw()
