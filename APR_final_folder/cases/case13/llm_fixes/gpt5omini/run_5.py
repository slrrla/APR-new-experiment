
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

# build the inner 2-qubit routine
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# build the outer 2-qubit routine and embed the inner routine as an instruction
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_level.to_instruction(), [0, 1])

# make a controlled version of the outer routine (adds one control qubit)
controlled_outer = outer_level.to_instruction().control()

# append the controlled instruction to qc
# note: control qubits must be provided before target qubits
# here we use qc qubit order [control, target0, target1] = [2, 0, 1]
qc.append(controlled_outer, [2, 0, 1])
