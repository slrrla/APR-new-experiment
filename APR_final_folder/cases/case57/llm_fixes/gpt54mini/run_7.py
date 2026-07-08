import math
from qiskit import QuantumCircuit

qc = QuantumCircuit(4)

repetition = 1
for j in range(3):
    angle = 2 * math.pi * (1 / 8)
    qc.cp(angle * repetition, j, 3)   # control = j, target = 3
    repetition *= 2

# Terra 0.19: qasm() returns a string; write it manually
with open("qpe.qasm", "w") as f:
    f.write(qc.qasm())


import math
from qiskit import QuantumCircuit

def CPhase(angle, exponent):
    return QuantumCircuit(1).p(angle * exponent, 0)

qc = QuantumCircuit(4)

repetition = 1
for j in range(3):
    qc.cp(2 * math.pi * (1 / 8) * repetition, j, 3)
    repetition *= 2

with open("qpe.qasm", "w") as f:
    f.write(qc.qasm())