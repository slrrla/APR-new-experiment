from qiskit import QuantumCircuit

# Create the inner and outer level circuits
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)  # Apply X gate on the first qubit of inner level

outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_level, [0, 1])  # Append inner level to outer level

# Convert outer level to a gate and make it controlled
qc = QuantumCircuit(3)
qc.append(outer_level.to_gate().control(), [0, 1, 2])  # Control on qubits 0 and 1, target on 2