from qiskit.circuit.library import RXGate
from qiskit import QuantumCircuit

# EvolvedOp(0.5 * X) corresponds to exp(-i * 0.5 * X)
# RX(phi) = exp(-i * phi * X / 2), so phi = 1.0
inst = RXGate(1.0)

qc = QuantumCircuit(1)
qc.append(inst, [0])

print(qc)