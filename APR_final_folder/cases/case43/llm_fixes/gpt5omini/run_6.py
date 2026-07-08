
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
outer_level.append(inner_level, [0, 1])

# Convert the 2-qubit subcircuit to an Instruction (or Gate) and make a 1-control controlled version
outer_inst = outer_level.to_instruction()       # or outer_level.to_gate()
controlled_outer = outer_inst.control()         # adds one control qubit

# When appending a controlled instruction, supply the control qubit(s) first,
# then the target qubits in the same order as in outer_level.
# Here we use qubit 2 as the control, and qubits 0,1 as the targets:
qc.append(controlled_outer, [2, 0, 1])
