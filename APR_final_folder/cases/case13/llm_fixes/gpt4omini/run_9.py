from qiskit import QuantumCircuit

# Create the main circuit with 3 qubits
qc = QuantumCircuit(3)

# Create the inner level circuit
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Create the outer level circuit
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_level, [0, 1])

# Make the outer level circuit controlled
controlled_outer = outer_level.control()

# Append the controlled outer circuit to the main circuit
qc.append(controlled_outer, [0, 1, 2])

# Draw the circuit to visualize
print(qc.draw())