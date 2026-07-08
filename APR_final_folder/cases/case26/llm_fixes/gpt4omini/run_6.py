from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import QasmSimulator

# Create a quantum circuit with 2 qubits
circuit = QuantumCircuit(2)

# Apply Hadamard gates to both qubits
circuit.h(0)
circuit.h(1)

# Apply a CNOT gate with qubit 0 as control and qubit 1 as target
circuit.cx(0, 1)

# Measure all qubits
circuit.measure_all()

# Set up the simulator backend
backend = QasmSimulator()

# Transpile the circuit for the backend and run the simulation
job_sim = backend.run(transpile(circuit, backend), shots=1024)

# Get the results from the job
result_sim = job_sim.result()

# Retrieve counts using the circuit's name
counts = result_sim.get_counts(circuit)

# Print the results
print(counts)
print(circuit)