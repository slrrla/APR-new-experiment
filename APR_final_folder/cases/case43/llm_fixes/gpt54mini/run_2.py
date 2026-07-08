from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')

inner_level.x(0)

# Convert the inner circuit to an instruction/gate before appending
outer_level.append(inner_level.to_instruction(), [0, 1])

# Now control the outer circuit and append it to the 3-qubit circuit
qc.append(outer_level.to_instruction().control(), [0, 1, 2])
