from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Create simulator
simulator = AerSimulator()

# Create a quantum circuit with 3 qubits and 3 classical bits
circuit = QuantumCircuit(3, 3)

# Prepare the state
circuit.x(0)
circuit.cx(0, 1)
circuit.barrier()

# Measure all qubits
circuit.measure([0, 1, 2], [0, 1, 2])

# Transpile for the simulator backend
compiled_circuit = transpile(circuit, simulator)

# Run the circuit
job = simulator.run(compiled_circuit, shots=1000)
result = job.result()

# Get counts
counts = result.get_counts(compiled_circuit)
print("Total count:", counts)

# Print the circuit diagram
print(circuit.draw())