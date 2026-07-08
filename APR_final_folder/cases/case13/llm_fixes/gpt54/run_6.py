from qiskit import QuantumCircuit

# Main circuit
qc = QuantumCircuit(3)

# Define inner circuit and convert it to an instruction/gate
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_gate = inner_level.to_gate()

# Define outer circuit and append the inner gate
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])

# Convert outer circuit to a gate before controlling it
outer_gate = outer_level.to_gate()
controlled_outer = outer_gate.control(1)

# Append to the main circuit
qc.append(controlled_outer, [0, 1, 2])

print(qc)