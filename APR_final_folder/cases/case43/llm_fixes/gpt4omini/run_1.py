from qiskit import QuantumCircuit

# Create the main circuit
qc = QuantumCircuit(3)

# Define the outer and inner circuits
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_level, [0, 1])

# Create a controlled version of the outer circuit and append it to the main circuit
controlled_outer = outer_level.control()
qc.append(controlled_outer, [0, 1, 2])

# Draw the circuit to visualize
print(qc.draw())