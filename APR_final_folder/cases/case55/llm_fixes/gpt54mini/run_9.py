from qiskit import QuantumCircuit
from qiskit.circuit.library import RXGate

# Time parameter / evolution angle
t = 0.5

# Equivalent unitary for exp(-i * t * 0.5 * X) up to Qiskit's rotation convention:
# RX(theta) = exp(-i * theta/2 * X), so theta = 2 * (0.5 * t) = t
qc = QuantumCircuit(1)
qc.append(RXGate(t), [0])

# If you need an instruction object:
inst = qc.to_instruction()

print(qc)
print(inst)