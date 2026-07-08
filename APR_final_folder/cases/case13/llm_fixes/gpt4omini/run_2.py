from qiskit import QuantumCircuit

# Create outer and inner circuits
outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
outer_level.append(inner_level, [0, 1])

# Create the main circuit with 3 qubits
qc = QuantumCircuit(3)

# Append the controlled version of the outer circuit
qc.append(outer_level.control(num_ctrl_qubits=1), [0, 1, 2])