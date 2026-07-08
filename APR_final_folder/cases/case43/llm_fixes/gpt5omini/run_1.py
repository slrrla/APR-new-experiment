
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
outer_level.append(inner_level, [0, 1])

# convert the subcircuit to a Gate/Instruction, create a controlled version, then append
outer_gate = outer_level.to_gate()            # or .to_instruction()
controlled_outer = outer_gate.control()      # creates a 1-control controlled gate
qc.append(controlled_outer, [0, 1, 2])       # ordering: [control, target0, target1]
