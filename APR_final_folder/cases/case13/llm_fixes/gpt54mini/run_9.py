from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

# Build the target operation directly as a gate-compatible circuit
outer_level = QuantumCircuit(2, name='outer')
outer_level.x(0)   # equivalent to the intended inner_level.x(0) embedded once

# Create the controlled version of the 2-qubit operation
controlled_outer = outer_level.to_gate().control(1)

# Append: 1 control qubit + 2 target qubits
qc.append(controlled_outer, [0, 1, 2])

print(qc)


  outer_level = outer_level.decompose()