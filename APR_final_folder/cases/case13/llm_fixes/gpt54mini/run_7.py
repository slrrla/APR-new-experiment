from qiskit import QuantumCircuit

# Build the inner circuit
inner_level = QuantumCircuit(2, name="inner")
inner_level.x(0)

# Convert inner circuit to a gate and make it controlled
controlled_inner = inner_level.to_gate().control(1)

# Create a 3-qubit circuit: 1 control qubit + 2 target qubits
qc = QuantumCircuit(3)
qc.append(controlled_inner, [0, 1, 2])

print(qc)