from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import QasmSimulator

# Create a quantum circuit
circuit = QuantumCircuit(2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure_all()

# Set up the backend
backend = QasmSimulator()

# Transpile the circuit for the backend
transpiled_circuit = transpile(circuit, backend)

# Run the simulation
job_sim = backend.run(transpiled_circuit, shots=1024)
result_sim = job_sim.result()

# Get and print the counts
counts = result_sim.get_counts(transpiled_circuit)
print(counts)
print(transpiled_circuit)