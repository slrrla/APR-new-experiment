from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import QasmSimulator

# Create a quantum circuit with 2 qubits
circuit = QuantumCircuit(2)
circuit.h(0)  # Apply Hadamard gate on qubit 0
circuit.h(1)  # Apply Hadamard gate on qubit 1
circuit.cx(0, 1)  # Apply CNOT gate with qubit 0 as control and qubit 1 as target
circuit.measure_all()  # Measure all qubits

# Setup the backend
backend = QasmSimulator()

# Transpile the circuit for the backend
transpiled_circuit = transpile(circuit, backend)

# Run the simulation
job_sim = backend.run(transpiled_circuit, shots=1024)
result_sim = job_sim.result()

# Get the counts from the result
counts = result_sim.get_counts()

# Print the results
print(counts)
print(transpiled_circuit)