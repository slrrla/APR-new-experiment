from qiskit import QuantumCircuit

# Create the main quantum circuit
qc = QuantumCircuit(3)

# Define the inner level circuit
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)  # Apply X gate to the first qubit

# Define the outer level circuit
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_level, [0, 1])  # Append inner circuit

# Create a controlled version of the outer circuit
controlled_outer = outer_level.control()

# Append the controlled circuit to the main circuit
qc.append(controlled_outer, [0, 1, 2])  # Use qubit 0 and 1 as controls, qubit 2 as target

# Draw the resulting circuit
print(qc.draw())