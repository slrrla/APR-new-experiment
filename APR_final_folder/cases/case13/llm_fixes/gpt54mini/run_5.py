from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')

inner_level.x(0)

# Convert inner circuit to a gate before appending
outer_level.append(inner_level.to_gate(), [0, 1])

# Convert outer circuit to a gate before controlling
controlled_outer = outer_level.to_gate().control()

qc.append(controlled_outer, [0, 1, 2])
