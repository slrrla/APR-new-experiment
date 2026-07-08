from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

inner_gate = inner_level.to_gate()
outer_level.append(inner_gate, [0, 1])

outer_gate = outer_level.to_gate()
controlled_outer = outer_gate.control(1)

qc.append(controlled_outer, [0, 1, 2])
