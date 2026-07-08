from qiskit import QuantumCircuit

# Define the outer and inner circuits
outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')

# Add a gate to the inner circuit
inner_level.x(0)

# Append the inner circuit to the outer circuit
outer_level.append(inner_level, [0, 1])

# Create a controlled version of the outer circuit and append it to the main circuit
qc = QuantumCircuit(3)
qc.append(outer_level.control(), [0, 1, 2])  # Control qubits are 0 and 1, target qubit is 2