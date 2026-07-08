
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# add the inner circuit into outer_level as an Instruction/Gate
outer_level.append(inner_level.to_instruction(), [0, 1])

# convert outer_level to a Gate or Instruction, then create a controlled version
controlled_outer = outer_level.to_gate().control()   # one control by default

# append the controlled gate into the 3-qubit circuit
# ordering is [control_qubit, target_qubit0, target_qubit1]
qc.append(controlled_outer, [0, 1, 2])
