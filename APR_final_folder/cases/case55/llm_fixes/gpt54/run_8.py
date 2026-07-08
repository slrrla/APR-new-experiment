from qiskit import QuantumCircuit

# EvolvedOp(0.5 * X) corresponds to exp(-i * 0.5 * X) = RX(1.0)
qc = QuantumCircuit(1)
qc.rx(1.0, 0)

# Convert the circuit to an instruction if needed
inst = qc.to_instruction()

print(inst)


from qiskit import QuantumCircuit

subcircuit = QuantumCircuit(1)
subcircuit.rx(1.0, 0)
inst = subcircuit.to_instruction()

qc = QuantumCircuit(1)
qc.append(inst, [0])

print(qc)