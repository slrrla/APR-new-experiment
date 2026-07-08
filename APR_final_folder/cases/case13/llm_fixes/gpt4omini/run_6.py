from qiskit import QuantumCircuit

# Create the main quantum circuit
qc = QuantumCircuit(3)

# Create the outer circuit and inner circuit
outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')

# Apply an X gate on the inner level circuit
inner_level.x(0)

# Append the inner level to the outer level
outer_level.append(inner_level.to_gate(), [0, 1])  # Convert inner_level to a gate for appending

# Append the controlled version of outer_level to the main circuit
qc.append(outer_level.control(2), [0, 1, 2])  # Use 2 control qubits

# Draw the circuit to visualize
print(qc.draw())