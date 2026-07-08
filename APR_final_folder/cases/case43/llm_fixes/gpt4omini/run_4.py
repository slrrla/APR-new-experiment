from qiskit import QuantumCircuit

# Create the main circuit with 3 qubits
qc = QuantumCircuit(3)

# Create the outer circuit
outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')

# Apply an X gate to qubit 0 in the inner circuit
inner_level.x(0)

# Append the inner circuit to the outer circuit
outer_level.append(inner_level, [0, 1])

# Create a controlled version of the outer circuit
qc.append(outer_level.to_gate().control(), [0, 1, 2])

# Draw the circuit for visualization (optional)
print(qc.draw())