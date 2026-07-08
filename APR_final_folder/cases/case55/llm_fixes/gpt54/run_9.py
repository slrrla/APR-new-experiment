from qiskit.circuit.library import RXGate

# EvolvedOp(0.5 * X) corresponds to exp(-i * 0.5 * X) = RX(1.0)
inst = RXGate(1.0)

print(inst)


from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.rx(1.0, 0)

print(qc)