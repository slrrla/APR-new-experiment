from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Convert the inner circuit to a gate
inner_gate = inner_level.to_gate()

outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])

# Convert the outer circuit to a gate before controlling it
outer_gate = outer_level.to_gate()
controlled_outer = outer_gate.control()

qc.append(controlled_outer, [0, 1, 2])
