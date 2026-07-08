from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram

# Use Aer's qasm simulator
simulator = Aer.get_backend('qasm_simulator')

# Create a Quantum Circuit acting on 3 qubits and 3 classical bits
circuit = QuantumCircuit(3, 3)

# Add gates
circuit.x(0)
circuit.cx(0, 1)

circuit.barrier()

# Measure all qubits
circuit.measure([0, 1, 2], [0, 1, 2])

# Execute the circuit
job = simulator.run(circuit, shots=1000)

# Grab results
result = job.result()

# Return counts
counts = result.get_counts(circuit)
print("\nTotal count:", counts)

# Draw the circuit
print(circuit.draw())
