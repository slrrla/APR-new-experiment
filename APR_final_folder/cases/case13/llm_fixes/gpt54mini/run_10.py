from qiskit import QuantumCircuit

# Base circuit
qc = QuantumCircuit(3)

# Define the inner 2-qubit circuit
inner_level = QuantumCircuit(2, name="inner")
inner_level.x(0)

# Build the outer 2-qubit circuit using the inner circuit as an instruction
outer_level = QuantumCircuit(2, name="outer")
outer_level.append(inner_level.to_instruction(), [0, 1])

# Convert outer circuit to a gate, then create its controlled version
controlled_outer = outer_level.to_gate().control(1)

# Append controlled gate to 3 qubits: 1 control + 2 target qubits
qc.append(controlled_outer, [0, 1, 2])