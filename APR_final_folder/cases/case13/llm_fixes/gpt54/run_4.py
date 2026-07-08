from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_inst = inner_level.to_instruction()

outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_inst, [0, 1])
outer_inst = outer_level.to_instruction()

controlled_outer = outer_inst.control(1)

qc.append(controlled_outer, [0, 1, 2])
