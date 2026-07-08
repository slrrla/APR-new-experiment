from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
outer_level.append(inner_level, [0, 1])

# Convert outer_level to a gate and then make it controlled
outer_gate = outer_level.to_gate().control()
qc.append(outer_gate, [0, 1, 2])

# Draw the circuit to visualize it
print(qc.draw())