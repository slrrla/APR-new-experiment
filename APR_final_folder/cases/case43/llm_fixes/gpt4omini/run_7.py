from qiskit import QuantumCircuit

# Create the main circuit with 3 qubits
qc = QuantumCircuit(3)

# Define the inner circuit with 2 qubits
inner_level = QuantumCircuit(2)
inner_level.x(0)  # Apply X gate on the first qubit

# Define the outer circuit with 2 qubits
outer_level = QuantumCircuit(2)
outer_level.append(inner_level.to_gate(), [0, 1])  # Append the inner circuit as a gate

# Append the controlled version of the outer circuit to the main circuit
qc.append(outer_level.to_gate().control(), [0, 1])  # Control based on the first two qubits