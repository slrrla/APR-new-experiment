from qiskit import QuantumCircuit

# Create the main quantum circuit
qc = QuantumCircuit(3)

# Create the outer and inner level circuits
outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')

# Apply an X gate on the inner level
inner_level.x(0)

# Append the inner level circuit to the outer level
outer_level.append(inner_level, [0, 1])

# Create a controlled version of the outer level circuit with 2 control qubits
controlled_outer = outer_level.control(num_ctrl_qubits=1)

# Append the controlled outer circuit to the main circuit
qc.append(controlled_outer, [0, 1] + [2])  # Control qubits [0, 1] and target qubit [2]

# Draw the circuit to visualize
print(qc.draw())