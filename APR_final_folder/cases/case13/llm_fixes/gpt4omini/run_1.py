from qiskit import QuantumCircuit

# Create the main circuit
qc = QuantumCircuit(3)

# Create the outer and inner level circuits
outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')

# Apply an X gate to the first qubit of the inner circuit
inner_level.x(0)

# Append the inner circuit to the outer circuit
outer_level.append(inner_level, [0, 1])

# Create a controlled version of the outer circuit with 2 control qubits
controlled_outer = outer_level.control(2)

# Append the controlled outer circuit to the main circuit
qc.append(controlled_outer, [0, 1, 2])

# Draw the circuit for visualization (optional)
print(qc.draw())