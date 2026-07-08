from qiskit import QuantumCircuit

# Create main quantum circuit with 3 qubits
qc = QuantumCircuit(3)

# Create outer and inner level circuits
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)  # Apply X gate on the first qubit of inner_level

# Create outer level circuit
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_level, [0, 1])  # Append inner level to outer level

# Append the controlled version of outer_level to the main circuit
qc.append(outer_level.control(), [0, 1, 2])  # Control qubits are 0 and 1, target qubit is 2

# Draw the final circuit
print(qc.draw())