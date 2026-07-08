from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
outer_level.append(inner_level, [0, 1])

# Create a controlled version of the outer_level circuit
qc.append(outer_level.control(1), [0, 1, 2])  # 1 control qubit

print(qc)