from qiskit import QuantumCircuit

# Main circuit: 1 control + 2 target qubits
qc = QuantumCircuit(3)

# Define the inner subcircuit and convert it to a gate
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_gate = inner_level.to_gate()

# Define the outer subcircuit and append the inner gate
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])

# Convert outer subcircuit to a gate, then control it
outer_gate = outer_level.to_gate()
controlled_outer = outer_gate.control(1)

# Apply to main circuit: control on qubit 0, targets on qubits 1 and 2
qc.append(controlled_outer, [0, 1, 2])

print(qc)