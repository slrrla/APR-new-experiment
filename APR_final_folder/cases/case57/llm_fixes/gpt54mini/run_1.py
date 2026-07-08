import math
from qiskit import QuantumCircuit

def cphase(angle, exponent):
    sub_qc = QuantumCircuit(1, name=f"U^{exponent}")
    sub_qc.p(angle * exponent, 0)
    return sub_qc.to_gate().control(1)

qc = QuantumCircuit(4)

repetition = 1
for j in range(3):
    cu = cphase(2 * math.pi * (1/8), repetition)
    qc.append(cu, [j, 3])
    repetition *= 2

# Save QASM in a version-compatible way
with open("qpe.qasm", "w") as f:
    f.write(qc.qasm())
