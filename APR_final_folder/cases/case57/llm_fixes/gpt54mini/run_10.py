import math
from qiskit import QuantumCircuit
from qiskit.circuit.library import PhaseGate

def cphase(angle, exponent):
    # Build the phase gate directly and make it controlled
    return PhaseGate(angle * exponent).control(1)

qc = QuantumCircuit(4)
repetition = 1

for j in range(3):
    cu = cphase(2 * math.pi * (1 / 8), repetition)
    qc.append(cu, [j, 3])
    repetition *= 2

# Save QASM in a version-compatible way
qasm_str = qc.qasm()
with open("qpe.qasm", "w") as f:
    f.write(qasm_str)

print(qc)