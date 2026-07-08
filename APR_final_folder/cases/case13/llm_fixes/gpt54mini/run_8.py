from qiskit import QuantumCircuit

# Build the inner 2-qubit circuit
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Convert inner circuit to an instruction and control it
controlled_inner = inner_level.to_instruction().control()

# Create a circuit with 3 qubits: 1 control + 2 target qubits
qc = QuantumCircuit(3)
qc.append(controlled_inner, [0, 1, 2])

print(qc)


  outer_inst = outer_level.to_instruction()
  controlled_outer = outer_inst.control()