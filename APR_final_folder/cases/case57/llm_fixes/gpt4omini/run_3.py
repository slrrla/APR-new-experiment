import math
from qiskit import QuantumCircuit

def CPhase(angle, exponent):
    qc = QuantumCircuit(1)
    qc.p(angle * exponent, 0)
    phase_gate = qc.to_gate().control(1)
    phase_gate.name = f"controlled_phase_{angle}_{exponent}"

    return phase_gate

qc = QuantumCircuit(4)
repetition = 1
for j in range(3):
    cu = CPhase(2 * math.pi * (1 / 8), repetition)
    qc.append(cu, [j, 3])  # Apply controlled phase gate from qubit j to qubit 3
    repetition *= 2

qc.qasm(filename="qpe.qasm")