from qiskit import QuantumCircuit

# Create the main quantum circuit
qc = QuantumCircuit(3)

# Create the outer and inner level circuits
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_level, [0, 1])

# Create a controlled version of the outer level circuit
controlled_outer = outer_level.control()

# Append the controlled outer circuit to the main circuit
qc.append(controlled_outer, [0, 1, 2])

# Draw the resulting circuit
print(qc.draw())