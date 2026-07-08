
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

# create inner and convert to a gate when appending
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_level.to_gate(), [0, 1])

# convert outer to a gate and then make a controlled version
outer_ctrl = outer_level.to_gate().control()
qc.append(outer_ctrl, [0, 1, 2])
