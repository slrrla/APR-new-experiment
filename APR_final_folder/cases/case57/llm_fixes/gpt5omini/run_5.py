import math
from qiskit import QuantumCircuit

qc = QuantumCircuit(4)
repetition = 1
for j in range(3):
    qc.cp(2 * math.pi * (1/8) * repetition, j, 3)  # built-in controlled phase
    repetition *= 2

qc.qasm(filename="qpe.qasm")
