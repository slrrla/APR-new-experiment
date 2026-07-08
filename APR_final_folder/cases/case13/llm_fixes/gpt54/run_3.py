from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_level.to_instruction(), [0, 1])

controlled_outer = outer_level.to_instruction().control(1)

qc.append(controlled_outer, [2, 0, 1])
