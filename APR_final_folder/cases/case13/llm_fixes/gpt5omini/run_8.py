
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')

inner_level.x(0)
# append inner as an Instruction (or Gate) into outer
outer_level.append(inner_level.to_instruction(), [0, 1])

# make a controlled version of the outer_level instruction
controlled_outer = outer_level.to_instruction().control()

# append the controlled gate to qc (mapping: control, target0, target1)
qc.append(controlled_outer, [0, 1, 2])
