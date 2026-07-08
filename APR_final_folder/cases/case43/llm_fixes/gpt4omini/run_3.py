from qiskit import QuantumCircuit

# Create the main quantum circuit
qc = QuantumCircuit(3)

# Create the outer level circuit
outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')

# Add a gate to the inner level circuit
inner_level.x(0)

# Append inner level circuit to outer level circuit
outer_level.append(inner_level, [0, 1])

# Create the controlled version of the outer level circuit
controlled_outer_level = outer_level.control()

# Append the controlled outer level circuit to the main circuit
qc.append(controlled_outer_level, [0, 1, 2])

# Optionally: Draw the circuit to visualize
print(qc.draw())