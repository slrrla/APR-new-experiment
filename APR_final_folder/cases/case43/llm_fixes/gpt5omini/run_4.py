
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
outer_level.append(inner_level, [0, 1])

# convert the circuit to a Gate/Instruction, then create a controlled gate
outer_gate = outer_level.to_gate()             # or .to_instruction()
controlled_outer = outer_gate.control()        # one control qubit by default

# append controlled gate; control qubit(s) must be listed first,
# then the target qubits (here control is qc qubit 2, targets are 0 and 1)
qc.append(controlled_outer, [2, 0, 1])
