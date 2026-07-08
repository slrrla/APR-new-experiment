from qiskit import QuantumCircuit

# EvolvedOp(0.5 * X) corresponds to exp(-i * 0.5 * X) = RX(1.0)
qc = QuantumCircuit(1)
qc.rx(1.0, 0)

inst = qc.to_instruction()
print(inst)


from qiskit.circuit.library import RXGate

inst = RXGate(1.0)
print(inst)