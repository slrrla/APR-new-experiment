
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Convert inner subcircuit to an instruction before appending to outer
outer_level.append(inner_level.to_instruction(), [0, 1])

# Convert outer to an instruction/gate, then create a controlled version
outer_inst = outer_level.to_instruction()   # or .to_gate()
controlled_outer = outer_inst.control()     # adds one control qubit by default

# Append the controlled outer operation to qc (controls first, then targets)
qc.append(controlled_outer, [0, 1, 2])
