from qiskit import QuantumCircuit
qc = QuantumCircuit(3)

# Create outer and inner circuits
outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
outer_level.append(inner_level, [0, 1])

# Create controlled version with control qubit properly defined
controlled_outer = outer_level.control()
qc.append(controlled_outer, [0, 1, 2])  # [0] is the control qubit, [1, 2] are target qubits
