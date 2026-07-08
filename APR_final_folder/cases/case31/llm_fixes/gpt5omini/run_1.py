
from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

# Create simulator
simulator = AerSimulator()

# Build circuit (3 qubits, 3 classical bits)
circuit = QuantumCircuit(3, 3)
circuit.x(0)
circuit.cx(0, 1)
circuit.barrier()
circuit.measure([0, 1, 2], [0, 1, 2])

# Transpile for the simulator and run
compiled = transpile(circuit, simulator)
job = simulator.run(compiled, shots=1000)
result = job.result()

# Get and print counts
counts = result.get_counts()
print("\nTotal counts:", counts)

# Draw the circuit (print ASCII drawing)
print(circuit.draw(output='text'))
