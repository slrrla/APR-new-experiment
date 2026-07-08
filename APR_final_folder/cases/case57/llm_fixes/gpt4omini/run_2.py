import math
from qiskit import QuantumCircuit

def CPhase(angle, exponent):
    qc = QuantumCircuit(1, name=f"U^{exponent}")
    qc.cp(angle * exponent, 0, 0)  # Use cp for controlled phase
    phase_gate = qc.to_gate().control(1)  # Make it a controlled gate
    phase_gate.name = f"controlled_phase_{angle}_{exponent}"

    return phase_gate, qc

qc = QuantumCircuit(4)
repetition = 1
for j in range(3):
    cu, Pgate = CPhase(2 * math.pi * (1/8), repetition)
    qc.append(cu, [j, 3])  # this applies the controlled gate to each qubit
    repetition *= 2

qc.qasm(filename="qpe.qasm")  # Keep this line as it is