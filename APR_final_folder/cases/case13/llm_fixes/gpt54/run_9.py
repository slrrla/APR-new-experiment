from qiskit import QuantumCircuit

# Main circuit: 1 control qubit + 2 target qubits
qc = QuantumCircuit(3)

# Define inner subcircuit
inner_level = QuantumCircuit(2, name="inner")
inner_level.x(0)

# Convert inner subcircuit to an instruction (or gate)
inner_inst = inner_level.to_instruction()

# Define outer subcircuit and append the inner instruction
outer_level = QuantumCircuit(2, name="outer")
outer_level.append(inner_inst, [0, 1])

# Convert outer subcircuit to a gate, then make it controlled
outer_gate = outer_level.to_gate()
controlled_outer = outer_gate.control(1)

# Append to the main circuit:
# qubit 0 = control, qubits 1 and 2 = targets
qc.append(controlled_outer, [0, 1, 2])

print(qc.draw())