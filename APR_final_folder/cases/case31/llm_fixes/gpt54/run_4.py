from qiskit import QuantumCircuit
from qiskit.visualization import plot_histogram
from qiskit_aer import Aer

# Use Aer's qasm simulator
simulator = Aer.get_backend('qasm_simulator')

# Create a Quantum Circuit acting on 3 qubits and 3 classical bits
circuit = QuantumCircuit(3, 3)

# Add gates
circuit.x(0)
circuit.cx(0, 1)

circuit.barrier()

# Map the quantum measurement to the classical bits
circuit.measure([0, 1, 2], [0, 1, 2])

# Execute the circuit on the simulator
job = simulator.run(circuit, shots=1000)

# Grab results from the job
result = job.result()

# Return counts
counts = result.get_counts(circuit)
print("\nTotal count:", counts)

# Draw the circuit
print(circuit.draw())

# Optional:
# plot_histogram(counts)
