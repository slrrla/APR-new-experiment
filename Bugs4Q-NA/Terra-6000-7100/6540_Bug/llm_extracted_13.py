from qiskit import QuantumCircuit

# Create the main quantum circuit with 3 qubits
qc = QuantumCircuit(3)

# Create outer and inner quantum circuits
outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)  # Apply an X gate to qubit 0 of inner circuit
outer_level.append(inner_level, [0, 1])  # Append inner circuit to outer circuit

# Now give the outer circuit a control and map the qubits correctly
controlled_outer = outer_level.control()  # Create a controlled version of the outer circuit
qc.append(controlled_outer, [0, 1, 2])  # Append controlled outer to main circuit on qubits 0, 1, and 2