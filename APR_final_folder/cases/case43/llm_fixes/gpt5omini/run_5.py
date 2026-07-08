
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
# append the inner circuit (as an instruction) into outer_level
outer_level.append(inner_level.to_instruction(), [0, 1])

# convert outer_level into a gate (or instruction) and create a controlled version
controlled_outer = outer_level.to_gate().control()  # or outer_level.to_instruction().control()

# append the controlled gate to the main circuit (control qubit(s) should appear first)
qc.append(controlled_outer, [0, 1, 2])
