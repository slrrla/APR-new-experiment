from qiskit import QuantumCircuit

# Create the main quantum circuit
qc = QuantumCircuit(3)

# Define the outer and inner quantum circuits
outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')

# Add an X gate to the inner circuit
inner_level.x(0)

# Append the inner circuit to the outer circuit
outer_level.append(inner_level, [0, 1])

# Create a controlled version of the outer circuit with 1 control qubit
controlled_outer_level = outer_level.control(1)

# Append the controlled outer circuit to the main circuit
qc.append(controlled_outer_level, [0, 1, 2])