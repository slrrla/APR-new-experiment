from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_level.to_instruction(), [0, 1])

qc.append(outer_level.to_instruction().control(), [0, 1, 2])
