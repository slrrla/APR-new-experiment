from qiskit import QuantumCircuit

# Create the main quantum circuit
qc = QuantumCircuit(3)

# Define the inner circuit
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)  # Apply an X gate to the first qubit

# Define the outer circuit
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_level, [0, 1])  # Add the inner circuit to outer circuit

# Create a controlled version of the outer circuit with 2 control qubits
controlled_outer = outer_level.control(num_ctrl_qubits=2)

# Append the controlled outer circuit to the main circuit
qc.append(controlled_outer, [0, 1, 2])

# Optional: Draw the circuit for visualization
print(qc.draw())