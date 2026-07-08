from qiskit import QuantumCircuit

# Create the main circuit
qc = QuantumCircuit(3)

# Define the outer and inner circuits
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)  # Apply an X gate to the first qubit

outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_level, [0, 1])  # Append the inner circuit

# Now, instead of controlling the outer_level circuit, we need to apply it directly
qc.append(outer_level, [1, 2])  # Append the outer circuit to qubits 1 and 2
qc = qc.control(2)  # Make the entire circuit controlled by qubit 0

# Draw the circuit for visualization (optional)
print(qc.draw())