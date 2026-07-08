from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')

inner_level.x(0)

# Decompose the inner circuit before appending, or append the gate directly
outer_level.compose(inner_level, inplace=True)

# Convert to a gate before controlling, then append as a controlled gate
controlled_outer = outer_level.to_gate().control()

qc.append(controlled_outer, [0, 1, 2])
