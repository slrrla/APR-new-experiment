from qiskit import QuantumCircuit

# Base circuit
qc = QuantumCircuit(3)

# Build the inner circuit and convert it to an instruction
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_inst = inner_level.to_instruction()

# Build the outer circuit using the inner instruction
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_inst, [0, 1])

# Convert outer circuit to an instruction and then control it
controlled_outer = outer_level.to_instruction().control(1)

# Append to the 3-qubit circuit:
# 1 control qubit + 2 target qubits = 3 qubits total
qc.append(controlled_outer, [0, 1, 2])

print(qc)