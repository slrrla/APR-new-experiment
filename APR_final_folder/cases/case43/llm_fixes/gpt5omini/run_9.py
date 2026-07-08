
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# append inner as an instruction into outer
outer_level.append(inner_level.to_instruction(), [0, 1])

# convert outer circuit to a gate/instruction, make a controlled version, and append
controlled_outer = outer_level.to_gate().control()   # or outer_level.to_instruction().control()
qc.append(controlled_outer, [0, 1, 2])  # ordering: control qubit followed by target qubits
