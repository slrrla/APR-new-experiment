
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# append inner as an Instruction to outer
outer_level.append(inner_level.to_instruction(), [0, 1])

# convert outer to an Instruction (or Gate) and then get controlled version
controlled_outer = outer_level.to_instruction().control()  # or .to_gate().control()

# append the controlled instruction to the top-level circuit
qc.append(controlled_outer, [0, 1, 2])
