from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Create a quantum circuit with 3 qubits and 3 classical bits
circuit = QuantumCircuit(3, 3)

# Apply gates
circuit.x(0)
circuit.cx(0, 1)
circuit.barrier()

# Measure qubits into classical bits
circuit.measure([0, 1, 2], [0, 1, 2])

# Use AerSimulator
simulator = AerSimulator()

# Run the circuit
job = simulator.run(circuit, shots=1000)
result = job.result()

# Get counts
counts = result.get_counts()
print("\nTotal count:", counts)

# Draw the circuit
print(circuit.draw())


  from qiskit.visualization import circuit_drawer
  circuit_drawer(circuit, output='mpl')