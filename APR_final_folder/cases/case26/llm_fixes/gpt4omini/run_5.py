from qiskit import QuantumCircuit
from qiskit.providers.aer import QasmSimulator
from qiskit.compiler import transpile

# Create a quantum circuit with 2 qubits
circuit = QuantumCircuit(2)
circuit.h(0)  # Apply Hadamard gate to qubit 0
circuit.h(1)  # Apply Hadamard gate to qubit 1
circuit.cx(0, 1)  # Apply CNOT gate with qubit 0 as control and qubit 1 as target
circuit.measure_all()  # Measure all qubits

# Set up the backend
backend = QasmSimulator()

# Transpile the circuit for the backend
transpiled_circuit = transpile(circuit, backend)

# Run the simulation job
job_sim = backend.run(transpiled_circuit, shots=1024)

# Get the results from the job
result_sim = job_sim.result()

# Get the counts of the measurement results
counts = result_sim.get_counts(transpiled_circuit)
print(counts)
print(transpiled_circuit)