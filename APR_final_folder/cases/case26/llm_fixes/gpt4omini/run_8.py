from qiskit import *
from qiskit.providers.aer import QasmSimulator

# Create a quantum circuit with 2 qubits and 2 classical bits for measurement
circuit = QuantumCircuit(2, 2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure([0, 1], [0, 1])  # Explicitly measuring qubits to classical bits

# Transpile the circuit for the backend
backend = QasmSimulator()
transpiled_circuit = transpile(circuit, backend)

# Run the transpiled circuit on the backend
job_sim = backend.run(transpiled_circuit, shots=1024)
result_sim = job_sim.result()

# Get the counts from the result
counts = result_sim.get_counts(transpiled_circuit)
print(counts)
print(transpiled_circuit)